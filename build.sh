#!/bin/bash
set -e
cd "$(dirname "$0")"
mkdir -p tmp/pdfs output/pdf
for pass in 1 2; do
  pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error -output-directory=tmp/pdfs strong-eth.tex > tmp/pdfs/pdflatex.log || { tail -n 35 tmp/pdfs/pdflatex.log; exit 1; }
done
cp tmp/pdfs/strong-eth.pdf output/pdf/PC5219.pdf
grep -E "Overfull|Underfull|Warning|Output written" tmp/pdfs/pdflatex.log || true
pdfinfo output/pdf/PC5219.pdf | head -n 19
pdftotext -layout output/pdf/PC5219.pdf tmp/pdfs/text.txt
pdftoppm -scale-to 890 -png output/pdf/PC5219.pdf tmp/pdfs/page
