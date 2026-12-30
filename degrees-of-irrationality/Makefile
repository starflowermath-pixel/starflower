# Run make from degrees-of-irrationality/. Builds never overwrite the dated PDFs.
LATEXMK = latexmk -norc -pdf -silent -no-shell-escape -halt-on-error -interaction=nonstopmode -file-line-error
PYTHON ?= python3

.PHONY: all report pairs check index history example compare sage lean

all: pairs report

pairs report:
	mkdir -p build/$@
	cd tex && $(LATEXMK) -outdir=../build/$@ ./$@.tex

check: all
	$(PYTHON) tools/verify.py

index: report
	$(PYTHON) tools/sections.py > build/SECTIONS.md
	cp build/SECTIONS.md SECTIONS.md

history:
	mkdir -p build/irrationality build/proofs
	cd tex && $(LATEXMK) -outdir=../build/irrationality ../archive/2026-12-23/irrationality.tex
	cd tex && $(LATEXMK) -outdir=../build/proofs ../archive/2026-12-24/proofs.tex

example:
	mkdir -p build/gonality
	cd checks/example && $(LATEXMK) -outdir=../../build/gonality ./gonality.tex

compare: all history example
	$(PYTHON) tools/verify.py --compare

sage:
	cd checks && sage example/bounds.py

lean:
	cd checks && lake build Bounds
