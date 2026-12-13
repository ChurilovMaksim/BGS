# Exact arithmetic curvature of the physical 7-power Floquet trace

Let N=7^n, n>=3, T=3N/7 and k be any positive integer.
Use the literal source symbol and normalized trace tr_N. Let B=M_N, so
B^T=ζI (a unit complex scalar), and set
F_(N,k)(tau)=ζ^(-k) tr_N[(exp(i tau N A_N)B)^(kT)].
Then F(0)=1, F'(0)=0, and exactly
`F''(0) = -(238788543/196000000) k² N³`.
Consequently the second derivative of |F|² at zero equals twice this
real number. This is the exact Taylor curvature in real coupling,
not a bound on the remainder at tau=10^-80 as N→infinity.

Proof. Exact Egorov acts on periodic midpoint Weyl labels by
S=[[3,4],[2,3]] (or its inverse for inverse conjugation). Put
A_j=B^j A B^-j and Q=T^-1 sum_(j<T) A_j.
Writing the Floquet power at every kT as an ordered product of
exponentials in A_j, its trace derivative at zero is i N tr_N(k T Q).
It vanishes because the literal ordinary symbol is centered.
For the second derivative, the ordered cross terms have trace
invariant under reversal of the two factors, by cyclicity. Therefore
F''(0)=-N²(kT)² tr_N Q² exactly. It remains to evaluate N tr_N Q².

Write A=sum d_(a,b) T_(a,b), where d_(a,b)=(-1)^(ab)c_(b,a),
and c are the Fourier coefficients of the specified ordinary
symbol. All coefficients are Gaussian rationals as
cos(alpha)=-3/5 and sin(alpha)=4/5. Their 7-content v is one or seven;
only (0,±7) have v=7. For each label divide by v and form
q=a²-2b², x=a+sqrt(2)b, y=a-sqrt(2)b in Z/7^(n-ord_7 v).
The root sqrt(2)=3 mod 7 lifts uniquely. Under S, x is multiplied
by u=3+2sqrt(2) and y by u^-1. The orbit length for primitive
(a,b) is 3*7^(n-ord_7 v-1)=T/v, since one of x,y is a unit.
The full order follows either by binomial lifting in the torus or
from the exact order-three seed: S^3=[[99,140],[70,99]],
which has 7-valuation exactly one at S³-I with invertible quotient.
The powers of u are therefore exactly the unit subgroup of square
residues modulo 7 (the sizes agree). Two labels within the same
content are in the same orbit iff:
- their integer q agree (the actual reduced modulus >=49 when
  v=7, but both then have q=-2; when v=1 at N>=343 the range of
  primitive norms has length <343);
- the choice x if a unit, y otherwise, agrees, and its quadratic
  color mod 7 agrees. For a common x unit, choose the multiplier
  x'/x in the subgroup, then y matches by xy=q. For y unit use
  the inverse ratio. The different content classes cannot mix.

By Weyl orthonormality the contribution of an orbit to tr_N Q²
is its length times the squared modulus of its constant Weyl
coefficient, hence the squared modulus of its total d-coefficient
mass divided by its length. Thus
`N tr_N Q² = (7/3) sum_orbits v |sum_{label in orbit} d_label|²`.
The supplied Gaussian-rational replay evaluates the 32 nonzero
coefficients grouped in 24 classes; the value is 79596181/12000000.
Multiplying by T²N and simplifying gives the displayed F''.
The dominant ±7 orbits alone contribute 2*(7/3)*7*(9/20)²
=1323/200, while the other orbit classes contribute
216181/12000000. Equality of orbit class and literal Weyl support,
weights and variance is also checked directly at N=343,2401,16807.

Implication for the asymptotic attack: the linear (T)-return
twirl is concentrated in exact split-torus orbits with initial
dimensionless curvature governed by `tau N^(3/2)`, not by
the full-band perturbation norm `tau N²`. It isolates the
dominant arithmetic contribution at the precise two clocks
k=3 and 4 used in the disjoint-plateau comparisons. It does not
prove persistence or decay at fixed nonzero tau, where this Taylor
variable eventually diverges. A separate nonperturbative estimate
of the signed return phase is necessary.

## Uniform leading drop in a shrinking-coupling subregime

This paragraph concerns real `tau_N` allowed to shrink with N;
it does not change the fixed-τ conclusion. Put
`kappa=tau_N N^(3/2)` and `d=n+1`. For fixed integer k,
the exact curvature is also the leading uniform expansion
`F_(N,k)=1-(238788543/392000000) k² kappa²
             + O_k(|kappa|³ sqrt(d)+kappa⁴ d)`.
In particular the remainder is o(kappa²) if
`|kappa|sqrt(n+1)→0`. The bound does not determine the Floquet
law at kappa of order one or diverging.

Use the maintained [log-free chronological comparison](log_free_chronological_return_20261130.md) for one full order
T. In its notation X=i tau_N N T Q and Y is the chronological
commutator, both anti-Hermitian. The cited p=7 row (with r/N=3/7
and divisor count d=n+1) gives a=O(|kappa|), z=O(kappa² sqrt(d))
uniformly across all subblocks, ||X||₂≤a, ||X²||₂,||Y||₂≤z.
Its binary-tree telescope, or that bound followed by its one-block
Taylor estimate, gives normalized trace-norm
`||P-exp X exp Y||_1=O(az+z²)` for the one-period chronological
product P. Since A_(j+T)=A_j, the k-return equals P^k after
removing the bare scalar. Telescoping costs at most k times the
comparison error. Reordering the k factors to e^(kX)e^(kY)
costs at most k(k-1)/2 copies of
`||[e^X,e^Y]||_1≤||[X,Y]||_1≤2az`, by the two integrated
commutator formula and Schatten Hölder (all exponentials here
are unitary). Apply the same one-block Taylor estimate to kX,kY;
the trace of X and Y vanishes, and
`tr_N X² = -(238788543/196000000) kappa²` by the exact variance.
The real and imaginary parts are both controlled by the absolute
trace-norm error, yielding the asserted expansion.
