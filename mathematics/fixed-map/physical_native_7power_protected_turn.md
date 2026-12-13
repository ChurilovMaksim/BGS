# A positive-rank exact kernel of the entire literal turn average

**BGS-TRACE-674 (scoped averaged model and finite chronological block).**

For N=7^n, n>=4, let Q=T^-1 sum_(j<T) B^j A B^-j, T=3N/7,
with every one of the 32 literal Weyl coefficients retained.
Then dim ker Q >= 24N/343. This proves an exact atom at phase one
of weight at least 24/343 for exp(i tau N T Q) at any real coupling,
including physical fixed tau=10^-80. It still concerns the linearized
return, not U_N^T. No tunneling or higher chronological commutator
estimate is presumed.

Use the determinant-one split chart
(a_orig,b_orig)↦(a_orig+d b_orig, (d b_orig-a_orig)/(2d)),
where d²=2, d≡3 mod 7. Bare scaling is by u=3+2d. On the two
unit color orbits, each character χ on the group <u> of order
3*7^(n-1) has one vector per color, and a primitive character cannot
occur on the nonunit sector (there scaling factors through mod
7^(n-1), so its restriction to the top order-seven subgroup is
trivial). On principal units let
χ(y)=e_N(c log y) for a unit c modulo 7^(n-1).
Here and below ordinary unit arguments use the Teichmuller/tame
part independently of the principal logarithm. All three tame
choices on H are allowed.

For a split midpoint label (a,b) with both coordinates unit,
a matrix element between unit-color χ vectors is a normalized
sum over x satisfying the two prescribed colors for x and x+a.
Its summand is
`e_N(b(x+a/2)) χ((x+a)/x)`.
The tame phase is constant on each input residue x mod 7.
On each such residue the exponent has derivative
`b - c a/(x(x+a))`.
This identity holds for the principal logarithm also on a unit
ratio not congruent to one: use log(y)=log(y^6)/6 on units;
differentiation gives dy/y. The local Taylor coefficients are
integral for expansions in 7X, which is enough here. If no
derivative zero modulo 49 is present, the sum is zero for n>=4:
split each admissible x into x0 plus a multiple of
7^ceil(n/2). Quadratic terms vanish modulo N and the finite
sum over the remaining digits forces the derivative to be zero
mod 7^floor(n/2), which implies the necessary mod 49 condition.
After the split chart, all non-dominant Weyl support labels have
both coordinates units; this is checked over the exact source
support, not a generic condition.

Now restrict to primitive c ≡4 mod 7. Direct examination of the
32 literal support terms gives only six non-dominant original
labels admitting the stationary equation
`b x(x+a)=c a mod 7` with both x and x+a units. They are
(0,q) with q in {1,8,-6,-1,-8,6}. For q≡1 (1,8,-6) the
stationary residue has x=2, x+a=5; the negatives have x=5,
x+a=2. For all six, split coordinates are a=d q, b=q/2,
and the exact discriminant of the stationarity quadratic is
`Δ=2 q²+8cd`. At these c, Δ is zero modulo 7. A solution
modulo 49 therefore requires Δ=0 mod 49, since a square divisible
by 7 modulo 49 must be zero. With d=10 mod 49, the only bad c
lifts modulo 49 are 11 for |q|=1, 18 for |q|=8, and 4 for
|q|=6. Thus for `c mod 49 ∈ {25,32,39,46}` all these terms
are exactly zero, as are all other non-dominant terms. In the
two dominant terms (0,±7), reduce the phase by one base-7 digit;
the resulting condition is x²=c a0/b0 mod 7 with
a0/b0=2d=6 mod 7. Since c=4, this is x²=3 mod 7, with no
solution, in both colors. These two terms also vanish.
Therefore Q vanishes on the whole primitive character block
for every one of the four c lifts. The number of classes c
modulo 7^(n-1) in those four lifts is 4*7^(n-3). Multiplying
by three tame characters and two colors gives the dimension
24*7^(n-3)=24N/343.

Consequences for the full linearized return:
- For every N>=7^4 and every tau, write W=exp(i tau N T Q).
  The empirical eigenphase probability of W has the stated atom, so
  cannot converge weakly to uniform along the 7-power tower.
- Quantitatively, the constant term of the nonnegative order-28
  Fejér kernel is 1, and its maximum at zero is 29. Applying it
  to the eigenphase probability gives at least 29*(24/343).
  Hence max_(1<=k<=28) |tr_N W^k| >= 353/9604 >1/28.
  The frequencies k and the mass bound are independent of n.
- Any proof that tr_N U_N^(kT) after bare scalar removal equals
  tr_N W^k+o(1) jointly for this finite range of k would refute
  weak Sine₂ along the original physical 7-tower. This comparison
  is not established; neither small-τ Taylor nor norm bounds of
  Q alone justify it at fixed tau. The exact kernel identifies
  a precise spectral sector for testing the higher chronological
  terms rather than only tracking the broadening of the largest
  bare peaks.

Convention note: starting with the inverse split scaling or the
conjugate character changes c to -c and relabels the four classes;
the rank and all conclusions are unchanged.

## The chronological obstruction and supporting calculations

The [literal second-order calculation](physical_native_7power_protected_second_order.md)
shows that the protected primitive character block at N=2401 is lifted at
second order. Indeed every unit vector in that bare block has a strictly
negative imaginary diagonal for the actual phased return at
tau=10^-80. The role of the ordered commutator is exact, not an
extrapolation from an averaged kick.

The [turn curvature](physical_native_7power_twirl_curvature.md) gives
an arithmetic normalization check and a shrinking-coupling expansion;
the [split-torus dominant spectrum](physical_native_7power_primitive_twirl.md)
and [fixed-strength linearized phase estimate](physical_native_7power_fixed_tau_linearized_haar.md)
describe the dominant averaged component, not the physical Floquet law.
