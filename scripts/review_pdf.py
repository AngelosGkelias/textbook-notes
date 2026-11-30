#!/usr/bin/env python3
"""Render book pages or figure assets into bounded, labelled contact sheets with heuristic diagnostics."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
from PIL import Image, ImageDraw, ImageFont
from pypdf import PdfReader

DUPLICATE_REF_RE = re.compile(r'\b(Equation|Figure|Table|Section|Chapter)\s+\1\b')


def selected_pages(spec, total):
    if not spec:
        return list(range(1, total + 1))
    result = set()
    for term in spec.split(','):
        parts = term.strip().split('-')
        if len(parts) == 1:
            first = last = int(parts[0])
        elif len(parts) == 2:
            first, last = map(int, parts)
        else:
            raise ValueError(f'Invalid page selection: {term}')
        if not 1 <= first <= last <= total:
            raise ValueError(f'Page range {term} is outside 1..{total}.')
        result.update(range(first, last + 1))
    return sorted(result)


def sheets(items, out, per_sheet=None):
    try:
        font = ImageFont.load_default(size=14)
    except TypeError:
        font = ImageFont.load_default()
    landscape = 0
    for _, path in items:
        with Image.open(path) as probe:
            if probe.width > probe.height:
                landscape += 1
    is_landscape = bool(items) and landscape > len(items) / 2
    columns, cw, ch = (3, 420, 290) if is_landscape else (4, 300, 450)
    per_sheet = per_sheet or (12 if is_landscape else 16)
    paths = []
    for old in out.glob('review-sheet-*.jpg'):
        old.unlink()
    for start in range(0, len(items), per_sheet):
        group = items[start:start + per_sheet]
        canvas = Image.new('RGB', (columns * cw, ((len(group) + columns - 1) // columns) * ch), '#e6ebee')
        draw = ImageDraw.Draw(canvas)
        for i, (label, path) in enumerate(group):
            with Image.open(path) as source:
                im = source.convert('RGB')
            im.thumbnail((cw - 16, ch - 38))
            x, y = i % columns * cw, i // columns * ch
            canvas.paste(im, (x + (cw - im.width) // 2, y + 32))
            draw.text((x + 8, y + 8), label[:38], fill='#203443', font=font)
        target = out / f'review-sheet-{start // per_sheet + 1:03d}.jpg'
        canvas.save(target, quality=90)
        paths.append(str(target))
    return paths


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('pdf', type=Path, nargs='?')
    parser.add_argument('--images', type=Path, nargs='+', help='Review actual crop/new-figure raster assets instead of a book.')
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--pages', help='1-based selection, e.g. 1,3-8; default all PDF pages.')
    parser.add_argument('--scale', type=int, default=1100)
    args = parser.parse_args()
    if bool(args.pdf) == bool(args.images):
        parser.error('Provide either a PDF or --images, but not both.')
    if args.scale < 300:
        parser.error('--scale must be at least 300 pixels.')
    if args.images and args.pages:
        parser.error('--pages applies only to a PDF.')
    out = args.out.resolve()
    out.mkdir(parents=True, exist_ok=True)
    try:
        items = []
        if args.images:
            items = [(path.name, path.resolve(strict=True)) for path in args.images]
            report = {'mode': 'images', 'assets': [str(p) for _, p in items]}
        else:
            renderer = shutil.which('pdftoppm')
            if not renderer:
                raise RuntimeError('pdftoppm is required to render PDF pages.')
            pdf = args.pdf.resolve(strict=True)
            reader = PdfReader(pdf)
            pages = selected_pages(args.pages, len(reader.pages))
            flagged = {
                'replacement_characters': [],
                'double_question_marks': [],
                'duplicate_ref_labels': [],
                'blank_text_pages': [],
                'short_searchable_text': [],
            }
            report = {
                'mode': 'pdf',
                'pdf': str(pdf),
                'total_pages': len(reader.pages),
                'rendered_pages': pages,
                'bytes': pdf.stat().st_size,
                'text_diagnostics_are_heuristics': True,
                'flagged_pages': flagged,
                'pages': [],
            }
            for page_number in pages:
                page = reader.pages[page_number - 1]
                text = page.extract_text() or ''
                stripped = text.strip()
                box = page.cropbox
                w_pt, h_pt = float(box.width), float(box.height)
                if page.rotation in (90, 270):
                    w_pt, h_pt = h_pt, w_pt
                try:
                    img_count = len(page.images)
                except Exception:
                    img_count = None
                repl = text.count('\ufffd')
                qq = text.count('??')
                dup_refs = len(DUPLICATE_REF_RE.findall(text))
                blank = len(stripped) == 0
                short = len(stripped) < 150
                if repl:
                    flagged['replacement_characters'].append(page_number)
                if qq:
                    flagged['double_question_marks'].append(page_number)
                if dup_refs:
                    flagged['duplicate_ref_labels'].append(page_number)
                if blank:
                    flagged['blank_text_pages'].append(page_number)
                if short:
                    flagged['short_searchable_text'].append(page_number)
                report['pages'].append({
                    'pdf_page': page_number,
                    'width_pt': round(w_pt, 1),
                    'height_pt': round(h_pt, 1),
                    'orientation': 'landscape' if w_pt > h_pt else 'portrait',
                    'embedded_image_count': img_count,
                    'text_characters': len(stripped),
                    'replacement_characters': repl,
                    'double_question_marks': qq,
                    'duplicate_ref_labels': dup_refs,
                    'blank_text_page': blank,
                    'short_searchable_text': short,
                })
                base = out / f'page-{page_number:04d}'
                subprocess.run(
                    [renderer, '-f', str(page_number), '-l', str(page_number),
                     '-scale-to', str(args.scale), '-singlefile', '-png', str(pdf), str(base)],
                    check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True,
                )
                items.append((f'PDF page {page_number}', base.with_suffix('.png')))
        report['contact_sheets'] = sheets(items, out)
        report['visual_review'] = 'pending: rendering does not establish visual inspection or technical correctness'
        report['review_required'] = 'Open all contact sheets and inspect dense/new/suspicious pages or assets at readable resolution.'
        target = out / 'review-report.json'
        target.write_text(json.dumps(report, indent=2), encoding='utf-8')
        summary = {'report': str(target), 'rendered_items': len(items), 'contact_sheets': report['contact_sheets']}
        if 'flagged_pages' in report:
            summary['flagged_pages'] = report['flagged_pages']
        print(json.dumps(summary, indent=2))
        return 0
    except subprocess.CalledProcessError as error:
        detail = (error.stderr or '').strip()
        print(f'Error: {error}' + (f'\n{detail}' if detail else ''), file=sys.stderr)
        return 1
    except (ValueError, OSError, RuntimeError) as error:
        print(f'Error: {error}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
