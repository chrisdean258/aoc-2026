#!/usr/bin/env python3

import argparse
import glob
import markdown
import os
import sys
import pathspec

from pygments.formatters import HtmlFormatter
from pathlib import Path


def filter_gitignore(files):
    gitignore_path = Path(".gitignore")
    lines = gitignore_path.read_text().splitlines() if gitignore_path.exists() else []
    spec = pathspec.PathSpec.from_lines("gitwildmatch", lines)
    return [
        path for path in files
        if not spec.match_file(str(path))
    ]


def render(md_text):
    body = markdown.markdown(md_text, extensions=["fenced_code", "codehilite", "tables"])
    pygments_css = HtmlFormatter(style="monokai").get_style_defs(".codehilite")
    return f"""<!DOCTYPE html>
    <html>
    <head>
      <link rel="stylesheet" href="https://jsdelivr.net">
      <style>{pygments_css}</style>
    </head>
    <body>{body}</body>
    </html>"""

def render_single_file(filename, outfile, mkdir=False):
    with open(filename, "r") as f:
        text = f.read()
    html = render(text)
    outdir = os.path.split(outfile)[0]
    os.makedirs(outdir, exist_ok=True)
    with open(outfile, 'w') as f:
        f.write(html)

def render_dir(indir, outdir):
    files = glob.glob(f"{indir}/**/*.md", recursive=True)
    files = filter_gitignore(files)
    outs = []
    for file in files:
        d, f = os.path.split(file)
        if f.lower() == "readme.md":
            f = "index.html"
        else:
            f = f"{f[:-3]}.html"
        outs.append(os.path.join(outdir, d, f))
    for i, o in zip(files, outs):
        render_single_file(i, o, mkdir=True)


def main():
    parser = argparse.ArgumentParser(description='Render the site')
    parser.add_argument('file', help='File or directory to render')
    parser.add_argument('output', help='File or directory to ouput to')
    args = parser.parse_args()

    if os.path.isdir(args.file):
        render_dir(args.file, args.output)
    else:
        render_single_file(args.file, args.output)

    return 0


if __name__ == '__main__':
    sys.exit(main())

