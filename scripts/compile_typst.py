#!/usr/bin/env python3
"""Compile native Typst sources using the CLI or this interpreter's binding."""

import argparse
from pathlib import Path
import shutil
import subprocess
import tempfile


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", required=True, type=Path)
    parser.add_argument("--font-path", action="append", default=[], type=Path,
                        help="Additional font directory (repeatable).")
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    root, source, output = (p.resolve() for p in (args.root, args.source, args.output))
    font_paths = [p.resolve() for p in args.font_path]
    output.parent.mkdir(parents=True, exist_ok=True)

    try:
        with tempfile.TemporaryDirectory(prefix=".typst-build-", dir=output.parent) as staging:
            pdf = Path(staging) / "compiled.pdf"
            cli = shutil.which("typst")
            if cli:
                cmd = [cli, "compile", "--root", str(root)]
                for fp in font_paths:
                    cmd.extend(["--font-path", str(fp)])
                cmd.extend([str(source), str(pdf)])
                subprocess.run(cmd, check=True)
                ver = subprocess.run([cli, "--version"], capture_output=True, text=True)
                version_str = ver.stdout.strip() if ver.returncode == 0 else "unknown version"
                backend = f"Typst CLI ({version_str})"
            else:
                try:
                    import typst
                except ImportError:
                    parser.exit(1, "No Typst CLI or Python typst binding is available.\n")
                kwargs = {"root": str(root)}
                if font_paths:
                    kwargs["font_paths"] = [str(fp) for fp in font_paths]
                pdf.write_bytes(typst.compile(str(source), **kwargs))
                backend = f"Python typst binding ({getattr(typst, '__version__', 'unknown version')})"
            if not pdf.read_bytes().startswith(b"%PDF-"):
                raise ValueError("Compiler did not produce a PDF")
            pdf.replace(output)
    except Exception as error:
        parser.exit(1, f"Native Typst build failed: {error}\n")
    print(f"Compiled {source} -> {output} with {backend}")


if __name__ == "__main__":
    main()
