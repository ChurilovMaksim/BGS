# The full conditional signed second-turn coefficient, including nonunit channels

**BGS-TRACE-675 (conditional character means of the chronological coefficient).**

This is an asymptotic calculation of the **second derivative
coefficient** on protected character classes; it is not an
asymptotic for the actual chronological product at fixed tau.

Keep the notation of the exact inter-character transition proof,
including T=3N/7 and the midpoint split chart. Let k be a protected
principal parameter class c0 in {25,32,39,46} mod49, and let j0
be its scaling character index mod49 (j0=2c0 mod49).
For a fixed source unit color C let bar K_(n,c0,C) be the conditional
mean, over all source j≡j0 mod49, of the second-order diagonal
cotangent form
`sum_(s≠0 mod T) cot(pi s/T)
         sum_(vectors of bare index j+s) |<v,A v_(j,C)>|²`.
The unit part from the [exact orthogonality identity](physical_native_7power_character_transition_orthogonality.md)
has signs certified for all n≥6. We compute the additional
nonunit part, including all p-adic depths, up to an error
O(n 7^(-n/2)) as n→∞, with constants uniform over these four
classes and both colors. This makes the **full conditional mean**
a member of an explicit finite alphabet up to a decaying error,
not just a bound for the unit part.

## Decompose target nonunits by valuation t

Write x=7^t y for target coordinates of valuation t≥1, y units
mod N_t=7^(n-t), in either target color D. That color orbit has
T_t=T/7^t positions. Its bare character with global index j+s
is available precisely if 7^t divides j+s. The origin coefficient
is treated as depth infinity. A support label with 7-divisible
coordinate shift cannot contribute to this target from a unit.
For each remaining split representative (a,b), both coordinates
are units and the source color must equal the color of a.

Fix s. Put B=max(2,t). The admissible j classes, if nonempty, are
exactly one class modulo 7^B; the fraction within the original
class modulo 49 is 7^(2-B). For now take depths t satisfying
n≥2B and n-B-t≥3 (all t≤floor((n-3)/2) once n≥7).
A representative Weyl matrix element is
`(T T_t)^(-1/2) sum_(y∈D mod N_t)
 e_N(b(7^t y+a/2)) χ_j(q) χ_s(y)^(-1)`,
where `q=(7^t y+a)/y`. This is independent of the chosen unit
lift y modulo N because χ_(j+s) descends to N_t. Extend the sum
to y modulo N and divide by 7^t. Its prefactor becomes
`1/(sqrt(7^t) T)`.

When averaging the squared term over the one class of j mod 7^B,
the surviving pairs satisfy `q'=q(1+7^(n-B) r)`, r mod 7^B.
This uses the fixed ratio color C/D to remove the sign ambiguity
from the quadratic-trivial character extension. Solve
`y=a/(q-7^t), y'=a'/(q'-7^t)` and expand once in 7^(n-B).
The same additive cancellation as for unit targets now forces
`7^(n-B-t) | (ab-a'b')`: the long phase is
`e_N((ab-a'b')[7^t/(q-7^t)+1/2])`,
other factors depend on q mod 7^B and the fixed r.
The norm spread forces genuine integer norm equality, and
the input/destination colors enforce a'/a in the bare scaling
subgroup. Thus products across distinct Weyl orbits vanish.
Within each surviving orbit O, the polynomial factor is
`D_O(s)=sum_l d_(O,l) e_T(-s l)`, since its primitive period
is T. For a single representative the short r sum enforces
`b 7^t y(7^t y+a) - d_s(7^t y+a) - c_* a = 0 mod 7^B`,
where c_* is the logarithmic parameter of the admissible j
subclass. With R the number of solutions y mod 7^B in color D,
the conditional mean within the original j class is exactly
`7^(2-B) * N/(7^t T²) * R * |D_O(s)|²`.
As before, c parameters are additive and d_s is the logarithmic
parameter of χ_s.

For t=1, B=2 and c_*=c0 mod49; eligibility is
s≡−j0 mod7. The coefficient uses R mod49. At these residues a
target of deeper character conductor can be included harmlessly:
the stationarity count below is zero if its relative parameter
is imprimitive. Taking the two colors gives the complete depth-one
factor. Use the closed 49-residue cotangent identity in the companion
proof to sum exactly. No new dimension-dependent root order appears.

For t>=2 with B=t, eligibility reduces to `s≡−j0 mod49` for
a nonempty subclass and c_*≡−d_s mod 7^t. The congruence is then
automatic, giving `R=3*7^(t-1)` for each target color. Hence the
mean contribution at every such s (s=0 never eligible) is exactly
`(7^(2-t)/T) |D_O(s)|²` per target color when C is the color
of the split shift a. This equality is a mean over all j,
including destinations that are identically killed by a deeper
character; it does not assert that every allowed transition
has that size. The signed depth-t cotangent means are exactly
geometrically proportional, with geometric sum
`sum_(t>=2) 7^(2-t)=7/6`; the two destination colors give 7/3.
Thus all these depths can be summed against a single closed
49-residue expression using the same orbit phase lags D_O(s).

## Uniform bound for the last depths

For the omitted large depths, we use only a one-saddle
matrix-element bound. On the y circle of modulus N_t=7^(n-t),
the phase for a primitive unit source χ_j and an available
target character is, on a fixed unit residue, the analytic
function
`b y + c_j log(1+7^t y/a)/7^t - c_rel log y`,
up to a fixed tame factor and scalar. It has derivative
mod 7 equal to `b+c_j/a-c_rel/y`.
For every supported primitive label, (ab+c_j) is a unit for
protected c_j≡4 (finite support check, independently replayed).
Thus if relative c_rel is divisible by 7, there is no stationary
point; otherwise there is exactly one modulo 7, simple from its
nonzero second derivative. For n−t≥2 the same even/odd finite
stationary phase argument gives modulus at most sqrt(N_t) for
the unnormalized sum on a target color. If n−t=1 the trivial
bound 3 is at most 2 sqrt(N_t). Consequently normalized
matrix elements for each label are O(N^-1/2), uniformly in j,
t and the target. For the origin the explicit source-state
amplitude at the translated position is at most T^-1/2.
A finite sum over literal labels retains O(N^-1/2).

For any fixed target index μ, as j ranges in the protected
class, s=μ−j is uniform on one progression mod49. Its average
absolute cotangent is O(log N) (from the reciprocal distance
sum and omission of coincident s=0). There are at most
2T/7^t target vectors at depth t, and one at origin. Multiplying
these counts by the O(N^-1) squared transition cap bounds the
depth-t absolute conditional contribution by O(7^-t log N).
The total of omitted depths is O(n 7^(-n/2)). The geometric
tail introduced by extending the explicitly summed depths
to infinity is smaller, O(7^(-n/2)), by the bounded residue
cotangent transform proved in the companion note.

## Certified eventual signs, and limited physical meaning

Evaluate the finite-alphabet expression by the closed cotangent
transform per orbit and residue. For depth one use s≡−j0 mod7
and its R count, with both destination colors summed. For depths
t≥2 use just residue s=−j0 mod49 and multiplier 7/3 as above.
The diagonal terms of each orbit polynomial have ell=0. The
absolute sum of the off-diagonal terms is bounded by the exact
Gaussian-rational coefficient norms times
(J (1/|\sin(\pi r/M)|+1)), from the closed formula. This
bound avoids assuming limiting existence of the normalized 7-adic
orbit-lag digits. The outward interval replay certifies the
finite-alphabet expression in these intervals, for either source
color:
- c0=25: (-0.035,-0.034);
- c0=32: (0.604,0.605);
- c0=39: (-0.039,-0.037);
- c0=46: (-0.181,-0.178).
The exponentially small omitted depth tail tends to zero, so
the conditional mean has the stated sign for all sufficiently
large n, not just for sampled sizes. Each comparison is about
the bare-phase-normalized second Taylor coefficient at tau=0:
multiplying the corresponding K block by N²T gives the second
coefficient of the analytic phase generator. In particular
there is genuine order-two splitting on parts of the protected
sector at arbitrarily large dimension, not just the previously
certified example at N=2401. The conclusion is about conditional
means, not all individual blocks, and still gives no control
of higher orders at literal fixed tau. The phase question in the unchanged ordered operator remains open.

Across the four protected c residues equally weighted, the explicit
alphabet part of the mean belongs to (0.08725,0.089). Hence the
normalized trace of the compressed second-order coefficient,
averaged over the entire identified protected sector, is positive
for all sufficiently large n, despite three of the four conditional
means being negative. This is a signed trace statement about the
chronological Taylor block. It is not a dimension-uniform Taylor
remainder or an asymptotic for exp(i tau N T Q) versus U_N^T.

## A uniform quartic dephasing coefficient for the actual protected Floquet multiplet

This is an exact Taylor statement for the physical ordered product,
not a dimension-uniform remainder at fixed nonzero coupling. It
strengthens the conditional mean sign result by obtaining a
phase-rotation-invariant nonzero coefficient at each sufficiently
large dimension of the 7-power tower.

Let P_N(tau) be the actual Floquet return after removing the scalar
bare phase, T=3N/7. For tau near zero in each fixed N, use the
principal self-adjoint phase generator H_N(tau)=-i log(P_N(tau)).
Let E be the sum of all the protected primitive bare blocks found
by the four residue classes, dim E=24N/343. They are subspaces of
ker S, S=sum_(l<T) A_l. The compression of the second derivative of
H_N to ker S commutes with the bare operator by the exact commutator
identity from TRACE-674. On E it equals N²T times the Hermitian
signed cotangent blocks. The corresponding multiset of eigenvalues
of K_E is denoted by k_j; let d_E be its cardinality. Both colors
belong to each class, and all four classes have equal dimension.

Let m_c be the mean of k_j in the class c. The analytic tail and
outward interval comparisons for the full, units plus nonunits,
second coefficient give, for all sufficiently large n,
`m_32 > .60,; m_25 < -.03,; m_39 < -.03,; m_46 < -.17`.
No pointwise signs in any class are assumed. By the conditional
variance decomposition,
`Var_E(k) >= Var_uniform{m_25,m_32,m_39,m_46}`.
The latter is 1/16 times the sum over unordered pairs of their
squared differences. Keeping just the three pairs containing 32
gives
`Var_E(k) > (2*(.63)^2+(.77)^2)/16 > .085`.

For each fixed N, a multiset of d_E genuine eigenphases of P_N
can be selected near tau=0 with
`theta_j(tau)=(N²T/2) k_j tau²+O_N(|tau|³)`, counted with
multiplicity. To see this without any eigenvector-label assertion,
set D_N(tau)=H_N(tau)/tau (smoothly extended at zero).
Its constant matrix is N S. In the block decomposition between
ker S and the complement there is a strictly positive finite-N
spectral gap away from zero on the complement, unless the
complement is empty (then no separation is needed). An
infinitesimal unitary conjugation eliminates the off-diagonal
first derivative: solve componentwise the commutator with
N S using the inverse of its complement block. Within ker S
the first derivative is one half of the compressed H_N''; the
resulting error in operator norm after this conjugation is
O_N(tau²). Weyl's eigenvalue norm bound gives the corresponding
second-order eigenvalues of H_N within O_N(|tau|³).
The compressed block restricts exactly to E, so select its
multiset of coefficients, consistently when equal coefficients
occur; no claim that E stays invariant at nonzero tau.

Define the protected-multiplet coherence
`F_N(tau)=| d_E^(-1) sum_(j∈E) exp(i theta_j(tau)) |²`.
Using the exact identity as the mean of
cos(theta_j-theta_l) gives
`F_N(tau)=1 -(N^4 T²/4) Var_E(k) tau^4 + O_N(|tau|^5)`.
Consequently the coefficient of `tau^4 N^6` in the drop from one
is strictly larger than 1/260 at every sufficiently large tower
dimension, since T/N=3/7 and (.085)(9/49)/4>1/260.
The absolute-square comparison removes any nuisance common
phase. The order of quantifiers is crucial: finite-N Taylor
expansion followed by a uniform bound on its coefficient.
Neither the finite-N gap used to select the eigenphase multiset
nor the O_N remainder is asserted uniform; this is not a
claim that the drop persists at literal fixed tau as n grows.

## A uniform chronological dephasing inequality without a spectral-gap assumption

This is a shrinking-coupling result for a projected trace of the
**actual ordered return**. Write N=7^n, T=3N/7 and
κ_N=τ_N N^(3/2), with real τ_N and `|κ_N|sqrt(n+1)→0`.
Let P_N(τ_N)=ζ^-1 U_N(τ_N)^T be the literal bare-phase-normalized
ordered product. Write E_c for the four protected phase-class
projections and E=sum E_c. These are fixed bare projections; the
full ordered operator need not leave them invariant. Define
`z_c=tr(E_c P_N)/rank E_c`.
Then along this regime, for all sufficiently large n with κ_N≠0,
`1 - |tr(E P_N)/rank E|² ≥ κ_N^4/300`.
There is no uniform fixed nonzero τ implication, and the trace
here is the projected trace, not the full return or a Heisenberg
form factor. The coefficient uses all chronological second-order
contributions including nonunit channels.

Use the maintained [log-free chronological trace-norm telescope](log_free_chronological_return_20261130.md)
for one full bare order with normalized Schatten norms. Its
polynomial is (1+X+X²/2+Y), with (X=i τ_N N S) and
(Y=-τ_N²N² C/2), where S=sum A_l and C=sum ordered commutators.
The estimates a=O(|κ_N|) and z=O(κ_N² sqrt(n+1)) from the
seven-power row give absolute trace-norm error
`O(|κ_N|³ sqrt(n+1)+κ_N⁴ (n+1))=o(κ_N²)`.
This is **trace norm of the matrix error**, not merely control of
the unprojected trace (the telescope's derivation is in trace norm).
Hence the same error bound holds for every `z_c` up to the fixed
factor N/rank E_c=343/6. Both X and X² vanish on E_c exactly.
The projected chronological (Y) has normalized trace
(i τ_N² N² T m_c/2 = i(3/14)κ_N² m_c),
where (m_c) is the fully computed conditional signed K mean.
Thus, uniformly over the four classes,
`z_c=1+i(3/14) κ_N² m_c+o(κ_N²)`.
This conclusion requires no separation of nearby eigenvalues
in the kernel.

Each `|z_c|≤1` by unitarity, and the four projection ranks are
equal. For `zbar=(sum_c z_c)/4`, the identity
`1-|zbar|² = (sum_c (1-|z_c|²))/4 +
                   (sum_(c<d)|z_c-z_d|²)/16`
therefore gives a positive lower bound by the between-class
variance. The interval signs in TRACE-675 give for large n the
three gaps involving class 32 at least .63,.63,.77.
The resulting liminf of the normalized drop divided by κ_N⁴
is at least `(3/14)² (2*.63²+.77²)/16>1/260`.
Taking 1/300 yields the stated inequality with uniform slack.
By contrast, the first-order averaged exponential is identically
one on E, at *every* τ, so its projected trace coherence is one.
This gives a quantitative difference in a regime where
`τ_N N²` may itself diverge (e.g. κ_N=1/(n+1)).
The gap to fixed strength is the absence of an adequate trace-norm
or signed projected estimate once κ_N√(n+1) grows.

## Exact ordered-return distinctions at the literal algebraic strength

This is a qualitative statement at the specified fixed nonzero
coupling, on every sufficiently large tower dimension. It does
not supply a lower bound uniform in N or a Sine₂ comparison.

Let z_c(tau) be the actual normalized projected return trace on
each complete protected bare-character class, and z_E their
mean; use P_N(tau)=ζ^-1 U_N(tau)^T, with T=3N/7 and the algebraic
bare scalar ζ. At every sufficiently large N=7^n:
- For every nonzero real algebraic tau, the four complex z_c(tau)
  are pairwise distinct; indeed each difference is transcendental.
- At every such tau, including literal 10^-80, the exact quantity
  |z_E(tau)|² is transcendental and hence strictly between 0 and 1.
  The actual ordered return cannot have the same normalized
  projected coherence as the perfectly protected linearized
  exponential, whose projected trace equals one exactly.

Proof. Each protected projection is a sum of the bare Hecke
character projectors in a full residue class (or of explicit
unit-color orthonormal rank-one projectors); its entries are
algebraic, using roots of unity and the exact algebraic
split chirp realization. The fixed A and B have algebraic
entries, and the spectral projectors of A are algebraic by
polynomial interpolation at its distinct eigenvalues, without
assuming A simple. Each z_c(tau) is therefore a finite
exponential polynomial in i tau with real algebraic frequencies
and algebraic coefficients. The same holds for any difference
and for |z_E(tau)|² on real tau, since conjugation preserves the
coefficient field and negates the frequencies.

The four full conditional chronological signs give four disjoint
real intervals for the means m_c at large N (enlarge the certified
finite-alphabet intervals by a sufficiently small o(1) bound).
Thus z_c''(0)=i N² T m_c are pairwise distinct. Each difference
is a nonconstant exponential polynomial. To see the same for
the squared projected trace, note that the four z_c are in the
unit disk for all real tau and agree at zero. For small nonzero
real tau at fixed N, any two are unequal due to their curvature,
so their mean has strict modulus below one by the strictly
convex unit disk or
`1-|z_E|² ≥ (1/16) sum_(c<d)|z_c-z_d|²`.
Consequently |z_E|², equal to one at zero, is also nonconstant.
Group each polynomial's equal frequencies. At any nonzero
algebraic real tau, the distinct exponents i tau times these
frequencies are distinct algebraic numbers. The
[Lindemann–Weierstrass theorem (Popescu, Theorem 3.2)](https://arxiv.org/abs/2306.14352) implies that a nonconstant such
exponential polynomial with algebraic coefficients cannot take
an algebraic value: subtracting that value changes only the
coefficient at frequency zero. This proves both conclusions.
The strict loss can nevertheless approach zero as n increases;
the theorem is qualitative and makes no smallness or continuity
assumption at the fixed pin.

A related finite consequence at N=2401 is that the full
two-dimensional protected block of the actual return cannot
act as identity on any nonzero vector in that bare block at
**any** nonzero algebraic real tau: its 2-by-2 compression of
P_N(tau)-I has determinant an exponential polynomial whose
leading Taylor term is nonzero (the determinant of its certified
negative definite second-order block times the nonzero factors).
The same transcendence transfer rules out a zero determinant.
This is a statement about one bare block only, not about all
eigenvalues of the actual return.

## A fixed-strength multiplicity release of order N/log N

This strengthens the earlier near-critical pointwise-moment rank
count by using the already established global trace-norm chronology
inputs. For all sufficiently large n, N=7^n, and every nonzero
real algebraic tau, the phase-one multiplicity of the bare-normalized
ordered return P_N(tau) is at least c N/(n+1) smaller than that of
the full averaged return W_N(tau)=exp(i tau N T Q).
It includes the original fixed tau=10^-80. This is an exact
spectral mismatch at the specified phase, not a phase-gap
bound, a nonzero limiting fraction, or a Sine₂ obstruction.

Let S=sum_(j<T) A_j, C=sum_(i<j<T)[A_i,A_j] and E be the
rank-24N/343 protected projection contained in ker S.
In the notation of the maintained [log-free chronological
estimate](log_free_chronological_return_20261130.md),
Y=-(tau N)^2 C/2 and the full-block estimate at N=7^n is
`||Y||_(2,tr) ≤ C0 tau² N³ sqrt(n+1)`, since d(N)=n+1
and the other local prime-power constants are fixed. The
inequality is for the polynomial commutator itself with no
smallness condition. Divide out the scalar to get
`||C||_(2,tr) ≤ C1 N sqrt(n+1)`.
Compressing on both sides to E is contractive in the
normalized Hilbert-Schmidt norm. On E, i E C E = T K_E
for the Hermitian cotangent block collection (all primitive
bare phase blocks used here are entire E blocks).
Thus `tr_N K_E² ≤ C2 (n+1)` since T=3N/7.
There is no need to estimate each close bare denominator
in K individually; its signed origin in the full
chronological commutator already supplies the square budget.

On the protected class c0=32, the conditional signed
K mean is eventually >.60. Its dimension is 6N/343.
Therefore the sum of its positive K eigenvalues is ≥c3 N
whereas the sum of their squares is ≤ C2 N(n+1).
Cauchy–Schwarz bounds the count of positive eigenvalues below
by c4 N/(n+1). The same argument gives at least that order
of negative eigenvalues on any bounded-away-from-zero negative
protected class, though only one class is needed for the rank.
This bypasses the weaker near-critical moment result.

Each fixed-N analytic logarithm of P_N near zero has first
derivative N S and its compressed second derivative i C N².
Finite-dimensional splitting first by ker S and then by
its compressed second derivative shows that at every
sufficiently small nonzero tau (the neighbourhood can depend
on N), rank(P_N-I) is at least rank S + c4 N/(n+1).
Equivalently choose a minor of this size nonzero at some
small tau. That minor is a finite exponential polynomial
with algebraic coefficients and real algebraic frequencies,
evaluated at i tau. Grouping frequencies and applying
[Lindemann–Weierstrass, Popescu Theorem 3.2](https://arxiv.org/pdf/2306.14352)
transfers its nonvanishing to every nonzero real algebraic
tau, without any quantitative separation bound. W_N-I has
rank at most rank Q=rank S, since ker Q is pointwise fixed.
The ranks give the stated phase-one multiplicity mismatch.
