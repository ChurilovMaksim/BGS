# A general finite-band toral-kick criterion for a two-generator adjoint gap

A companion to the [explicit detector and crossover theorem](physical_native_two_generator_gap.md). The second generator is one chosen Weyl displacement, not a random kick.

Consider a hyperbolic \(S\in{\rm SL}_2(\mathbb Z)\) for which the
odd-dimensional zero-character metaplectic implementation has exact
ordinary Weyl covariance (e.g. the parity-preserving convention
\(S=I\bmod2\)). Let \(g\) be a real trigonometric polynomial, and write
\(U_{\tau,N}=e^{i\tau N\operatorname{Op}_N g}M_S\).
Assume the nonconstant Fourier support \(\mathcal S\) generates the
integer lattice as a group. Identify raw and ordinary Weyl labels through
the same integral exchange used for the physical map. Choose a fixed
odd prime \(q\) and raw integer lift \(w\) of an eigenline of the raw
\(S^{-1}\) action modulo \(q\), eigenvalue \(b\in\{1,\ldots,q-1\}\).
Require that its Weyl-conjugation character exponents are distinct
on the ordinary labels \(\mathcal S\cup\{0\}\) modulo q, and that
the ordinary label \(a=JS w\) of the bare image of \(T_w\), with \(J\) the coordinate swap, is not parallel to any \(\ell\in\mathcal S\) over the reals. In fact the latter follows modulo \(q\) from character separation and the eigenline property.
For odd \(N\) coprime to \(q\) put \(Z_N=T_{q^{-1}w}\).

Then some \(c>0,\tau_0>0,N_0\) depending on the fixed data work
simultaneously for all such \(N\ge N_0\), \(0<|\tau|\le\tau_0\),
every normalized Hilbert--Schmidt traceless matrix \(P\), and every
choice of unit phases \(\alpha,\beta\):
\[
 \|\operatorname{Ad}_{U_{\tau,N}}P-\alpha P\|_2^2+
 \|\operatorname{Ad}_{Z_N}P-\beta P\|_2^2\ \ge\ c\tau^2.
\]
There is no operator-norm bound, positivity or simplicity assumption
on P. This includes the literal kick and all large seven powers.
The conclusion is an adjoint gap with an intervention, not universal
statistics for the powers of the single physical map.

## Availability of the arithmetic detector

One may first take any sufficiently large split prime q excluding a
fixed finite set. Such primes exist: the positive hyperbolic
discriminant \(\Delta=(\operatorname{Tr}S)^2-4\) is not a square,
and \(x^2-\Delta\) has infinitely many prime divisors prime to
\(2\Delta\). For the latter, if they were all in a finite set
\(\mathcal P\) enlarged to include divisors of \(2\Delta\), take
\(x=\Delta(\prod_{p\in\mathcal P}p)t\). Then
\((x^2-\Delta)/\Delta\) tends to infinity and is −1 modulo every p
in that set, contradiction. A new prime divisor gives distinct
roots modulo q. For each nonzero difference of distinct support
labels including zero, use its raw corresponding lattice vector
\(l\). The integer \(\det(l,S l)\) is nonzero, since a rational
eigenline for a hyperbolic integral determinant-one matrix would
give a rational algebraic-unit eigenvalue ±1. Avoid divisors of
all these finitely many determinants. Then \(l\) is not on either
mod-q eigenline and the character exponents separate, by the
nondegenerate planar symplectic pairing. Choose a lift w that
also avoids the finitely many parallelism lines in the real
condition on a, which is possible in the coset \(w+q\mathbb Z^2\).

## The two exact filters

Let \(\epsilon\) be the larger residual on the left before squaring.
Write \(v=q^{-1}w\bmod N\), \(\chi(l)\) for its Weyl-conjugation
character, and \(\chi_0(l)\) for the corresponding primitive q-root
factor. For every fixed label, \(\chi(l)=\chi_0(l)(1+O(1/N))\)
uniformly over the nonzero possible inverse factors for q.
The vector-valued filter with columns \(1,\chi(l)^h\),
\(0\le h<q\), \(l\in\mathcal S\), has lower singular value at
least 1/2 for all sufficiently large N after dividing the h-norm
by \(\sqrt q\): its limit is a fixed collection of orthonormal
DFT columns, and the finitely many entries converge uniformly.

As in the literal first-order kick derivation, let
\(V_h=\chi(a)^{-h}Z_N^h U_{\tau,N} Z_N^q U_{\tau,N}^*Z_N^{-h}\).
Its adjoint phase on P is \(\beta^q\) up to \(O(\epsilon)\)
(the word length is bounded in N). Each \(V_hV_0^*\) thus
approximately commutes with P. Expand about the fixed bare
label a: its coefficient at nonconstant \(W_l\) to first order
is \(\tau g_l(\chi(l)^h-1)d_{l,N}(a)\) times a unit scalar, with
\(d_{l,N}(a)=-2N\sin(\pi[l,a]/N)\).
The error has weighted Fourier cost \(O(\tau^2)\) uniformly:
a finite step shifts the support a bounded amount and its
coefficient grows at most linearly in the number of previous
steps, so the factorial cancels and the tail is geometric.
Let \(\beta_*= \max_i\|[P,W_{e_i}]\|_2\).
A weighted Fourier error has commutator at most its cost
times \(\beta_*\). Since \(\mathcal S\) generates the integer
lattice, the two basis words have fixed-length realizations
using these support Weyls, up to scalar phases. Apply the
finite filter, including its constant column, and use that
every limiting \(|g_l d_{l,N}(a)|\) is nonzero. We obtain
\(\beta_*\le C(\epsilon/|\tau|+|\tau|\beta_*)\), and hence
\(\beta_*\le C'\epsilon/|\tau|\) by absorption. In centered
modular Weyl coordinates this bounds the RMS radius divided
by N by \(C''\epsilon/|\tau|\), both for P and \(R=M_SPM_S^*\).

For the second filter use the exact \(v+d=bSv\bmod N\), where
\(d=(bSw-w)/q\) is fixed integral in raw coordinates.
Let \(\mathcal D=\operatorname{Ad}_{T_d}\) and
\(\mathcal K_h=\operatorname{Ad}_{Z_N^h K Z_N^{-h}}\),
\(K=e^{i\tau N\operatorname{Op}_N g}\).
Then \(\mathcal K_h\mathcal D^{-h}R\) is within \(O(\epsilon)\)
of a unit scalar times P. Indeed
\(\operatorname{Ad}_{Z_N}^{-h}\mathcal D^{-h}R\) is within
\(O(\epsilon)\) of \(\beta^{-bh}R\), and
\(\operatorname{Ad}_K R\) is within \(\epsilon\) of \(\alpha P\).
This keeps the fixed Weyl nuisance exactly rather than estimating
it by the small commutator \(\beta_*\).

For a bounded angular test \(A_u\) shifting by \(-u\), conjugating
it by \(\mathcal D^h\) multiplies by a scalar \(\lambda_u^h\);
similarly \([A_u,D_l]\) acquires the scalar for shift \(l-u\).
In the quadratic expectations of the above common outputs, the
true zeroth-order term is \(\lambda_u^h B_u\). First-order terms
are \(\tau g_l \rho_l^h c_l\) with
\(\rho_l=\chi(l)e(O(1/N))\) an exact character including the
twist, and \(c_l=\langle R,[A_u,D_l]R\rangle\).
Take the difference at consecutive h after multiplying the
previous value by \(\lambda_u\). The zeroth-order term cancels
exactly, and the common-output zeroth term is an unknown constant
which can be included as the constant filter column. Since
\(|\rho_u-\lambda_u|\) is bounded away from zero at large N,
finite filtering gives
\[
 |c_u|\le C(\epsilon/|\tau|+|\tau|).
\]
The derivation uses a smooth radial cutoff at a fixed fraction
of N in \(A_u\) to stay away from modular wrap. For each fixed
finite shift, the multiplier differences on the occupied
angular symbol have the \(O((1+|k|)^{-1})\) and
\(O((1+|k|)^{-2})\) first/second bounds; combine with
\(|d_{l,N}(k)|\le C\min(|k|,N)\), its first differences \(O(1)\),
and second differences \(O(1/N)\). This gives a uniform bounded
double commutator for exactly the test, not the kick itself,
and justifies the \(O(\tau^2)\) Taylor remainder in expectation.
All constants are fixed by the finite support and cutoff.

## Closing the generic gap by an angular limit

The remaining argument here uses no explicit small-frequency
enumeration. If there are no positive \(c,\tau_0,N_0\) as claimed,
take a contradiction sequence \(N_j\to\infty\), \(\tau_j\to0\),
\(\epsilon_j/|\tau_j|\to0\). The first filter makes the Weyl
mass sublinear in radius for both \(P_j\) and \(R_j=M_S P_jM_S^*\).

Fixed Weyl coefficients of \(P_j\) tend to zero. Indeed for any
fixed label \(k\), the kick conjugation of \(W_k\) differs from
\(W_k\) by \(O_k(|\tau_j|)\) in normalized HS, by integrating the
exact generator on this one input. Therefore any subsequential
weak Fourier limit of \(P_j\) is a mean-zero eigenfunction of the
**bare** Fourier permutation (extract the unit phase too). It is
zero: every nonzero integer frequency has an infinite bare orbit
in both directions by hyperbolicity, and the coefficients of an
\(\ell^2\) eigenvector on it have constant modulus. The same holds
for \(R_j\). Hence normalizing the squared moduli of the nonzero
Weyl coefficients as a probability on the projective angle yields
subsequential weak limits of total mass one without a bounded
frequency component.

Here the ordinary-label matrix \(L\) is \(J S J\) for the coordinate
swap \(J(q,p)=(p,q)\); for the literal equal-diagonal example it is
\(S^{\mathsf T}\), but this is not true for every S.
A smooth real projective-angle symbol is a diagonal Fourier test,
cut off smoothly at a fixed fraction of N to avoid wrap. Its first
commutator with the kick generator is uniformly bounded by the
same shift estimates as before. Thus its expectation on \(R_j\)
and on \(\operatorname{Ad}_K R_j\) differs by \(O(|\tau_j|)\).
The latter is phase-close to \(P_j\). On the mass at sublinear
radii bare label transport is exactly \(L\) without modular
aliasing, so the common projective probability limit is invariant
under \(L\). Hyperbolicity forces it onto the two eigenlines:
the distance of every projective orbit to their union tends
to zero, and invariance and bounded convergence suffice.

Choose a single nonzero support direction \(u\). It is an integer
vector, so it is parallel to neither irrational eigenline of
the hyperbolic integral \(L\). Choose a smooth \(\pi\)-periodic
angular function \(b_u\) whose derivative is positive on both
eigenlines. Its derivative can have zero circle mean: take
positive bumps on the two lines and a compensating negative
bump in a disjoint open arc. Use the same cutoff angular shift
test \(A_u\) in the second filter. The diagonal commutator
\([A_u,D_u]\), on large sublinear frequencies of direction
\(\theta\), has value
\[
 -2\pi (u_q\sin\theta-u_p\cos\theta)^2 b'_u(\theta)
       +O(|k|^{-1}+|k|^2/N^2).
\]
Its error tends to zero in expectation because fixed Weyl mass
escapes, large-radius tails vanish by the first filter, and
the finite-cutoff diagonal is bounded. But the limiting
expectation is strictly negative on both projective eigenlines
and the angular limit has mass one. This contradicts the
second-filter bound \(C(\epsilon/|\tau|+|\tau|)\to0\).
It proves the claimed finite-threshold existence statement
with only lattice generation of the support. No classical
mixing theorem and no finite lattice sign calculation are used
for this general conclusion. The explicit margins for the
literal support use three angular multipliers and the exact
finite coercivity check, avoiding all angular limiting arguments.
