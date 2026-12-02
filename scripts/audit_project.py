#!/usr/bin/env python3
"""Run deterministic mechanical pre-flight checks on a textbook-notes project.

Verifies source inventory hashes, referenced figure paths, crop provenance files,
common Typst/Markdown reference glitches, hand-waving/early-stopping phrases,
neutral document stats, and optional compiled PDF text heuristics.
Mechanical checks never establish pedagogical quality, visual fidelity, or math correctness.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

TYPST_IMAGE_RE = re.compile(r'(?:image|teaching-figure)\(\s*"([^"]+)"')
MD_IMAGE_RE = re.compile(r'!\[[^\]]*\]\(([^)\s]+)')
TYPST_DUP_REF_RE = re.compile(r'\b(Equation|Figure|Table|Section|Chapter)\s+@[a-zA-Z0-9_:-]+')
LITERAL_DUP_REF_RE = re.compile(r'\b(Equation|Figure|Table|Section|Chapter)\s+\1\b')
HANDWAVE_RE = re.compile(
    r'\b(?:'
    r'see (?:the )?slides|'
    r'as (?:discussed|shown|covered) in lecture|'
    r'(?:the rest )?follows? similarly|'
    r'left as an exercise|'
    r'it can be shown|'
    r'it is (?:easy|trivial) to see|'
    r'it follows that|'
    r'similar to above'
    r')\b',
    re.IGNORECASE,
)
FENCED_CODE_RE = re.compile(r'```[\s\S]*?```')
TYPST_LINE_COMMENT_RE = re.compile(r'(?m)^\s*//.*$')
TYPST_MATH_SPAN_RE = re.compile(r'\$([^$]+)\$')
MD_DISPLAY_EQ_RE = re.compile(r'\$\$[\s\S]+?\$\$')
BULLET_LINE_RE = re.compile(r'(?m)^\s*(?:[-+*]|\d+\.)\s+')
SKIP_DIRS = {'.git', 'build', 'review', '__pycache__', '.typst-build'}


def count_display_equations(text: str, is_typst: bool) -> int:
    if is_typst:
        return sum(1 for m in TYPST_MATH_SPAN_RE.finditer(text) if m.group(1)[:1].isspace() and m.group(1)[-1:].isspace())
    return len(MD_DISPLAY_EQ_RE.findall(text))


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open('rb') as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b''):
            h.update(chunk)
    return h.hexdigest()


def iter_doc_files(project: Path):
    for path in sorted(project.rglob('*')):
        if not path.is_file() or path.suffix.lower() not in ('.typ', '.md'):
            continue
        if any(part in SKIP_DIRS or part.startswith('.') for part in path.relative_to(project).parts):
            continue
        yield path


def strip_code_and_comments(text: str, is_typst: bool) -> str:
    cleaned = FENCED_CODE_RE.sub('', text)
    if is_typst:
        cleaned = TYPST_LINE_COMMENT_RE.sub('', cleaned)
    return cleaned


def resolve_asset(target: str, doc_path: Path, project: Path) -> Path | None:
    if '://' in target or target.startswith('data:'):
        return None
    clean = target.split('#', 1)[0].split('?', 1)[0]
    if not clean:
        return None
    if clean.startswith('/'):
        return (project / clean.lstrip('/')).resolve()
    local = (doc_path.parent / clean).resolve()
    if local.exists():
        return local
    return (project / clean).resolve()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('project', type=Path, help='Project root containing .typ/.md notes and assets.')
    parser.add_argument('--inventory', type=Path, help='Path to source_assets.py inventory.json (optional).')
    parser.add_argument('--pdf', type=Path, help='Compiled PDF to scan for heuristic text glitches (optional).')
    args = parser.parse_args()

    project = args.project.resolve(strict=True)
    errors: list[str] = []
    warnings: list[str] = []
    checked_assets: list[str] = []
    file_stats: list[dict] = []
    doc_files = list(iter_doc_files(project))

    # 1. Inventory verification if supplied or present at default location.
    inv_path = args.inventory
    if inv_path is None:
        default_inv = project / 'source-inventory' / 'inventory.json'
        if default_inv.is_file():
            inv_path = default_inv
    inventory_summary = None
    if inv_path is not None:
        inv_path = inv_path.resolve(strict=True)
        data = json.loads(inv_path.read_text(encoding='utf-8'))
        changed_or_missing = []
        for src in data.get('sources', []):
            p = Path(src['path'])
            if not p.is_file() or sha256_file(p) != src['sha256']:
                changed_or_missing.append(str(p))
        inventory_summary = {
            'inventory': str(inv_path),
            'total_sources': len(data.get('sources', [])),
            'changed_or_missing': changed_or_missing,
        }
        for bad in changed_or_missing:
            errors.append(f'Source changed or missing since inventory baseline: {bad}')

    # 2. Referenced assets, crop provenance, syntax glitches, hand-waving checks, and neutral stats.
    for doc in doc_files:
        rel = str(doc.relative_to(project))
        is_typst = doc.suffix.lower() == '.typ'
        text = doc.read_text(encoding='utf-8', errors='replace')
        prose_text = strip_code_and_comments(text, is_typst)
        pattern = TYPST_IMAGE_RE if is_typst else MD_IMAGE_RE
        asset_matches = pattern.findall(text)
        for target in asset_matches:
            resolved = resolve_asset(target, doc, project)
            if resolved is None:
                continue
            if not resolved.is_file():
                errors.append(f'Missing referenced figure in {rel}: {target}')
            else:
                checked_assets.append(str(resolved))
                if 'source' in resolved.parts and resolved.suffix.lower() in ('.png', '.pdf'):
                    if not resolved.with_suffix('.json').is_file():
                        warnings.append(f'Source crop lacks sidecar provenance JSON: {resolved.name}')
        if is_typst:
            for m in TYPST_DUP_REF_RE.finditer(prose_text):
                warnings.append(f'Possible duplicated reference supplement in {rel}: "{m.group(0)}" (Typst @ref adds supplement automatically)')
        for m in LITERAL_DUP_REF_RE.finditer(prose_text):
            warnings.append(f'Duplicated label text in {rel}: "{m.group(0)}"')
        for m in HANDWAVE_RE.finditer(prose_text):
            warnings.append(f'Possible skipped explanation or hand-off in {rel}: "{m.group(0)}"')
        if '\ufffd' in text:
            errors.append(f'Unicode replacement character (U+FFFD) found in {rel}')
        if '??' in prose_text and is_typst:
            warnings.append(f'Literal "??" found in {rel} (check for unresolved placeholder)')

        file_stats.append({
            'file': rel,
            'words': len(re.findall(r'\b\w+\b', prose_text)),
            'bullet_lines': len(BULLET_LINE_RE.findall(prose_text)),
            'display_equations': count_display_equations(prose_text, is_typst),
            'figure_references': len(asset_matches),
        })

    # 3. Optional compiled PDF heuristic check.
    pdf_summary = None
    if args.pdf is not None:
        pdf_path = args.pdf.resolve()
        if not pdf_path.is_file():
            errors.append(f'Compiled PDF not found: {pdf_path}')
        else:
            from pypdf import PdfReader
            reader = PdfReader(pdf_path)
            flagged = {'replacement_characters': [], 'double_question_marks': [], 'duplicate_ref_labels': [], 'blank_text_pages': []}
            for idx, page in enumerate(reader.pages, 1):
                txt = page.extract_text() or ''
                if '\ufffd' in txt:
                    flagged['replacement_characters'].append(idx)
                    errors.append(f'Compiled PDF page {idx} contains replacement character (U+FFFD)')
                if '??' in txt:
                    flagged['double_question_marks'].append(idx)
                    warnings.append(f'Compiled PDF page {idx} contains "??"')
                if LITERAL_DUP_REF_RE.search(txt):
                    flagged['duplicate_ref_labels'].append(idx)
                    warnings.append(f'Compiled PDF page {idx} contains duplicated reference label (e.g. "Equation Equation")')
                if not txt.strip():
                    flagged['blank_text_pages'].append(idx)
            pdf_summary = {'pdf': str(pdf_path), 'total_pages': len(reader.pages), 'flagged_pages': flagged}

    report = {
        'project': str(project),
        'documents_scanned': len(doc_files),
        'referenced_assets_verified': len(set(checked_assets)),
        'file_stats': file_stats,
        'inventory': inventory_summary,
        'pdf': pdf_summary,
        'errors': errors,
        'warnings': warnings,
        'passed_mechanical_checks': not errors,
        'human_or_agent_review': (
            'pending: mechanical audit checks paths, hashes, reference syntax, and hand-waving phrases only; '
            'it does not establish teachability, visual fidelity, or mathematical correctness'
        ),
    }
    print(json.dumps(report, indent=2))
    return 1 if errors else 0


if __name__ == '__main__':
    raise SystemExit(main())
