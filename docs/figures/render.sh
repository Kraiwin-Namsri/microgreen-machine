#!/bin/sh
# Rendert alle SVG's naar PNG (600 dpi) voor Word.
set -e
cd "$(dirname "$0")"
python3 make_figures.py
for lang in nl en; do
  mkdir -p "png/$lang"
  for f in svg/$lang/*.svg; do
    n=$(basename "$f" .svg)
    inkscape "$f" --export-type=png --export-dpi="${DPI:-600}" --export-filename="png/$lang/$n.png" 2>/dev/null
  done
done
echo rendered
