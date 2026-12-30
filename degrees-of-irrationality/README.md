# Covering gonality and degree of irrationality

[Four-page proof](pdf/pairs.pdf) · [Full report](pdf/report.pdf) · [Section index](SECTIONS.md) · [Where to continue](NEXT.md) · [Literature review](literature/README.md)

Which pairs of covering gonality and degree of irrationality can occur? How can we compute them for explicit varieties? How do they change under maps, products and specialization?

These are AI-assisted research notes on smooth integral complex projective varieties. The report is the **24 December 2026** working draft. It contains proposed proofs that need independent mathematical review. The [literature tables](literature/README.md) separately record results attributed to the cited sources.

## A starting point

The proposed classification is that every pair of integers $1\le a\le b$ occurs in every fixed dimension at least two. Curves give exactly the diagonal. For a surface, take a smooth projective model of

$$
z^b-(y^a-x^{a+1})^{b+1}=1.
$$

Forgetting $z$ gives a degree-$b$ map to the plane. Recording $(z,y^a-x^{a+1})$ gives a fibration over a curve of gonality $b$ with general fiber of gonality $a$. The [short proof](pdf/pairs.pdf) explains the lower bounds and the higher-dimensional construction. Both documents use the [same source for this argument](tex/realization.tex).

## Find an argument

The notation is $C$ for covering gonality, $T$ for connecting gonality, $U$ for degree of uni-irrationality, $S$ for stable degree of irrationality and $I$ for degree of irrationality. The conventions on page 2 give $C\le T\le U\le S\le I$.

| Topic | Report pages | Starting files |
| --- | ---: | --- |
| Pair classification and maps | 10–14 | [Realization](tex/realization.tex) · [Maps](tex/maps.tex) |
| Products and symmetric powers of curves | 15–64 | [Products](tex/products.tex) · [Variation](tex/deform.tex) · [Two quartics](tex/plane33.tex) |
| Trace, abelian varieties and stabilization | 65–86 | [Trace](tex/alb.tex) · [Abelian varieties](tex/av.tex) · [Pryms](tex/prym.tex) |
| Very general hypersurfaces | 87–133 | [Line sections](tex/lines.tex) · [Contact directions](tex/directions.tex) · [Several points](tex/multipoint.tex) |
| Bounds for every smooth hypersurface | 134–183 | [Threefolds](tex/special3.tex) · [General dimension](tex/plucker.tex) |
| Complete intersections | 184–234 | [One large degree](tex/ci.tex) · [Three explicit cases](tex/shortci.tex) |
| Families and specialization | 235–268 | [Independent changes](tex/jumps.tex) · [Specialization](tex/family.tex) · [Final case](tex/ordered.tex) |

For two independently very general plane quartics, **page 9 updates page 3**. The final proposed lower bound for $U$ is 8. The [remaining degree-eight case](NEXT.md#two-plane-quartics) is a good place to continue.

## Work from source

Run these commands in `degrees-of-irrationality/`. The PDF build needs GNU Make, `latexmk` and a TeX Live installation with pdfLaTeX, NewTX, `cleveref` and the [preamble packages](tex/preamble.tex). The checks use Python 3.11 or later. No network connection, Lean or Sage is needed to build the report once TeX is installed.

```sh
make pairs      # build/pairs/pairs.pdf
make report     # build/report/report.pdf
make check      # compile both, check local links, references and the index
```

Edit a section in [tex/](tex/) and check its place in [report.tex](tex/report.tex). Run `make index` if the titles, order, page ranges or cross-references change. The build writes to `build/`, leaving the supplied PDFs intact. [Build and review instructions](CONTRIBUTING.md) describe how to compare snapshots and submit an argument.

## Supporting material

- The [21 December review](literature/README.md), [print version](literature/Irrationality.pdf), [workbook](literature/Measures.xlsx) and [BibTeX database](literature/Irrationality.bib) share citation keys.
- The [Lean and Sage checks](checks/README.md) concern one arithmetic step in the hypersurface bounds. The geometric arguments remain subject to review.
- The [archive](archive/README.md) separates earlier drafts and a superseded calculation from the active source files.
