# The original strict Pell mark signs through the full finite regime

The [proof](../../../../mathematics/fixed-map/pell_strict_boundary_signs.md)
uses the original opposite unit marks and unchanged strict mask at
tau=10^-80. The common Haar background cancels before the comparison.
The replay bounds the entire physical response, not only the derivative
at zero or a numerical surrogate.

From the repository root, actually ran:

~~~sh
python -O computations/verification/replay_pell_signed_boundary.py
python -O -m unittest discover -s computations/maintenance/tests -p test_strict_pell_boundary_signs.py
~~~

There are 22 exact rational sign enclosures at the previously omitted
odd indices 3 through 45, with ten negative and twelve positive.
The dimension-seven case uses time-specific unsimplified native
displacements and includes aliases. In particular at r=45 the final
scaled contrast exceeds 380 despite the first derivative contribution
being below 77; keeping the quadratic response is necessary.
Together with the independent earlier 30 same-mask positive results,
the literal finite coverage is all 52 odd indices 3 through 105.
No giant eigenvalue computation or fixed-parameter limit follows.

The pinned Lean 4.33.1 module PellBoundaryGauss checks the raw adjugate,
multiplier, exact small-fibre phase enumeration and finite congruences.
See lean.txt for the exact trusted scope. It does not formalize the
Gevrey quadrature, the physical matrix inequalities or the sign theorem.
