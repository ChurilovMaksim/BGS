#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export TEXMFVAR=$PWD/.texmf-var TEXMFCONFIG=$PWD/.texmf-config TEXMFHOME=$PWD/.texmf-home
mkdir -p "$TEXMFVAR" "$TEXMFCONFIG" "$TEXMFHOME"
export TEXINPUTS=.:/usr/share/texlive/texmf-dist/tex//:/usr/share/texmf/tex//:
export TEXFONTS=/usr/share/texlive/texmf-dist/fonts//:/usr/share/texmf/fonts//:
export TEXFORMATS=$PWD: TEXFONTMAPS=$PWD:/usr/share/texlive/texmf-dist/fonts/map//:/usr/share/texmf/fonts/map//: T1FONTS=/usr/share/texlive/texmf-dist/fonts/type1//:/usr/share/texmf/fonts/type1//: ENCFONTS=/usr/share/texlive/texmf-dist/fonts/enc//:/usr/share/texmf/fonts/enc//:
if [[ ! -s pdflatex.fmt ]]; then pdftex -ini -etex -jobname=pdflatex -progname=pdflatex -interaction=nonstopmode /usr/share/texlive/texmf-dist/tex/latex/tex-ini-files/pdflatex.ini > format-build.log 2>&1; fi
if [[ ! -s pdftex.map ]]; then { cat /usr/share/texmf/fonts/map/dvips/lm/lm.map; cat /usr/share/texlive/texmf-dist/fonts/map/dvips/amsfonts/{cm,cmextra,symbols,latxfont,euler}.map; cat /usr/share/texlive/texmf-dist/fonts/map/dvips/rsfs/rsfs.map; } > pdftex.map; fi
for pass in 1 2 3; do pdflatex -halt-on-error -interaction=nonstopmode chapter_standalone.tex > pass-$pass.log 2>&1; cp chapter_standalone.log pass-$pass.full.log; done
