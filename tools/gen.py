#!/usr/bin/env python3
"""Generate static redirect pages for GitHub Pages from links.tsv.

Usage: python3 tools/gen.py links.tsv docs
Each line "path<TAB>target<TAB>note" becomes docs/<path>/index.html.
Fails loudly on duplicate paths or non-http(s) targets.
"""
import html, os, re, shutil, sys

def main(src, out):
    rows, seen = [], set()
    for lineno, line in enumerate(open(src, encoding="utf-8"), 1):
        line = line.rstrip("\n")
        if not line or line.startswith("#"):
            continue
        path, target, note = line.split("\t")
        if not re.fullmatch(r"[a-z0-9-]+", path):
            sys.exit(f"{src}:{lineno}: bad path {path!r}")
        if path in seen:
            sys.exit(f"{src}:{lineno}: duplicate path {path!r}")
        if not re.match(r"https?://", target):
            sys.exit(f"{src}:{lineno}: target must be http(s): {target!r}")
        seen.add(path)
        rows.append((path, target, note))
    if os.path.isdir(out):
        shutil.rmtree(out)
    os.makedirs(out)
    page = ('<!doctype html><html lang="en"><head><meta charset="utf-8">'
            '<title>Redirecting to note {note} source</title>'
            '<meta name="robots" content="noindex">'
            '<link rel="canonical" href="{t}">'
            '<meta http-equiv="refresh" content="0; url={t}">'
            '<script>location.replace({js})</script></head>'
            '<body><p>Source for note {note}: <a href="{t}">{t}</a></p></body></html>\n')
    for path, target, note in rows:
        d = os.path.join(out, path)
        os.makedirs(d)
        t = html.escape(target, quote=True)
        js = '"' + target.replace("\\", "\\\\").replace('"', '\\"') + '"'
        with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
            f.write(page.format(t=t, js=js, note=html.escape(note)))
    with open(os.path.join(out, "CNAME"), "w") as f:
        f.write("books.pontovinte.com\n")
    with open(os.path.join(out, ".nojekyll"), "w") as f:
        f.write("")
    items = "".join(f'<li><a href="/{p}/">/{p}</a> (note {html.escape(n)}) &rarr; {html.escape(t)}</li>'
                    for p, t, n in rows)
    with open(os.path.join(out, "index.html"), "w", encoding="utf-8") as f:
        f.write('<!doctype html><html lang="en"><head><meta charset="utf-8">'
                '<title>Software Oriented to Change: source links</title></head><body>'
                '<h1>Software Oriented to Change</h1><p>Short links used in the book\'s notes.</p>'
                f'<ul>{items}</ul></body></html>\n')
    with open(os.path.join(out, "404.html"), "w", encoding="utf-8") as f:
        f.write('<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Link not found</title></head>'
                '<body><p>This short link does not exist. See the <a href="/">list of book links</a>.</p></body></html>\n')
    print(f"{len(rows)} links written to {out}")

if __name__ == "__main__":
    main(*sys.argv[1:3])
