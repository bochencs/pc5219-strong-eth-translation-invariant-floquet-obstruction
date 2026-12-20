#!/bin/bash
set -e
cd "$(dirname "$0")"
mkdir -p tmp/arithmetic output/pdf
for pass in 1 2; do
  pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error -output-directory=tmp/arithmetic arithmetic.tex > tmp/arithmetic/pdflatex.log || { tail -n 35 tmp/arithmetic/pdflatex.log; exit 1; }
done
cp tmp/arithmetic/arithmetic.pdf output/pdf/PC5219-arithmetic.pdf
grep -E "Overfull|Underfull|Warning|Output written" tmp/arithmetic/pdflatex.log || true
pdfinfo output/pdf/PC5219-arithmetic.pdf | head -n 19
pdftotext -layout output/pdf/PC5219-arithmetic.pdf tmp/arithmetic/text.txt
pdftoppm -scale-to 890 -png output/pdf/PC5219-arithmetic.pdf tmp/arithmetic/page
