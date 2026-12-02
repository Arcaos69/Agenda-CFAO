#!/usr/bin/env python3
"""Génère la version « artefact » (sans doctype/head/body) à partir de index.html.

Usage : python3 scripts/build-artifact.py [sortie]   (défaut : dist/planner.html)
index.html reste la source unique ; l'artefact claude.ai est publié depuis le fichier généré.
"""
import pathlib, re, sys

root = pathlib.Path(__file__).resolve().parent.parent
out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else root / "dist" / "planner.html"

s = (root / "index.html").read_text(encoding="utf-8")
s = re.sub(r"<!DOCTYPE html>\s*<html[^>]*>\s*<head>\s*", "", s)
s = re.sub(r'\s*<meta (charset|name="viewport")[^>]*>', "", s)
s = re.sub(r"<title>.*?</title>", "<title>Planner du lendemain</title>", s)
s = s.replace("</head>", "").replace("</html>", "")
s = s.replace('<body class="', '<div class="', 1).replace("</body>", "</div>")
s = s.replace("body { -webkit-font-smoothing: antialiased; }",
              ":root { color-scheme: light; } body { -webkit-font-smoothing: antialiased; background:#f8fafc; }")

out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(s.strip() + "\n", encoding="utf-8")
print(f"Artefact généré : {out}")
