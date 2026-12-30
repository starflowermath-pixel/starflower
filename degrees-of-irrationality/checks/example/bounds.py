"""Independent, exact checks of the two floor expressions in BCFS (1.3)."""
from math import isqrt
from sympy import Symbol, expand
from sage.all import ZZ, PolynomialRing

# Independently derive the two polynomials from the residue classes of odd roots.
x = Symbol("t")
families = [expand(((8*x + r)**2 - 9) / 16) for r in (3, 5)]
assert families == [4*x**2 + 3*x, 4*x**2 + 5*x + 1]

R = PolynomialRing(ZZ, "t")
t = R.gen()
a, b = 4*t**2 + 3*t, 4*t**2 + 5*t + 1
assert 16*a + 9 == (8*t + 3)**2
assert 16*b + 9 == (8*t + 5)**2

def offset(m):
    j = (isqrt(m) - 1) // 2
    assert (2*j + 1)**2 <= m < (2*j + 3)**2
    return j

limit = 10_000
expected = {int(f(i)) for f in (a, b) for i in range(1, isqrt(limit) + 1)
            if f(i) <= limit}
observed = []
for n in range(2, limit + 1):
    width = offset(16*n + 9) - offset(16*n + 1)
    assert width in (0, 1)
    assert bool(width) == ZZ(16*n + 9).is_square()
    if width:
        observed.append(n)
assert observed == sorted(expected)
assert observed[:6] == [7, 10, 22, 27, 45, 52]
print(f"Dimensions 2 through {limit:,} checked. {len(observed)} gaps of width one.")
print("First six dimensions with a gap:", *observed[:6])
