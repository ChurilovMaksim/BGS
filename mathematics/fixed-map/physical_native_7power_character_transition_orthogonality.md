# Exact arithmetic averaging of inter-character transition kernels

Working analytic result for the literal first kick A on the 7-power
tower, not a Floquet approximation or an estimate of the signed
chronological total. For N=7^n with n≥6, fix a source unit color C,
destination unit color D, a bare character index class j0 mod 49,
and a fixed offset s mod T=3N/7. In each of the two unit color
orbits choose the quadratic-trivial multiplicative extension of
the scaling character χ_j; this is possible since T is odd.
Let v_(j,C),v_(j+s,D) be the normalized unit-color character vectors.

Then the conditional mean of
`|<v_(j+s,D), A v_(j,C)>|²` over all j≡j0 mod49
splits **exactly without mixed orbit products**. For a primitive
Weyl orbit O with a representative split pair (a,b) and normalized
symbol coefficients d_(O,l) on its successive labels, its contribution is
`N/T² * |sum_l d_(O,l) e_T(-s l)|² * R_O(c0,d_s;C,D)`,
where `R_O` counts solutions x modulo 49 of
`b x(x+a) - d_s(x+a) - c0 a = 0`
with unit x∈D and x+a∈C according to reduction modulo 7.
Here c0 and d_s are the principal-unit logarithmic parameters of
χ_j0 and χ_s modulo 49. For the chosen forward orbit Ad_B^l and
χ_j(u)=e_T(j), the phase factor is e_T(-s l): B acts by
argument u^-1, with source eigenvalue e_T(-j) and target
e_T(-(j+s)). For an inverse orbit all exponents reverse.

For the two nonprimitive orbits coming from (0,±7), use a split
representative (7a0,7b0). The contribution is zero if 7∤d_s.
Otherwise it is
`7N/T² * |sum_l d_(O,l) e_T(-s l)|² * R'_O(c0,d_s/7;C,D)`,
where R' counts unit x mod49 in the fixed equal colors C=D for
`b0 x(x+7a0) - (d_s/7)(x+7a0) - c0 a0 = 0`.
If C and D differ, R'=0. Here d_s/7 mod 49 is defined via the
principal-unit value of χ_s modulo 343. No nonunit destination
vectors are included (if χ_(j+s) is primitive, no such vector
exists; otherwise those extra matrix elements are separate).

### Exact orthogonality proof

The matrix element of T(a,b) is 1/T times a unit-color sum
`sum_x e_N(b(x+a/2)) χ_j(q) χ_s(x)^(-1)`,
with q=(x+a)/x. The quotient q has fixed quadratic color C/D, so
in a product of two matrix elements the ratio q'/q lies in the
square-residue scaling group. Averaging over j≡j0 mod49 annihilates
all pairs unless `q'=q(1+epsilon r)`, epsilon=7^(n-2), r mod49:
this is exactly the subgroup of order 49 dual to the subgroup
of character differences 49Z/T. In this case χ_j(q/q') is
`e_49(-c0 r)` as epsilon² vanishes mod N.

For two primitive labels, x=a/(q-1), x'=a'/(q'-1), and q−1 is
unit. Expand one step in epsilon exactly. The additive phase
becomes
`e_N((ab-a'b')[(q-1)^(-1)+1/2])`
times a factor depending only on q mod49 and r. The χ_s phase
equals the fixed factor χ_s(a'/a) times a factor depending only
on q mod49 and r, by the same expansion. Both color conditions
depend only on q mod 7. Inside each q residue mod49, inversion
of q−1 bijects the residue onto a residue modulo 49, so the
remaining additive sum cancels unless 7^(n-2) divides ab-a'b'.
Here a b= minus the integer norm of the original label divided
by 2sqrt(2). For primitive labels those integer norms have spread
less than 343, and n≥6, so exact equality of norms is necessary.
With equal norm, the two x values in the same color imply a'/a
is in the square-residue subgroup. Then the labels lie in one
orbit, exactly as in the split classification. The Fourier
polynomial factor follows from exact B conjugation.

For a single primitive representative the eps expansion produces
`e_49(r [b x q/(q-1) -d_s q/(q-1)-c0])`.
Summing r gives 49 times the displayed stationarity indicator.
For each admissible x mod49 there are N/49 lifts, proving the
primitive coefficient N/T².

A product between primitive and nonprimitive labels cannot meet the
annihilator condition: q≡1 mod7 for nonprimitive labels and never
for primitive ones. For nonprimitive distinct orbit signs, the
two x values have ratio -1 mod7 when q'=q(1+epsilon r), hence
different colors and no mixed term. For one nonprimitive
representative solve q' as above for x' modulo N/7:
`x' = x[1-7^(n-3) r q x/a0] + (N/7) w`, w mod7, all mod N.
This expansion is exact for n≥6. The sum over w enforces 7|d_s
(the additive midpoint term has b divisible by 7 and does not
see w). When allowed, r contributes the factor
`e_49(r [b0 q x²/a0 -(d_s/7) q x/a0 - c0])`.
This implies the stated stationarity equation; the factors are
49 from r, 7 from w, and N/49 from lifting each solution.
The size restriction can likely be improved but is not used.

### What changes in the chronological target

For protected c0∈{25,32,39,46}, the entire unit contribution
is exactly zero whenever s≡0 mod49, by the same stationarity
exclusions as the exact averaged kernel; the two dominant labels
also vanish because d_s/7≡0 mod7. More generally the count
multipliers above are periodic in offset modulus 49 or 343.
This turns the unit-color **conditional mean** of the signed
second chronological cotangent term into finitely many residue
profiles coupled only to orbit Fourier polynomials. It does NOT
bound the actual term uniformly for individual characters, and
does not account for the transitions from units into nonunits or
higher chronological terms. These boundaries prevent promotion
to a fixed-coupling asymptotic.

## Exact finite-alphabet mean of the signed cotangent block

Let M=49 for primitive orbits and M=343 for the dominant orbits;
M divides T when n≥4. Set J=T/M and define, for 0≤r<M and any
integer ell,
`C_(T,M)(r,ell)=sum_(0<s<T, s=r mod M)
                       cot(pi s/T) e_T(-s ell)`.
Write ell=qJ+ell0 with 0≤ell0<J. For r nonzero put w=e_M(r).
Then
`C_(T,M)(r,ell) = -i J w^-q [2/(1-w) - 1_(ell0=0)]`.
For r=0 this is zero at ell0=0 and otherwise
`C_(T,M)(0,ell)=-i (J-2ell0)`.
To prove the first formula put gamma=e_T(s), observe
`(1+gamma)/(1-gamma)=i cot(pi s/T)`, use
`1/(1-gamma)=(sum_(0≤l<J) gamma^l)/(1-w)`, and sum the
J cyclic roots. In the r=0 case use the same summation of a
single first difference in ell, with the root at one omitted:
the zero-frequency coefficient cancels by oddness, the first
difference gives the jump, and subsequent differences are the
same constant 2i. This yields the stated sawtooth, independently
of convergence of any infinite signed series.

In each protected source class, s≡0 mod49 gives identically zero
counts for both types of orbit, so only r nonzero enter the residue
sums (in the M=343 case all multiples of 49 are omitted). Expand
each orbit polynomial squared in lags ell and sum over residues
using this formula. The conditional mean of the unit-to-unit
part of the chronological cotangent observable is therefore an
explicit finite sum of factors
`-i [v N/(T M)] d_l conjugate(d_l') R(r)
     w^(-floor((l-l')/J)) [2/(1-w)-1_(J|l-l')]`,
where v=1 or 7 and R is the respective finite count.
The ratio N/T is exactly 7/3. All coefficients and root orders
are fixed rationals or fixed roots. The lag enters only through
a quotient modulo M and one equality bit. With c0 and both
colors fixed, the resulting conditional mean is therefore
uniformly bounded and takes **only finitely many exact values**
through the whole tower. This remains true if one sums over
the two destination colors. It is an exact signed cancellation
in an averaged part of the second chronological correction,
not merely an upper bound on the unsigned sum (which would
have a logarithmic loss). It says nothing about cancellation in
the omitted nonunit destinations or the protected-block
fluctuations around that conditional mean.
