# Exact p-adic spectral law on the primitive unit-character part of the dominant turn average

Candidate, scoped to the first chronological turn average only.
This is not an eigenspectrum law for the full physical fixed-strength
operator. Let N=7^n, n>=3, h=n-1, T=3*7^h. For the physical Weyl
symbol keep only its two dominant periodic midpoint terms (0,±7),
with coefficients d=9/20 and its conjugate (the sine correction
has no seventh sine mode, checked exactly in the Fourier replay).
Let Q_dom be their Hermitian T-step bare orbit average. The
restriction to primitive scaling characters on the units has
dimension 36 N/49. After multiplying by sqrt(N), its normalized
spectral law on that restriction tends exactly to
(1/2)δ_0+(1/2)Arcsine([-A,A]), where A=2|d|7^(3/2)/3.
In fact the nonzero-cosine branch phases form exact rotated grids
of 7^floor(h/2) equally spaced points, with multiplicities. This
says nothing directly about the other unit/nonunit characters of
Q or the nonlinear chronological product.

Use the determinant-one split chart
(a,b) ↦ (a+sqrt(2)b, (sqrt(2)b-a)/(2sqrt(2))), with sqrt(2)=3 mod 7
Hensel-lifted to Z/N. This coordinate matrix factors as the lower shear of slope
-1/(2 sqrt(2)) times the upper shear of slope sqrt(2).
The lower shear of slope c is implemented exactly on T(a,b) by
conjugation with the chirp e_N(-c x²/2), which sends b to b+ca.
The upper shear is its Fourier conjugate. These identities
implement the split chart with no label-dependent phase in the
periodic midpoint convention. Then B acts,
up to scalar, by x-scaling with u=3+2sqrt(2) or its inverse;
its scaling subgroup H consists of units with square residue mod 7.
The two units orbits are the colors C of x mod 7, each of size T.
The label (0,7) is now (7 a,7 b), with a=sqrt(2), b=1/2 both units.
Its translation is a multiple of 7, so this Weyl operator preserves
each unit color subspace as well as the nonunit subspace.
The average commutes with scaling. Each character on a color
orbit has a one-dimensional eigenspace there, hence diagonalizes
this average. Choose one extending scaling character χ to all units
(the arbitrary extension has the same value on the ratio below).
Its matrix element for the positive signed label is
`M(χ,C)=1/T sum_(x∈C) e_N(7b(x+7a/2)) χ(1+7a/x)`.
This is the direct midpoint action on the vector T^-1/2 χ(x);
conjugate the character or flip the sign of c if using inverse
scaling. This does not change the distribution.

For primitive χ there is a unit c modulo 7^h with
`χ(1+7z)= e_(7^h)(c log(1+7z)/7)`.
This follows from the additive 7-adic logarithm isomorphism
between principal units modulo 7^n and 7Z/7^n. The three tame
characters on H have no effect on ratios in principal units.
Reduce the position sum by one base-7 digit to write it as
`7/T sum_(x mod 7^h, x∈C) e_(7^h)(f_c(x))`,
where `f_c(x)=b(x+7a/2)+c log(1+7a/x)/7`.
The reduced derivative is
`f'_c(x)=b-c a/[x(x+7a)]`, and the stationary congruence mod 7 is
x²=c a/b. Half of the primitive residue classes of c have no
solution, giving zero in each color. For the other half there
are exactly two roots and exactly one in each color, because
-1 is a nonsquare mod 7. Each is nondegenerate since
f''_c ≡ 2ca/x³ mod 7.

Here is the finite stationary phase argument. Write h=2l or 2l+1.
Sum first over x mod 7^ceil(h/2), then over its remaining lifts.
The latter sum is zero unless f'_c(x)=0 mod 7^l. Thus within one
color only the unique Hensel class x_* mod 7^l contributes.
For even h the sum is exactly 7^l times a unit phase. For odd h,
choose the Hensel lift with f'_c(x_*)=0 mod 7^h; the one remaining
digit gives the ordinary nondegenerate quadratic Gauss sum modulo
7 times 7^l and a unit phase, with modulus sqrt(7)7^l. In both
cases the absolute value of the unnormalized reduced sum is
7^(h/2), hence sqrt(N)|M(χ,C)|=7^(3/2)/3.
The elementary expansions are valid on unit residue classes:
derivatives of log(1+7a/x)/7 have integral Taylor coefficients
there, by the logarithm series with j-v_7(j)≥1 in every term.

For the phase equidistribution, vary c within a class modulo
7^ceil(h/2). The stationary class x_* mod 7^l is unchanged; only
terms in that class contribute for either c. Changing c by
7^ceil(h/2) z multiplies the full sum by
`e_(7^l)(z log(1+7a/x_*)/7)`, since the log divided by 7 is
constant modulo 7^l on the entire stationary class. Its residue
is a/x_*≠0, so varying z modulo 7^l rotates through all the roots
of unity exactly. Weyl unitarity identifies the negative label
matrix element with the complex conjugate. Accordingly the
dominant Hermitian eigenvalue is 2 Re(d M), and the root grids
give the asserted arcsine branch, with the remaining branch
identically zero. There are 3 choices of tame character times
6*7^(h-1) primitive c in each color, hence the stated dimension.

The kth moment of the limiting pure arcsine part is zero for odd k
and A^(2j) binom(2j,j)/4^j for k=2j. At finite n the same moment
values hold exactly for the phase-grid branches if k<7^floor(h/2)
(independent of the arbitrary rotation). This makes the arithmetic
control reproducible without oscillatory numerical approximation.
The full physical A is not replaced by this dominant average in
any BGS claim. The restoration of the chronological ordered
product at fixed physical τ is an open step.

## Exact reduction of the leftover dominant spectrum

On unit colors, nonprimitive c are all zero in the same stationary
test (f'_c ≡ b mod 7). On nonunits write x=7y with y modulo
M=N/7 and identify the original Weyl term exactly with the
midpoint label (a,7b) at modulus M. The scaling average is the
one over the reduced group at M, since the original period repeats
the reduced group uniformly. Each orbit term has unit shift
a_j=u^j a (or its inverse-convention counterpart) and modulation
coordinate divisible by 7. Therefore it commutes with the
top-digit translation Z: y↦y+M/7. The orbit average also commutes
with scaling by λ=1+M/7, an element of the reduced subgroup.
On the Z-eigenspace with eigenvalue e_7(η), this scaling acts
as multiplication by e_7(η y), since λ y=y+(M/7)y.
If η≠0, commuting with that multiplication forces residue
preservation mod 7; but no shifted Weyl term preserves a residue.
Thus the entire averaged operator vanishes on all η≠0
eigenspaces. On η=0, quotient by the top-digit translation
identifies the midpoint operator with (a,b) at modulus M/7;
the scaling average reduces to that modulus as well.

Hence the dominant twirl has an exact decomposition at every n>=3:
18/49 of its space is the finite rotated-cosine grids converging to
the arcsine law above, 30/49 is exactly zero, and only 1/49 is an
explicit leftover twirl of the primitive label (a,b) at modulus
7^(n-2). The classification of that last block, and the inclusion
of all other literal kick labels in the full turn average, are
separate. In particular known normalized second moment of Q_dom
is consistent: the arcsine block contributes 567/100 to
N tr_N(Q_dom²), leaving 189/200 in the 1/49 block. These proportions
concern the first chronological turn operator, not the physical
Floquet eigenangles at fixed coupling.

## A robust, explicit linearized dephasing bound for the full symbol

The full twirl Q satisfies exactly
`N tr_N (Q-Q_dom)^2=216181/12000000`, by the complete variance
calculation and orthogonality of the different orbit classes. Let
A²=3087/100 denote the squared amplitude above, and ξ=2/A.
A Duhamel comparison for the two Hermitian averaged generators,
followed by normalized trace Cauchy-Schwarz, then shows
`|tr_N e^(i ξ sqrt(N) Q) - tr_N e^(i ξ sqrt(N) Q_dom)|
 <= ξ sqrt(216181/12000000)<51/1000`.
On the arcsine-grid block exactly, the angle in the cosine is
2 cos(θ). The real inequality
`cos y <= 1-y²/2+y^4/24` and the exact grid moments
of degrees two and four show branch mean at most 1/4. The other
blocks contribute at most one to the real part. Therefore
`Re tr_N exp(i ξ sqrt(N) Q) <= 1-27/98+51/1000 < 39/50`
for every n>=3. This is a uniform spectral dephasing estimate for
the *full linearized twirl*, not a claim for the chronological
product. At ξ of order one the earlier trace-norm chronological
error bound need not be small in growing dimension; a sharper
signed comparison would be required to conclude from this.
