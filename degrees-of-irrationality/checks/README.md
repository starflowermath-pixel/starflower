# Arithmetic of the hypersurface bounds

[One-page explanation](gonality.pdf) · [LaTeX](example/gonality.tex) · [Lean](example/Bounds.lean) · [Sage and SymPy](example/bounds.py)

The bounds in [BCFS, Theorem 1.1, equation (1.3)](https://arxiv.org/abs/1707.07252v2) involve two floors. For $F(m)=\lfloor(\sqrt{m}-1)/2\rfloor$, the width $F(16n+9)-F(16n+1)$ is zero or one. For $n\ge2$ it is one exactly at

$$
n=4t^2+3t\quad\text{or}\quad n=4t^2+5t+1,\qquad t\ge1 .
$$

[Bounds.lean](example/Bounds.lean) proves the floor translation, the width bound and the two exceptional families. The geometric input to [Section 24](../tex/lines.tex) and the [argument in Section 25](../tex/directions.tex) require separate verification.

## Run the checks

Run the following from `degrees-of-irrationality/`.

- **SageMath and SymPy.** Run `make sage`. The script checks the polynomial identities and compares the two descriptions in every dimension from 2 through 10,000. Expect 98 gaps, beginning with 7, 10, 22, 27, 45 and 52.
- **Lean.** With Lean installed through elan, run `cd checks`, then `lake exe cache get` and `lake build Bounds`. Once the dependencies are available, `make lean` from the project directory runs the same build. The [toolchain](lean-toolchain) selects Lean 4.19.0 and the [manifest](lake-manifest.json) pins mathlib and its dependencies. Initial setup needs network access and several GB of disk space.
- **LaTeX.** Run `make example` with BibTeX installed. The output goes to `build/gonality/gonality.pdf`.

The checks are optional for readers of the geometric manuscript.
