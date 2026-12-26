# =============================================================================
# Makefile — The Dark Engine / El Motor Oscuro / 暗引擎
# Compila los artículos en PDF (es, en, zh) y verifica los cálculos.
#
# Requisitos:
#   PDF:  TeX Live >= 2022  (pdflatex, xelatex, bibtex)  ó tectonic
#         El chino (ctex) requiere fuentes CJK: fonts-noto-cjk en Debian.
#   Datos: Python >= 3.9 (solo biblioteca estándar)
#
# Uso:
#   make            → compila los PDF y verifica los cálculos
#   make pdf        → solo los PDF
#   make es / en / zh → solo un PDF
#   make check      → ejecuta el script de cálculos
#   make clean      → elimina archivos auxiliares
#   make distclean  → elimina también los PDF
# =============================================================================

PDFLATEX  = pdflatex
XELATEX   = xelatex
BIBTEX    = bibtex
PYTHON    = python3

LATEXFLAGS  = -interaction=nonstopmode -halt-on-error
BIB     = references.bib
PDFS    = paper_es.pdf paper_en.pdf paper_zh.pdf

.PHONY: all pdf es en zh check clean distclean

all: pdf check

pdf: $(PDFS)

es: paper_es.pdf
en: paper_en.pdf
zh: paper_zh.pdf

# --- Español e inglés: pdflatex + bibtex + pdflatex × 2 ----------------------
# Si no tienes pdflatex, usa tectonic:  tectonic paper_es.tex
paper_es.pdf: paper_es.tex $(BIB)
	$(PDFLATEX) $(LATEXFLAGS) paper_es
	$(BIBTEX)   paper_es
	$(PDFLATEX) $(LATEXFLAGS) paper_es
	$(PDFLATEX) $(LATEXFLAGS) paper_es

paper_en.pdf: paper_en.tex $(BIB)
	$(PDFLATEX) $(LATEXFLAGS) paper_en
	$(BIBTEX)   paper_en
	$(PDFLATEX) $(LATEXFLAGS) paper_en
	$(PDFLATEX) $(LATEXFLAGS) paper_en

# --- Chino: xelatex + ctex ----------------------------------------------------
paper_zh.pdf: paper_zh.tex $(BIB)
	$(XELATEX) $(LATEXFLAGS) paper_zh
	$(BIBTEX)   paper_zh
	$(XELATEX) $(LATEXFLAGS) paper_zh
	$(XELATEX) $(LATEXFLAGS) paper_zh

# --- Verificación numérica ---------------------------------------------------
check:
	$(PYTHON) scripts/black_hole_energy.py

# --- Limpieza ----------------------------------------------------------------
clean:
	rm -f *.aux *.bbl *.blg *.log *.out *.toc *.lot *.lof \
	      *.fls *.fdb_latexmk *.synctex.gz *.nav *.snm *.vrb *.xdv

distclean: clean
	rm -f $(PDFS)
