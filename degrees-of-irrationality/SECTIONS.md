# Report sections

Open the [complete report](pdf/report.pdf) or follow a section title to its LaTeX file. Page numbers refer to the PDF. The last column links to other sections explicitly cited by label, including forward references. Some arguments also use unstated dependencies.

The [entry point](tex/report.tex) sets the order. The opening pages contain [conventions](tex/opening.tex), the [guide and contents](tex/guide.tex) and the [updated quartic bound](tex/closing33.tex). See the [continuation notes](NEXT.md) for outstanding cases.

## Realization and functoriality

| § | PDF pages | Title and source | Refers to |
| ---: | --- | --- | --- |
| 1 | 10–11 | [Realization in every dimension](tex/realization.tex) | — |
| 2 | 12–14 | [Maps, fibrations and products](tex/maps.tex) | [1](tex/realization.tex), [3](tex/products.tex), [19](tex/av.tex) |

## Products and symmetric powers of curves

| § | PDF pages | Title and source | Refers to |
| ---: | --- | --- | --- |
| 3 | 15–19 | [Products of curves](tex/products.tex) | — |
| 4 | 20–23 | [Products with a hyperelliptic curve](tex/net.tex) | [3](tex/products.tex) |
| 5 | 24–30 | [Varying a curve in moduli](tex/deform.tex) | [3](tex/products.tex) |
| 6 | 31 | [Repeated projections in a correspondence](tex/deformplus.tex) | [3](tex/products.tex), [5](tex/deform.tex) |
| 7 | 32–34 | [Connecting and common curves for two factors](tex/joint.tex) | [3](tex/products.tex), [5](tex/deform.tex), [6](tex/deformplus.tex) |
| 8 | 35–37 | [A stronger bound from a plane net](tex/netsplus.tex) | [5](tex/deform.tex), [6](tex/deformplus.tex), [7](tex/joint.tex) |
| 9 | 38–40 | [Using the plane quartic factor](tex/quarticprod.tex) | [5](tex/deform.tex), [8](tex/netsplus.tex) |
| 10 | 41–44 | [The second use of a variation](tex/quartictrace.tex) | [5](tex/deform.tex), [8](tex/netsplus.tex), [9](tex/quarticprod.tex) |
| 11 | 45–48 | [The common fixed scheme](tex/fixedzero.tex) | [8](tex/netsplus.tex), [9](tex/quarticprod.tex), [10](tex/quartictrace.tex) |
| 12 | 49 | [Descent and the finite scheme](tex/quarticdetails.tex) | [8](tex/netsplus.tex), [9](tex/quarticprod.tex), [11](tex/fixedzero.tex) |
| 13 | 50–55 | [Two plane quartics and a projectivity](tex/plane33.tex) | [5](tex/deform.tex), [6](tex/deformplus.tex), [9](tex/quarticprod.tex), [10](tex/quartictrace.tex), [11](tex/fixedzero.tex), [12](tex/quarticdetails.tex) |
| 14 | 56–59 | [Using the residual eight points](tex/plane33bis.tex) | [13](tex/plane33.tex) |
| 15 | 60–62 | [Stabilizers of length-eight divisors](tex/quarticjets.tex) | [13](tex/plane33.tex), [14](tex/plane33bis.tex) |
| 16 | 63–64 | [Symmetric powers of curves](tex/symmetric.tex) | [3](tex/products.tex) |

## Trace, abelian varieties and stabilization

| § | PDF pages | Title and source | Refers to |
| ---: | --- | --- | --- |
| 17 | 65–67 | [Trace, equality and stabilization](tex/alb.tex) | [3](tex/products.tex) |
| 18 | 68–69 | [A test on symmetric powers](tex/gauss.tex) | [17](tex/alb.tex) |
| 19 | 70–72 | [Abelian varieties](tex/av.tex) | [17](tex/alb.tex), [23](tex/prym.tex) |
| 20 | 73–78 | [When stabilization preserves the degree on surfaces](tex/stable.tex) | [2](tex/maps.tex), [17](tex/alb.tex), [19](tex/av.tex) |
| 21 | 79–81 | [Degree three after stabilization](tex/stablelow.tex) | [17](tex/alb.tex), [20](tex/stable.tex) |
| 22 | 82 | [Two details of the stabilization argument](tex/stabnotes.tex) | [2](tex/maps.tex), [20](tex/stable.tex) |
| 23 | 83–86 | [Covering gonality of abelian fourfolds](tex/prym.tex) | — |

## Very general hypersurfaces

| § | PDF pages | Title and source | Refers to |
| ---: | --- | --- | --- |
| 24 | 87–90 | [Very general hypersurfaces](tex/lines.tex) | — |
| 25 | 91–95 | [Rational curves in the directions of contact](tex/directions.tex) | [24](tex/lines.tex) |
| 26 | 96–99 | [Residual points and moving lines](tex/residual.tex) | [3](tex/products.tex), [24](tex/lines.tex) |
| 27 | 100–104 | [The conic case at degree twice the dimension](tex/conics.tex) | [26](tex/residual.tex) |
| 28 | 105–114 | [A very general sextic threefold](tex/sixx.tex) | [24](tex/lines.tex), [26](tex/residual.tex), [27](tex/conics.tex) |
| 29 | 115–125 | [The degree with finitely many lines](tex/adjacent.tex) | [25](tex/directions.tex), [26](tex/residual.tex), [27](tex/conics.tex), [28](tex/sixx.tex) |
| 30 | 126–133 | [How many points can a low-gonality curve join?](tex/multipoint.tex) | [17](tex/alb.tex), [24](tex/lines.tex), [25](tex/directions.tex), [26](tex/residual.tex), [27](tex/conics.tex), [28](tex/sixx.tex), [38](tex/ci.tex) |

## Smooth hypersurfaces without a generality assumption

| § | PDF pages | Title and source | Refers to |
| ---: | --- | --- | --- |
| 31 | 134–143 | [Smooth hypersurface threefolds without generality](tex/special3.tex) | [2](tex/maps.tex), [20](tex/stable.tex), [38](tex/ci.tex) |
| 32 | 144–155 | [A lower bound for every smooth hypersurface](tex/plucker.tex) | [26](tex/residual.tex), [29](tex/adjacent.tex), [31](tex/special3.tex), [38](tex/ci.tex) |
| 33 | 156 | [Removing the extra degree threshold](tex/pluckerplus.tex) | [32](tex/plucker.tex) |
| 34 | 157–165 | [Two units left in the ramification inequality](tex/plucker2.tex) | [32](tex/plucker.tex), [33](tex/pluckerplus.tex), [35](tex/linear2.tex), [36](tex/quad2.tex) |
| 35 | 166–171 | [Lines meeting a fixed linear space](tex/linear2.tex) | [32](tex/plucker.tex), [34](tex/plucker2.tex) |
| 36 | 172–177 | [Small degree and a pencil of quadrics](tex/quad2.tex) | [32](tex/plucker.tex), [34](tex/plucker2.tex), [35](tex/linear2.tex), [37](tex/scroll2.tex) |
| 37 | 178–183 | [Two marks on a cubic](tex/scroll2.tex) | [32](tex/plucker.tex), [34](tex/plucker2.tex), [36](tex/quad2.tex) |

## Complete intersections

| § | PDF pages | Title and source | Refers to |
| ---: | --- | --- | --- |
| 38 | 184–191 | [Complete intersections with one large degree](tex/ci.tex) | [24](tex/lines.tex), [25](tex/directions.tex) |
| 39 | 192–195 | [Low-dimensional directions and a gap](tex/edgeci.tex) | [29](tex/adjacent.tex), [38](tex/ci.tex) |
| 40 | 196–204 | [The last two direction spaces of dimension three](tex/borderci.tex) | [24](tex/lines.tex), [25](tex/directions.tex), [38](tex/ci.tex), [39](tex/edgeci.tex) |
| 41 | 205–209 | [Several points on a complete intersection](tex/manyci.tex) | [25](tex/directions.tex), [30](tex/multipoint.tex), [38](tex/ci.tex) |
| 42 | 210–222 | [Three complete intersection calculations](tex/shortci.tex) | [27](tex/conics.tex), [29](tex/adjacent.tex), [38](tex/ci.tex) |
| 43 | 223–227 | [Conic pencils on two surfaces](tex/cisurf.tex) | [2](tex/maps.tex), [42](tex/shortci.tex) |
| 44 | 228–234 | [A threefold on a cubic fourfold](tex/cithree.tex) | [25](tex/directions.tex), [26](tex/residual.tex), [38](tex/ci.tex), [42](tex/shortci.tex), [43](tex/cisurf.tex) |

## Families and specialization

| § | PDF pages | Title and source | Refers to |
| ---: | --- | --- | --- |
| 45 | 235–238 | [Independent changes of the two invariants](tex/jumps.tex) | [2](tex/maps.tex), [3](tex/products.tex), [19](tex/av.tex) |
| 46 | 239–241 | [Families and specialization](tex/family.tex) | [19](tex/av.tex) |
| 47 | 242–245 | [A restriction on cubic specialization](tex/cubic.tex) | [46](tex/family.tex) |
| 48 | 246–250 | [The nine cusps of a dual cubic](tex/cusps.tex) | [46](tex/family.tex), [47](tex/cubic.tex) |
| 49 | 251–252 | [Irregularity and the cubic limit](tex/limits.tex) | [17](tex/alb.tex), [46](tex/family.tex), [48](tex/cusps.tex) |
| 50 | 253–259 | [A further test for the surface limit](tex/torsor.tex) | [47](tex/cubic.tex) |
| 51 | 260–268 | [Ordered triples and the last surface case](tex/ordered.tex) | [19](tex/av.tex), [46](tex/family.tex), [49](tex/limits.tex), [50](tex/torsor.tex) |

Run `make index` after changing the section order, pagination, titles or cross-references.
