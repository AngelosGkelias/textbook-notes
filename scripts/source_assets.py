#!/usr/bin/env python3
"""Inventory immutable course sources, detect changes on resume, and crop PDF pages."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
from pypdf import PdfReader, PdfWriter
from pypdf.generic import RectangleObject

TEXT_SUFFIXES = {'.md', '.txt', '.tex', '.typ', '.rst', '.csv', '.json', '.yaml', '.yml', '.py'}
OFFICE_SUFFIXES = {'.pptx', '.ppt', '.docx', '.doc', '.odp', '.odt'}
IMAGE_SUFFIXES = {'.png', '.jpg', '.jpeg', '.webp', '.tif', '.tiff', '.bmp', '.svg'}


def digest(path: Path) -> str:
    h = hashlib.sha256()
    with path.open('rb') as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b''):
            h.update(chunk)
    return h.hexdigest()


def text_digest(text: str) -> str:
    return hashlib.sha256(text.encode('utf-8')).hexdigest()[:16]


def slug(value: str) -> str:
    return re.sub(r'[^a-zA-Z0-9-]+', '-', value).strip('-')[:60] or 'source'


def read_pdf(path: Path):
    reader = PdfReader(path)
    if reader.is_encrypted and not reader.decrypt(''):
        raise ValueError(f'Password-protected PDF requires an authorized decrypted working copy: {path}')
    return reader


def inspect_pdf_pages(source: Path):
    reader = read_pdf(source)
    text_parts, pages = [], []
    for number, page in enumerate(reader.pages, 1):
        text = page.extract_text() or ''
        try:
            image_count = len(page.images)
        except Exception:
            image_count = None
        text_parts.append(f'\n=== SOURCE {source.name} | PDF PAGE {number} ===\n{text}\n')
        pages.append({
            'pdf_page': number,
            'rotation': page.rotation,
            'media_box': [float(x) for x in page.mediabox],
            'visible_crop_box': [float(x) for x in page.cropbox],
            'text_characters': len(text.strip()),
            'text_sha256': text_digest(text),
            'embedded_image_count': image_count,
            'needs_visual_or_ocr_review': len(text.strip()) < 30,
        })
    return pages, ''.join(text_parts)


def inventory(args):
    out = args.out.resolve()
    if (out / 'inventory.json').exists():
        raise FileExistsError('Inventory baseline already exists; use a new output directory to preserve it.')
    sources = list(dict.fromkeys(p.resolve(strict=True) for p in args.sources))
    records = []
    out.mkdir(parents=True, exist_ok=True)
    for source in sources:
        source_hash = digest(source)
        source_id = f'{slug(source.stem)}-{source_hash[:8]}'
        suffix = source.suffix.lower()
        if suffix == '.pdf':
            pages, full_text = inspect_pdf_pages(source)
            text_path = out / f'{source_id}.txt'
            text_path.write_text(full_text, encoding='utf-8')
            records.append({
                'id': source_id,
                'kind': 'pdf',
                'path': str(source),
                'sha256': source_hash,
                'bytes': source.stat().st_size,
                'page_count': len(pages),
                'numbered_text': text_path.name,
                'pages': pages,
            })
        else:
            record = {
                'id': source_id,
                'kind': 'file',
                'suffix': suffix,
                'path': str(source),
                'sha256': source_hash,
                'bytes': source.stat().st_size,
                'page_count': 0,
            }
            if suffix in TEXT_SUFFIXES:
                raw_text = source.read_text(encoding='utf-8', errors='replace')
                record['line_count'] = len(raw_text.splitlines())
                record['text_characters'] = len(raw_text.strip())
            elif suffix in OFFICE_SUFFIXES:
                record['note'] = 'Convert a working copy to PDF (e.g., via LibreOffice) for visual survey and cropping.'
            elif suffix in IMAGE_SUFFIXES and suffix != '.svg':
                try:
                    from PIL import Image
                    with Image.open(source) as im:
                        record['image_size'] = [im.width, im.height]
                except Exception:
                    pass
            records.append(record)
    target = out / 'inventory.json'
    target.write_text(json.dumps({'schema_version': 1, 'sources': records}, indent=2), encoding='utf-8')
    print(json.dumps({
        'inventory': str(target),
        'sources': len(records),
        'total_pages': sum(r.get('page_count', 0) for r in records),
    }, indent=2))


def verify(args):
    data = json.loads(args.inventory.read_text(encoding='utf-8'))
    failures = []
    for source in data['sources']:
        path = Path(source['path'])
        if not path.is_file() or digest(path) != source['sha256']:
            failures.append(str(path))
    print(json.dumps({
        'verified_sources': len(data['sources']) - len(failures),
        'changed_or_missing': failures,
    }, indent=2))
    return bool(failures)


def diff_inventory(args):
    data = json.loads(args.inventory.read_text(encoding='utf-8'))
    tracked = set()
    unchanged, changed, missing = [], [], []
    for source in data['sources']:
        path = Path(source['path'])
        tracked.add(path.resolve() if path.exists() else path)
        if not path.is_file():
            missing.append({'id': source['id'], 'path': str(path)})
            continue
        current_hash = digest(path)
        if current_hash == source['sha256']:
            unchanged.append({'id': source['id'], 'path': str(path)})
            continue
        entry = {
            'id': source['id'],
            'path': str(path),
            'previous_sha256': source['sha256'],
            'current_sha256': current_hash,
        }
        if source.get('kind', 'pdf') == 'pdf' and path.suffix.lower() == '.pdf':
            try:
                new_pages, _ = inspect_pdf_pages(path)
                old_by_page = {p['pdf_page']: p for p in source.get('pages', [])}
                changed_pages = []
                for p in new_pages:
                    old = old_by_page.get(p['pdf_page'])
                    if not old or old.get('text_sha256') != p['text_sha256'] or old.get('visible_crop_box') != p['visible_crop_box'] or old.get('rotation') != p['rotation']:
                        changed_pages.append(p['pdf_page'])
                entry['previous_page_count'] = source.get('page_count', len(old_by_page))
                entry['current_page_count'] = len(new_pages)
                entry['text_or_geometry_changed_pages'] = changed_pages
                entry['visual_note'] = 'Matching extracted text does not prove unchanged graphics; inspect changed or unproven pages visually.'
            except Exception as err:
                entry['pdf_diff_error'] = str(err)
        changed.append(entry)
    untracked = []
    for extra in args.sources:
        resolved = extra.resolve()
        if resolved not in tracked:
            untracked.append(str(resolved))
    print(json.dumps({
        'inventory': str(args.inventory.resolve()),
        'unchanged': unchanged,
        'changed': changed,
        'missing': missing,
        'untracked': untracked,
    }, indent=2))
    return 0


def crop(args):
    source = args.source.resolve(strict=True)
    left, top, right, bottom = args.bounds
    if not (0 <= left < right <= 1 and 0 <= top < bottom <= 1):
        raise ValueError('Bounds must satisfy 0 <= left < right <= 1 and 0 <= top < bottom <= 1.')
    if args.dpi < 72 or args.dpi > 1200:
        raise ValueError('DPI must be between 72 and 1200.')
    renderer = shutil.which('pdftoppm')
    if not renderer:
        raise RuntimeError('pdftoppm is required to produce and verify the crop PNG.')
    reader = read_pdf(source)
    if not 1 <= args.page <= len(reader.pages):
        raise ValueError(f'Page must be 1..{len(reader.pages)} (1-based PDF page).')
    writer = PdfWriter()
    page = writer.add_page(reader.pages[args.page - 1])
    original_rotation = page.rotation
    if original_rotation:
        page.transfer_rotation_to_content()
    base = page.cropbox
    x0, y0, width, height = float(base.left), float(base.bottom), float(base.width), float(base.height)
    rect = RectangleObject([x0 + left * width, y0 + (1 - bottom) * height,
                            x0 + right * width, y0 + (1 - top) * height])
    page.mediabox = rect
    page.cropbox = rect
    source_hash = digest(source)
    signature = hashlib.sha256(json.dumps([source_hash, args.page, args.bounds, args.dpi]).encode()).hexdigest()[:12]
    stem = f'{slug(source.stem)}-p{args.page:04d}-{signature}'
    out = args.out.resolve()
    out.mkdir(parents=True, exist_ok=True)
    pdf_path, png_path = out / f'{stem}.pdf', out / f'{stem}.png'
    if pdf_path == source:
        raise ValueError('A crop output must not overwrite its source.')
    with pdf_path.open('wb') as stream:
        writer.write(stream)
    subprocess.run([renderer, '-cropbox', '-r', str(args.dpi), '-singlefile', '-png',
                    str(pdf_path), str(out / stem)], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True)
    record = {
        'source': str(source),
        'source_sha256': source_hash,
        'pdf_page': args.page,
        'bounds': args.bounds,
        'bounds_basis': 'upright visible CropBox, normalized left/top/right/bottom',
        'original_rotation': original_rotation,
        'crop_size_pt': [float(rect.width), float(rect.height)],
        'dpi': args.dpi,
        'crop_pdf': str(pdf_path),
        'png': str(png_path),
        'visual_review': 'pending: inspect actual PNG and final display size',
    }
    record_path = out / f'{stem}.json'
    record_path.write_text(json.dumps(record, indent=2), encoding='utf-8')
    print(json.dumps({'record': str(record_path), **record}, indent=2))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    p = sub.add_parser('inventory', help='Create a hash baseline (and PDF page-numbered text) for explicit sources.')
    p.add_argument('--out', type=Path, required=True)
    p.add_argument('sources', type=Path, nargs='+')
    p.set_defaults(run=inventory)
    p = sub.add_parser('verify', help='Check source hashes against the initial inventory.')
    p.add_argument('inventory', type=Path)
    p.set_defaults(run=verify)
    p = sub.add_parser('diff', help='Report unchanged, changed (with page diffs), missing, and untracked sources for resume.')
    p.add_argument('inventory', type=Path)
    p.add_argument('sources', type=Path, nargs='*')
    p.set_defaults(run=diff_inventory)
    p = sub.add_parser('crop', help='Render a measured crop from an upright visible source page.')
    p.add_argument('--source', type=Path, required=True)
    p.add_argument('--page', type=int, required=True)
    p.add_argument('--bounds', type=float, nargs=4, metavar=('LEFT', 'TOP', 'RIGHT', 'BOTTOM'), required=True)
    p.add_argument('--out', type=Path, required=True)
    p.add_argument('--dpi', type=int, default=300)
    p.set_defaults(run=crop)
    args = parser.parse_args()
    try:
        return int(args.run(args) or 0)
    except subprocess.CalledProcessError as error:
        detail = (error.stderr or '').strip()
        print(f'Error: {error}' + (f'\n{detail}' if detail else ''), file=sys.stderr)
        return 1
    except (ValueError, OSError, RuntimeError) as error:
        print(f'Error: {error}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
