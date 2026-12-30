# Research log, 23 December 2026

This early checkpoint records the arguments, checks and open steps at the time. Its assessment of individual claims predates the [complete report](../../pdf/report.pdf). See the [continuation notes](../../NEXT.md) for the subsequent changes.

## Best result so far

Every pair of positive integers $a\le b$ occurs in each fixed dimension $n\ge2$. In dimension one the pairs are exactly $(a,a)$. More strongly, one can prescribe every nondecreasing list of the $I_k$ simultaneously with the same list for $U_k$.

## Assumptions and definitions

Smooth irreducible complex projective varieties of positive dimension. Measure curves on their normalizations and varieties on smooth projective models. The project letters $C,T,U,S,I$ denote covering gonality, connecting gonality, degree of uni-irrationality, stable degree of irrationality and degree of irrationality. $I_k,U_k$ minimize the indicated invariants on integral $k$-folds through a general point.

## Argument and attempted counterexamples

For $1\le a_1\le\cdots\le a_n$, write $t_0=x_0$ and $t_i=x_i^{a_i}-t_{i-1}^{a_i+1}$. Take a smooth projective model of $t_n=1$. For every $c\ne0$, the affine level $t_i=c$ is smooth by the chain rule and integral by Eisenstein at $t_{i-1}-r$ for $r^{a_i+1}=-c$. Forgetting $x_i$ gives degree $a_i$. Mapping to $(x_i,t_{i-1})$ gives a plane curve of gonality $a_i$. At any point with every $t_j\ne0$, a $k$-fold dominating this curve has $T\ge a_i$, and a vertical one is in the preceding level. Induct for lower bounds and iterate fibers to attain them. This checks $a_i=1$, repeated values, the diagonal and the top and bottom dimensions. The argument gives $T=U=S=I=a_n$.

## Sources and checks

Definitions and inequalities checked in Bas v2 p. 4, Cone v2 p. 2, CMNP v1 p. 2. The realization argument is a deduction here, with no claim of priority. An independent proof review checked the vertical induction and the plane curves.

## Additional deductions in the research note

All of these are mathematical arguments in this investigation. Treat them as research proofs, not literature attributions or claims of priority.

- [Products](../../tex/products.tex). For $P=\prod a_i$ and primitive gonal pencils with $g_i>(a_i-1)(P-2)$, $T=U=S=I=P$ and $I_j=U_j$ equals the product of the $j$ smallest gonalities. For two factors the condition on just one suffices for $U=S=I=P$. There is a degree-$P$ map inequivalent to a product map even when both curves are very general.
- [Plane nets](../../tex/net.tex) give $U=S=I=2a$ for a hyperelliptic factor times any trigonal curve, any tetragonal curve of genus at least six, and other cases in the theorem. [Symmetric powers](../../tex/symmetric.tex) give $I_j=U_j=a^j$ in a high-genus range.
- [Line sections](../../tex/lines.tex) and [rational directions](../../tex/directions.tex) give a proposed proof of BCFS Conjecture 1.3 for $d\ge 2n$. The factor incidence removes the earlier range restriction, its boundary concentrates the residual cycle, and a marked-direction dimension bound excludes equality in that boundary. Independent review checked the exterior-power calculation, local gluing, bracket argument and quantifiers.
- [Complete intersections](../../tex/ci.tex) give a predicted-and-proved formula within the hypotheses stated there, including two exceptional fourfolds. Independent review checked these special cases and arithmetic. [Further cases](../../tex/edgeci.tex) treat three more types and the gap in degrees. [Small fibers](../../tex/shortci.tex) give a reduction for three further families, reviewed independently including the third trace at a double zero of the residue section. [Surface pencils](../../tex/cisurf.tex) and [threefold pencils](../../tex/cithree.tex) give the exact invariants in all three cases, independently checked including the two differential tests and the fixed and moving line cases.

- [Trace at equality](../../tex/alb.tex) gives $U\ge n+1$ in maximal Albanese dimension and a descent argument for stable maps. In particular $S=I$ for every abelian surface. [Symmetric powers](../../tex/gauss.tex) give $U(\operatorname{Sym}^n B)\ge n+2$ for $2\le n<g(B)$. The common kernels, images and descent argument were separately reviewed.
- [Stabilization](../../tex/stable.tex) gives a proposed proof of $S=T\Rightarrow I=T$ on every surface via a configuration of evaluation kernels and Hirzebruch’s inequality. [Low degree](../../tex/stablelow.tex) gives $I=S$ when $S=3$ and $p_g+q\ge2$, by looking at a relative Abel sum or using invariant periods of relative one-forms. Final checks pending.
- [Pryms](../../tex/prym.tex) give a generating tetragonal curve of geometric genus nine on every abelian fourfold. A marked period map is a submersion at a nodal plane quintic by the residue and cubic calculations. Independent review confirmed the two conormal computations and the isogeny argument. The very general value $C=4$ follows from CMNP.
- [Abelian examples](../../tex/av.tex) and [map and product laws](../../tex/maps.tex) collect the supporting bounds.

- [Residual points](../../tex/residual.tex) and [conic interpolation](../../tex/conics.tex) give $U=S=I=d-1$ for $d\ge 2n$, $n\ge4$ and $d\ge7$, $n=3$. A fresh check covered the trace on the total space, the normal determinant and the vertex argument. The [sextic](../../tex/sixx.tex) proof also gives $U=S=I=5$ for the very general sextic threefold. Independently checked frame contractions, integrability, obstruction and compactifications.
- [Adjacent degree](../../tex/adjacent.tex) gives $U=d-2$ at $d=2n-1$ for $n\ge4$, and $S=I=d-1$ there for $n\ge5$. It also classifies minimal correspondences at and above $2n$ in the ranges stated. A fresh check examined all cases, including the lower-dimensional interpolation, compactifications and stabilization.
- [Connecting curves](../../tex/multipoint.tex) give $C_\ell=d-1$ exactly for $\ell>n$ for very general hypersurfaces of degree $d\ge 2n$ apart from the quartic surface. The multi-point estimates imply $T-C\to\infty$ and give exact connecting gonality at dimensions nine and thirteen. A fresh audit checked the unique-relation argument, extension to rationally connected cycle bases, singularity bound and arithmetic.
- [Specialization](../../tex/family.tex) gives an upper bound $\lfloor(d+1)^2/4\rfloor$ for special surfaces, by analyzing a ruled valuation and the residual inverse cycle. [Cubic maps](../../tex/cubic.tex) and [plane duality](../../tex/cusps.tex) address a possible jump from three to four. The plane and cusp calculations and the divisor arguments have been independently reviewed. [Irregularity](../../tex/limits.tex) excludes all $q\ne2$ by a persistent cup product. [Transverse argument](../../tex/torsor.tex) gives a proposed reduction of the $q=2$ case to a special Albanese double cover when the fibration has genus at least two. [Ordered triples](../../tex/ordered.tex) gives a proposed proof excluding both remaining cases. The main new ingredient is a trace of the leading period coefficient on the two-dimensional surface of ordered triples of points of the bisection. Fresh reviews checked the transverse argument and both ordered triple constructions, yielding the specialization inequality for smooth families of surfaces when the general degree is at most three.

## Remaining gap and next step

Finish and verify the results on examples, complete intersections and connecting gonality. The formula for products in full generality and specialization of arbitrary smooth families are separate questions.
