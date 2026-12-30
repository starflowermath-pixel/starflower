# Where to continue

These are gaps and review tasks in the [24 December report](pdf/report.pdf). They describe the scope of this draft. Check later literature before making a claim about the status of a problem.

## Two plane quartics

Let $B,D$ be independently very general plane quartics. The product of trigonal pencils gives $I(B\times D)\le9$. The proposed conclusion on page 9 is

$$
C=3,\qquad T\ge7,\qquad 8\le U\le S\le I\le9 .
$$

The extra lower bound concerns $U$. A connecting curve need not supply a correspondence with a rational parameter surface.

**What remains.** [Proposition 13.1](tex/plane33.tex) reduces a plane correspondence of degree below nine to eight points with distinct projections on each factor. Their eight paired canonical tensors span a seven-dimensional vector space. The [residual calculation](tex/plane33bis.tex) and [corrected stabilizer argument](tex/quarticjets.tex) address the smaller span. At a flex the fourth-order coefficient matters. Use `quarticjets.tex` for `sec:plane33end`.

**A possible next step.** Start with the unique linear relation on the eight tensors. Check which tangent pencils can be recovered from the Schiffer displacements in [Lemma 5.2](tex/deform.tex). The unfinished approach is to lift two independent moduli directions, compare their traces and analyze the commutator and the resulting period constraint. The draft contains no contradiction in rank seven. Excluding the last correspondence would give $U=S=I=9$. Constructing one would give $U=8$ and leave the two higher invariants to check.

## Connecting gonality in dimension fourteen

For a very general hypersurface of dimension $14$ and degree $d\ge28$, [Theorem 30.1](tex/multipoint.tex) leaves

$$
d-6\le T\le d-5 .
$$

The first test is whether a family of $(d-6)$-gonal curves can pass through two general points. With $h=6$ and two marks, the additional estimate in that theorem gives $42\le44$, which does not rule it out. Locate the loss in the marked-family dimension count before trying to strengthen the estimate. The [arithmetic example](checks/README.md) concerns a different bound, for one general point.

## Specialization of surface maps

The draft treats the comparison $I_0\le I_{\mathrm{vg}}$ when the very general fiber has degree of irrationality at most three. The separate question of closedness of degree sublevel sets has different quantifiers. Start with [Theorem 46.1](tex/family.tex) and the [last step of the degree-three argument](tex/ordered.tex).

At $I_{\mathrm{vg}}=4$ the general bound gives $I_0\le6$. A hypothetical upward jump has $I_0=5$ or $6$. The same theorem requires $e\le3$ and $I_0\le e(5-e)$, so $e$ must be two or three. For each possibility, test the constraints on the ruled target and on the gonality of the base curve. The existence of either jump remains undecided in the draft.

## Other starting points

| Problem | What to check first |
| --- | --- |
| Products of curves | Compare the primitive-pencil and genus hypotheses in [Section 3](tex/products.tex) with the independent moduli assumptions in [Section 5](tex/deform.tex). Separate bounds for $T$ from those for $U$. |
| Arbitrary smooth hypersurfaces | Follow the [ramification inequality](tex/plucker2.tex) and the [geometric cases](tex/linear2.tex). Keep the degree threshold distinct from the hypotheses of the [very general argument](tex/lines.tex). |
| Complete intersections | Compare the threshold $L=2$ in [Section 38](tex/ci.tex) with the [low-dimensional cases](tex/edgeci.tex) and the [borderline argument](tex/borderci.tex). Record all multidegrees and fourfold exceptions before extrapolating. |
| Higher-dimensional abelian varieties | Compare the lower bounds in [Section 19](tex/av.tex) with the [fourfold construction](tex/prym.tex). A proposed construction in a new dimension needs a dominance argument for the moduli map. |

## Independent review

The [early research log](archive/2026-12-23/progress.md) lists earlier checks and places where verification was pending. Useful reviews include the passage from the boundary of the [line incidence](tex/lines.tex) to the [marked-direction argument](tex/directions.tex), the relative Abel argument in [Section 21](tex/stablelow.tex), and the leading coefficients in the [ordered-triple argument](tex/ordered.tex). Record the exact claim you checked and the range in which it works. See [contribution instructions](CONTRIBUTING.md).
