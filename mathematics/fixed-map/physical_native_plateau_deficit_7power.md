# A strict plateau deficit in the physical 7-power tower

**BGS-TRACE-672 (finite physical comparison).** At the maintained fixed
strength, the full weighted plateau has a strict deficit at each of
53 specified finite dimensions. The original bound through exponent 46
and its bounded local witness are retained below; the strengthened
full-band estimate through exponent 55 is at the end. This is not a
fixed-coupling limit.

Set `sinc x = sin(pi x)/(pi x)`,
`g(x) = exp(3 pi i x) sinc(x/4)^2` and
`w(t) = 16 (1-4|t-3/2|)_+^2`. In the Fourier convention exp(-2 pi i t x),
`hat g(t)=4 (1-4|t-3/2|)_+`, by convolution of the two interval indicators.
The support [5/4,7/4] excludes zero and the ramp, and integral w = 8/3.

For any deterministic N eigenangles periodically unfolded and translated
by a uniform origin, write Xi_N for the unfolded process and
`V_N = N^-2 sum_m w(m/N)|Tr U^m|^2`. Then
`E |Xi_N(g)|² = V_N` exactly by periodic Fourier series and Parseval.
The sum contains only positive m. The finite CUE expectation is exactly
`(1/N) sum_m w(m/N)`, since every included m exceeds N; for Sine_2 the
variance is 8/3 by the triangular Fourier transform of sinc².
Indeed CUE on the unfolded circle is the Fourier projection on
indices 0 through N-1, as follows by factoring its squared
Vandermonde joint density. The squared kernel has Fourier
multiplicities (N-|m|)_+, so the nonzero density covariance has
multiplicities min(N,|m|). For Sine₂ the Fourier projection is on
[-1/2,1/2]; the corresponding overlap is (1-|t|)_+. For odd N
the finite benchmark is exactly `8/3 - 32/(3N²) - 8r/N³`, where
`r=1` for `N=3 mod 4`, `r=-1` for `N=1 mod 4`. Indeed the sampled
distances from 3N/2 are the two copies of j+1/2 for
`0<=j<(N+r)/4`; summation of the resulting quadratic gives the formula.
The absolute series defining Xi_N(g) also converges in L1 owing to
the exact unit intensity, and the lattice comparator has V_N=0.

Explicit bounded test: assume `V_N <= 8/3-delta` with `0<delta<=8/3`.
Take an integer a>=1 with `2(a+1)exp(7-a)<=delta/4`, and
`R>=512 a/(pi^2 delta)`. Choose continuous compact cutoff 0<=chi_R<=1
equal to one on [-R,R]. For a locally finite counting measure eta put
`F(eta)=min(|eta(chi_R g)|²,a²)/a²`. It is continuous in the vague
topology, supported as an observable on a fixed bounded window, and
takes values in [0,1]. Then
`E_sine F-E_N F >= delta/(2a²)`.
Indeed put Z=Xi_sine(|g|). By the determinantal factorial density bound
0<=rho_k<=1 (Hadamard, since K(x,x)=1), expanding the nonnegative product
over points for a compact cutoff and taking monotone limits gives
`E exp(Z)<= exp(integral (exp(|g|)-1)) <= exp(4(e-1)) < exp(7)`.
Here |g|<=1 and integral |g|=4. Thus
`E[(|Xi_sine(g)|²-a²)_+] <= 2(a+1) exp(7-a)`.
No corresponding estimate is assumed on Xi_N: its clipped second
moment is bounded above by V_N. The unnormalized clip is 2a-Lipschitz
on C, so replacing g by chi_R g at both laws costs in total at most
`4a int_{|x|>R}|g(x)| dx <= 128 a/(pi² R) <= delta/4`, solely by unit
intensity. The stated gap follows. In particular any persistent raw
band deficit on an infinite subsequence directly refutes weak Sine_2.
An excess does not give this implication. An absolute deficit in the
adjacent-field readout (TRACE-671) transfers to V_N by its band l2 error.

This specializes the earlier project clipping strategy for low-pass
Poisson kernels to an explicit strict-plateau test, with no numerical
evaluation of Sine_2 and an explicit cap, local range and gap. It is not
a new general Sine_2 criterion in priority terms. The unresolved task
is an upper bound or asymptotic for the actual fixed map on this
weight. The fixed-coupling asymptotic remains open.

## Literal finite fixed-strength example: the 7-power tower

For the unmodified map at tau=10^-80, for every `N=7^n` with
`n>=3` and `N<=10^31`, one has `V_N<9/4`, so the same bounded
observable with delta=5/12 separates these physical dimensions from
Sine_2. This is a finite window, not a subsequential obstruction.

Use L=[[3,-4],[-2,3]], acting on periodic Weyl labels under inverse conjugation (forward conjugation uses L^(-1)). Its order mod 7 is 3, with
v_7(L³-I)=1 and invertible quotient (L³-I)/7 mod 7. The eigenvalues
mod 7 are distinct of order 3. Exact Egorov gives
`|Tr M^m|² = |ker(L^m-I mod N)|`. Thus this is 1 if 3∤m, and
`7^(2 min(n,1+v_7(m/3)))` otherwise, by the odd-prime binomial lift.

Put j=n-min(n,1+v_7(m/3)). The j=0 contribution is the scalar-return
mesh 3/7, giving exactly 32/49. The j=1 contribution is the mesh 3/49
with multiples of 7 removed, giving 14496/16807. For j>=2 the mesh
3/7^(j+1) hits the support in at most `7^(j+1)/6+1` places; each
carries mass 7^(-2j) and weight <=16. Summing this bound out to
infinity contributes at most 199/441. Finally the contribution
from 3∤m is at most `8/N+16/N²`. Their sum is <2 for N>=343.

For the literal kick Fourier l1 gives norm(A)<=
`1+4/10+4/100+4/100+1/10=79/50<2`. Unitarity and the telescope give
`|tr_N U^m-tr_N M^m| <= 2m tau N <= (7/2)tau N²` on this band.
The exact weight sum is < (8/3)N. Consequently the weighted l2 trace
norm changes by < `7 tau N^(5/2) <= 7/sqrt(100000)<7/300`. Since
`sqrt(2)+7/300 < 3/2`, the result follows. This proves an exact
upper estimate for the actual physical raw traces (all included clocks,
no phase average), via an operator-norm comparison, not numerical
diagonalization or a proof of deficit at arbitrarily large N.

## One concrete statistic for both finite CUE and Sine_2

Uniformly for N>=343 the finite Haar CUE benchmark exceeds
`9/4+2/5=53/20` by the exact odd-N formula above. Its periodic lifts
must not be treated as a determinantal process on the whole line:
distinct lifts of a point repeat exactly. Instead periodize |g| to H_N
on the circle of length N, and apply the circular factorial bound
rho_k<=1 there. Then `int H_N=4` and `sup H_N<=1+192/(pi² N²)`,
since on the closest lift |g|<=1 and the other lifts are at distances
at least `(j-1/2)N` twice per j; the sum of (j-1/2)^(-2) is at most 6
by the integral bound after j=1. Thus sup H_N<=1.001. Convexity yields
`E exp(Xi_CUE(|g|)) <= exp(4 (exp(1.001)-1)/1.001) < exp(7)`.
This is the same bound as for Sine_2. The exact unit intensity on the
line holds for all three laws. For both references choose delta=2/5,
a=13 and R=2000. Then the reference clipping error is <= 28 exp(-6)
<1/10 and the combined cutoff error is <=1664/(2000 pi²)<1/10.
Hence either reference exceeds the finite physical expectation of
the same [0,1] local observable by at least 1/845.

## Relationship to the maintained corpus

The maintained [inert band-two certificate](inert_band_two_20261129.md) already gives one rigorous
finite literal deficit at a much larger dimension, in a different
prescribed weight probing both the ramp and plateau. The distinction
here is the sign on a strict plateau-only band, a complete elementary
7-power family of finite dimensions, and one explicit bounded
observable compared with both references. The earlier [finite
prime-power comparison](prime_power_chronological_return_20261130.md) also already separates local modulated
observables on a much larger range. This is not
the first finite deviation or a new numerical dimension record;
the advantage is the signed full-band plateau diagnostic.

## Whole-band chronological improvement, through N=7^46

Define S_j=sum_{0<=l<j} A_l for A_l=M^l A M^(-l), and t=tau N.
In the literal Fourier symbol every nonzero label has coordinate
7-content at most 7 (Fourier l=0,±1 and |k|<10). A scalar coefficient,
if present, can always be removed without affecting squared traces.
By the same binomial lift a label repeats in the Weyl basis after
a period at least 3N/49. More precisely, for a label with content 7^a
(a=0 or 1), the order modulo its reduced modulus 7^(n-a) is
3*7^(n-a-1), and invertibility of the leading p-adic quotient makes
this also the order of every primitive vector there. For j<=7N/4,
any one image has multiplicity at most 29. This gives
`||sum_{l<j} M^l W_h M^-l||_(HS,norm) <= sqrt(29j)`, even if the
Weyl convention introduces phases on the images. Fourier l1 and the
triangle inequality over h give `||S_j||_(HS,norm) <= 9 sqrt(j)`,
since `(79/50)^2*29<81`. Also `||A_j||op<=79/50`.

For self-adjoint X,Y, comparing the generators of
`exp(itX)exp(itY)` and `exp(it(X+Y))` gives normalized
Hilbert-Schmidt error <= `t²||[X,Y]||_(HS,norm)/2`: the
instantaneous difference is `exp(isX)Y exp(-isX)-Y`, bounded by
`|s| ||[X,Y]||_(HS,norm)`; multiply by unitaries and integrate.
Iterating through the chronological product shows
`||U^m M^-m - exp(it S_m)||_(HS,norm)
 <= (t²/2) sum_{j<m} ||[S_j,A_j]||_(HS,norm)
 <= 10 t² m^(3/2)`.
Indeed `2*(79/50)*9 < 30` and the increasing-integrand bound gives
`sum_{j<m} sqrt(j) <= (2/3)m^(3/2)`.
Therefore `|tr_N U^m-tr_N M^m|<=9|t|sqrt(m)+10t²m^(3/2)`.
Since sqrt(7/4)<4/3 and the square root of the weight sum is <2sqrt(N),
the joint weighted trace l2 distance is smaller than
`24|tau| N²+47 tau² N⁴`. No power Taylor truncation, smallness
assumption, or averaging at different phases enters this inequality.

The exact j=2 contribution to the bare energy is
`30809888/282475249`. The bound from j>=3 is
`16[(7/6)/294 + 1/115248]`. Together with j=0,1 and the nondivisible
bound this gives V_bare <16/9 for every n>=3. For n<=46,
`|tau| N²=7^(2n)/10^80 < 57/10000`. Exact substitution gives
`24(57/10000)+47(57/10000)^2 < 1/6`. Hence V_physical <9/4
through N=7^46 (44 finite sizes). The comparator gap and bounded
observable above apply unchanged. This improves the *strict plateau*
window, not the larger prior finite void/canonical-band dimension
records, and still does not imply a limit at fixed nonzero tau.

## Why improving the first norm estimate cannot reach fixed coupling

For N=7^n, n>=3, in the periodic Weyl basis the norm form
`q(a,b)=a²-2b² mod N` is exactly preserved by L. The two labels
`(0,±7)` have q=-98, and no other Fourier label of the literal symbol
has this norm modulo N: |b|<10, a=0,±1, so equality modulo N>=343
forces integer equality. The two orbits are disjoint, since their
common order 3N/49 is odd and a nonzero vector cannot equal its
negative in odd characteristic. Their coefficients are conjugate
with real part 9/20 (the cos(14 pi q) contributes 1/2 and r/10
contributes -1/20; the sine term is imaginary). There is no Weyl
phase under exact Egorov in the periodic midpoint convention.
For each sign the coefficients in S_m are therefore the fixed
coefficient times nonnegative orbit visit counts. The counts sum to
m over 3N/49 positions. By Cauchy-Schwarz, on every clock,
`||S_m||_(HS,norm)^2 >= 2(9/20)^2 m²/(3N/49) = (1323/200)m²/N`.
This shows the first chronological Hilbert-Schmidt norm genuinely has
order sqrt(N) on the plateau. It is not a trace lower bound or an
estimate on exp(it S_m) at nonperturbative t. The fixed-coupling route
must use cancellation *after* taking the signed spectral or trace
observable, not just improve the prefactor in this norm telescope.

## Strengthened finite whole-band bound, through N=7^55

For the unmodified zero-character map with tau=10^-80, put N=7^n.
On the original squared-tent band the **full** form factor satisfies
V_N<1.643 for 3<=n<=54 and V_N<5/3 for n=55. The finite CUE expectation
exceeds V_N by more than one throughout these 53 dimensions. This
strengthens the preceding whole-band chronological bound through n=46.
It neither evaluates the fixed-strength limit nor estimates any
site-killed subset.

Use phase-free modular Weyls (ordinary-midpoint rephasing preserves the
absolute symbol coefficients) and write s=tau N. The two horizontal
marks ±(7,0) have mass 9/20 each; the rest have total absolute mass
.05+.02 sqrt(101)<.251 and 7-content zero. Indeed, with x=2 pi q,
R=1+cos x−cos 7x−(cos 6x+cos 8x)/2 and
R sin x=sin x+(sin 2x+sin 6x−sin 8x)/2+(sin 5x−sin 9x)/4.
The paired nonmajor horizontal masses at 1,6,8 are
sqrt(101)/100, sqrt(101)/200, sqrt(101)/200; the other horizontal
masses total 1/100, and the p-dependent part has mass 4/100. Thus
||A||<=a=1.151, and every nonzero mark has 7-content at most one.

Let d_m=1 if 3 does not divide m, and otherwise
d_m=7^min(n,1+v_7(m/3)). The split bare eigenvalues have order
T_r=3*7^(r−1) modulo 7^r. Hence the image of L^m−I is the
multiples of d_m, and its kernel has size d_m^2. In particular
|tr_N M^m|=d_m/N. Direct integer summation gives the bare energy
as 16 N^-4 times
    B_N(1)+sum_{r=1}^n (7^(2r)−7^(2r−2)) B_N(T_r),
where B_N(q) sums (4m−5N)^2 on the lower half and (7N−4m)^2 on
the upper half over multiples of q in the band. The finite CUE
expectation is 16 B_N(1)/N^3.

### Early levels: affine closure on the full band

For every finite unitary, the adjoint operator on all N-by-N matrices
is unitarily equivalent to U tensor conjugate(U); its m-th trace is
exactly |Tr U^m|². In the orthonormal modular Weyl basis, a commutator
with a raw mark changes a single Weyl label by that mark and has
coefficient of modulus at most twice its symbol coefficient. Moving
the bare actions across the marks transports their labels by exact
Egorov. Thus each ordered commutator term is supported on one affine
label shift composed with the bare L^m action: a diagonal term in the
adjoint trace requires (L^m−I)v=b for the corresponding transported
sum b. The image and kernel statements above imply that this has
either zero or d_m² solutions. No averaging of the physical phases
is used.

Expand the actual m-step adjoint trace in Weyl commutators with
C=2.302>2 sum |g_c|. Ordered times 0<=t_1<=...<=t_k<m with kick
slot floor(t_i) realize each Taylor denominator as the product of
the within-slot simplex volumes. A fixed sequence has an affine
root equation (L^m−I)v=b, with at most d_m^2 roots, and requires
the sum of its transported marks to vanish modulo d_m. If d_m>=49,
once the first k−1 times and all the marks are fixed, the final
mark restricts the last slot to one residue class modulo a period
at least 3d_m/49 (its 7-content is at most one). In the band,
m>=d_m, so the allowed length is at most 50m/d_m. For d_m<=7
the trivial bound m suffices. Each root contribution is bounded
by the product of twice the absolute Weyl coefficients. Integration
over the first k−1 times uses simplex volume m^(k−1)/(k−1)!.
The conditional allowed last-time length is <=50m/d_m uniformly in
those times; allowing the full final slot intervals only enlarges
this bound. The degree-k total divided by N² is therefore bounded
by 50 d_m X^k/((k−1)! N²). The exact finite-time series is absolutely
convergent, and summation over k>=1 consequently gives
    |Tr_HS Ad(U)^m−Tr_HS Ad(M)^m|/N^2 <= 50 d_m X exp(X)/N^2,
    X=C m tau N.
The phase-free convention is not needed for this absolute bound:
unit Weyl phases do not affect it. On the half-N-wide canonical
band the layer counts give sum_m d_m <= 2(n+1)N (for layer r use
at most N/(6*7^(r−1))+1 clocks). Weighting by w<=16 thus gives
an error <=1600(n+1) X_* exp(X_*)/N, X_*=(7/4)C tau N^2. This
upper bound increases along the tower; X_*<55 at n=48. The rational
replay bounds the weighted difference by 10^-6 throughout n<=48,
and checks the resulting strict inequalities using the exact bare
square sums. The exponential majorant is not an asymptotic estimate
at the prescribed fixed coupling.

### Later levels: dyadic weighted trace readout

Put P_m=U^m M^-m and A_j=M^j A M^-j, so
P_{m+1}=P_m exp(is A_m). For any consecutive interval I of length
L<=3N/49, each transported mark has no repetitions; the dominant
opposite marks lie on disjoint orbits since their order is odd, and
the minor marks have a different valuation. Parseval for each track
and the triangle inequality for the minor tracks yield the normalized
Hilbert–Schmidt bound ||sum_{j in I} A_j||_2<=b sqrt(L), with
b=.685 since 2(.45)^2+(.251)^2<b^2.

For start c, let S_i=sum_{0<=j<i} A_{c+j}. Discrete Abel summation
rewrites sum_{j<L} P_{c+j} A_{c+j} as
P_{c+L−1} S_L + sum_{1<=j<L}(P_{c+j−1}−P_{c+j}) S_j.
The consecutive operator differences are <=a s. The integral Taylor
remainder in exp(is A_j)−I−is A_j has normalized Hilbert–Schmidt
norm <=ab s^2/2. Using sum_{j<L} sqrt(j)<=(2/3)L sqrt(L) gives
    ||P_{c+L}−P_c||_2 <= G(L)
    = b s sqrt(L)+(2ab/3)s^2 L sqrt(L)+(ab/2)s^2 L.
For 49<=n<=55 set l=floor(5/(4s))<=3N/49. Split any interval into
q full l-blocks and r leftover, obtaining Delta(L)=q G(l)+G(r)
when L=q l+r. This uses unitary products, not truncation of the
long ordered series.

For J consecutive clocks the Gram of {M^-m} in normalized
Hilbert–Schmidt space has absolute row sums at most
    R(J)=1+(2n+1)(J−1)/N.
Indeed d_d=1+sum_r (6*7^(r−1)) 1_{T_r|d}, and in each row the
positive and negative distances divisible by T_r total at most
(J−1)/T_r: at location j they number floor(j/T_r)+floor((J−1−j)/T_r).
The absolute row sum is thus bounded by the diagonal term 1 plus
(2n+1)(J−1)/N. The Gram is Hermitian positive semidefinite, and its
operator norm is bounded by the maximum absolute row sum (or the
Schur bound using the same column sums). The synthesis map from scalar coefficients to the family {M^-m}
has squared operator norm equal to the Gram operator norm. Applying
its adjoint in the normalized Hilbert–Schmidt inner product therefore gives sum_m |tr_N(X M^m)|²<=R(J)||X||_2². This inequality
allows X to be arbitrary; no commutation with M is needed.

Let the canonical integer band start at u and have M_c clocks.
Write D for the least power of two >=M_c. Split P_m−I into the
common anchor P_u−I and binary increments from u to m. For level
L=2^j the kth right cell
    [(2k+1)L,min((2k+2)L,M_c))
relative to u has constant increment P_{u+(2k+1)L}−P_{u+2kL};
the other cells have zero increment at that level. Explicitly, for
a relative index r=m−u use its binary expansion: for every nonzero
bit of size L=2^j the increment joins the successive truncations
2L floor(r/(2L)) and 2L floor(r/(2L))+L. In decreasing bit order these
intervals tile [0,r] without overlap, so their increments telescope
exactly to P_m−P_u. Each nonzero bit selects precisely the stated
right cell, and every level L<D has at most D/(2L) nonempty right
cells. In each nonempty
cell I use the maximum w_I of the continuous weight between its first
and last sampled clocks. The weighted trace norm of a level is at
most Delta(L) sqrt(sum_I w_I R(|I|)), by the local frame and the
disjoint clock cells. When there are more than 16 cells, use the
upper bound 16 D R(L)/(2L) inside the square root; otherwise keep
the exact clipped heights. Add the anchor term
sqrt(16 R(M_c)) Delta(u) and the contributions of all levels by
Minkowski. Since tr_N U^m=tr_N(P_m M^m), the resulting bound is an
additive error on sqrt(V_N), with no separate sqrt(N) applied to a
fixed increment.

The [exact replay](../../computations/verification/verify_bgs_seven_power_full_trace.py)
computes the square sums and outward square-root bounds. It gives a
weighted error below 0.000069564 at n=54 (V_N<1.642950) and below
0.009080908 at n=55 (V_N<1.666131952211; the finite CUE gap is >1.0005).
See the [dated evidence](../../evidence/research/20261216_seven_power_dyadic_window/README.md)
for execution scope. The former bounded-observable and Lean receipts
retain their original scope; this added analytic comparison is not
formalized.
