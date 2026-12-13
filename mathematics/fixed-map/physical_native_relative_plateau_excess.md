# A displaced form-factor excess as a local-law obstruction

**BGS-TRACE-673 (conditional criterion and finite comparison).** No
infinite physical comparison is asserted. Set
`w(t)=(1-|t|/a)_+`, `G(x)=a sinc(ax)^2`,
and `phi_b(x)=G(x)(1-cos(2 pi b x))`. The latter is pointwise
nonnegative, is zero at x=0, and decays as x^-2. Centered spectral
measure μ_N = sum_(m nonzero) |tr_N U^m|² δ_(m/N) on the full real
axis. Put E_N(b) = ∫ w(t-b) d(μ_N-μ_S)(t), where
μ_S(dt)=min(|t|,1)dt. For γ_N,γ_S the full spatial autocorrelations,
exact Parseval/Poisson and evenness give
`γ_N(phi_b)-γ_S(phi_b)=E_N(0)-E_N(b)`.
The identical m=0 contribution w(0)-w(b) cancels; no signs other
than the explicitly signed comparison are discarded.

If E_N(b)-E_N(0)>=δ>0, there is a bounded continuous compact local
statistic whose Sine₂ expectation is greater by at least δ/(2B),
with the same statistic usable for all N. Fix a continuous
nonnegative cutoff χ_R on [-R-1,R+1] equal to one on [-R,R].
Take ρ(x)=(1-|x|)_+ (integral one), and
`K_R(eta)=∫ρ(x) χ_R(y-x)phi_b(y-x) deta(x)deta(y)`.
The intensity-stationary expectation, before clipping, is
γ_N(χ_R phi_b) <= γ_N(phi_b). For Sine₂ the cutoff costs at most
`∫_(|x|>R) phi_b(x) dx <= 4/(pi² a R)` by the pair density
bound and phi_b(0)=0. Choose R≥16/(pi² a δ).
Since K_R<=2a C² for C the count on [-R-2,R+2] of length L=2R+4,
the Sine₂ factorial densities ≤1 imply
`E K_R² <=4a² (L^4+6L³+7L²+L)`.
Thus B≥16a²(L^4+6L³+7L²+L)/δ makes clipping loss ≤δ/4 on the
reference. On the physical side clipping can only decrease the
statistic. The observable min(K_R,B)/B is the desired continuous
bounded local test. In particular weak Sine₂ forces
`limsup_N[E_N(b)-E_N(0)]<=0` for every fixed a,b, without a
second-moment bound on the prelimit spectra. An absolute excess has
no such implication; this *relative* excess does. This uses the
standard positive spatial defect principle via an explicit
nonnegative modulated test; no priority is claimed for its general
principle.

## Literal finite 7-power result

Use a=1/4 and b=3/2. Write H_N=∫w(t-b)dμ_N and L_N=∫w(t)dμ_N.
The Sine reference values are H_S=1/4, L_S=1/48.
For the original fixed-strength map and each N=7^n, 3≤n≤45, we prove
H_N-L_N>1/4 and H_N>1/4. Hence there is a strict positive excess
relative to the small-frequency excess, and the same compact
bounded test works at all 43 sizes with δ=1/48.
Moreover H_N exceeds the finite CUE triangular benchmark as well:
the latter is (1/N)sum_m w(m/N-3/2) ≤ 1/4+2/N by a direct monotone
Riemann comparison on the two halves, while the proof below gives
H_N>=H_N-L_N>0.258 and N>=343. This occurs on the identical strict
plateau [5N/4,7N/4] where TRACE-672 proves a deficit for the *squared*
triangular weight, relative to finite CUE. So these are actual
opposite signs depending on the weight, not a pure one-sign deficit
of the signed frequency measure on that plateau.

For the bare cat the exact 7-adic shell formula in TRACE-672 applies
to each weight. In the scalar shell j=0, H=2/7 and L=0. In j=1,
H=186/2401 and L=152/2401, from the grid 3k/49 excluding multiples of 7.
All remaining H are nonnegative. For j≥2, L contribution is bounded
by (7/6)7^-j: the two low halves admit at most 2*7^(j+1)/12
nonzero indices, each with squared trace weight 49^-j. Their total is
at most 1/36. Nonmultiples of 3 contribute at most 1/(2N) to L, since
its support |m|<N/4 and the unnormalized squared trace is one.
Thus H_bare-L_bare >= 23393/86436 for N>=343.

Also H_bare+L_bare <4: shell j has at most (7^(j+1)/3+1) total
indices for both weights with multiplicity; summing against 49^-j and
adding at most 1/N+2/N² for nonmultiples of 3 gives at most
49/18+49/48+1/N+2/N²<4. The combined weight has discrete sum <4N
and support in |m|≤7N/4. Use negative clock equality of squared
magnitudes (or |tr U^-m - tr M^-m| = |tr U^m - tr M^m|).
The chronological bound leading to TRACE-672 remains valid verbatim
for the combined weight, so weighted trace l2 distance is at most
epsilon = 24r+47r² for r=|tau|N²<1/8000 (n≤45).
The difference of H-L between U and M is bounded by
epsilon(4+epsilon), by Cauchy-Schwarz for the weighted signed
quadratic form. Direct rational arithmetic gives
23393/86436-epsilon(4+epsilon)>129/500=0.258>1/4+2/343.
Neither a deficit nor excess of the literal map on an infinite
subsequence is proved. The point of the relative criterion for
later work is that any proof of a high-band positive anomaly
larger than the low-band excess also directly obstructs weak Sine₂.

## Exact odd-N CUE controls and a third positive weight

For finite CUE, put r=1 when N≡3 (mod 4), r=-1 otherwise. Exact
arithmetic summation of the triangle and the low ramp gives
`H_CUE=1/4-1/(4N²)`,
`L_CUE=1/48-7/(48N²)-r/(8N³)`.
For H, reverse the sum about 3N/2: twice the distances j+1/2 run
through the support for 0≤j<(N+r)/4. For L, sum
`2m(1-4m/N)/N²` up to floor(N/4)=(N-2-r)/4. Therefore
H_CUE-L_CUE<11/48 at all odd N>=3, and our δ=1/48 relative comparison
also holds with this reference. In the 43 sizes above the excess of
the positive plateau weight w-w² (centered at b) is larger than 1/30:
the H excess is >129/500-1/4, while the w² deficit is
>1/6-2/(3N²)-1/(2N³)-9/64 via TRACE-672's exact quadratic
benchmark, with N>=343. This weight is zero at the midpoint and
at both endpoints; the rigorous opposite signs do not require
pointwise spectral density or absolute continuity.

The same bounded relative test can also separate finite CUE; periodic
lifts matter. Take R=400, L=804. The continued finite CUE pair measure
is the periodic off-diagonal density (bounded by one), plus unit atoms
at every multiple of N, not just at zero. Its cutoff tail is bounded
by `4/(pi² a R)+8/(pi² a N²)<delta/4` using ∑_{k≥1} k^-2≤2.
The local unfolded count C is at most three times the CUE count
in the projected arc, because L≤3N. The projected arc length is at
most L. Hence E_CUE C^4≤81(L^4+6L³+7L²+L) by the determinant
factorial bounds on the circle. Choose
`B=81*48*(L^4+6L³+7L²+L)` (a=1/4, δ=1/48).
The cutoff and clipping losses are each ≤δ/4 for either reference;
the same observable has expectation gap at least 1/(96 B).

## Disjoint strict-plateau windows: actual opposite signs at fixed finite strength

Derived from the exact TRACE-672 arithmetic and chronological bounds;
no infinite-subsequence claim. For all 44 sizes N=7^n, 3≤n≤46, define
the positive-band statistic V(w)=N^-2 sum_{m≥1} w(m/N)|Tr U^m|²,
at unchanged tau=10^-80 and zero boundary phase.

- The center triangle w_c=(1-8|t-3/2|)_+ on [11/8,13/8]
  has V(w_c)<1/10 while exact finite CUE has at least 1/8-2/N².
- In each side triangle w_±=(1-35|t-b_±|)_+ with b_- =9/7,
  b_+=12/7, V(w_±)>49/50, while finite CUE is <= 2/35+1/N.
  Their disjoint supports are both contained in [5/4,7/4] and
  avoid the central window. This comparison uses each full positive
  weighted band; the positive lower bound uses one actual scalar
  clock of the *bare* reference and a rigorous physical comparison.

Proof. Write r=|tau|N²<57/10000 in the stated sizes. The chronological
bound in TRACE-672 gives uniform normalized-trace perturbation
before squaring: for m≤7N/4,
`|tr_N U^m-tr_N M^m| <= e / sqrt N` where
`e=12r+(70/3)r² <7/100`. This is from
9|tau|N sqrt(m)+10 tau²N² m^(3/2) and sqrt(7/4)<4/3.
At each m=b_±N the bare cat is scalar, so the physical normalized
trace magnitude is >99/100 since N≥343. The two positive bands
have nonnegative weights of value one at that clock and bounded by
one throughout, giving the asserted lower and Haar upper.

For the center, the bare scalar mesh 3/7 misses the open support.
The next shell is the 3/49 mesh excluding 7-multiples; its exact
weighted contribution is 100/2401. In shells j≥2, the center support
hits at most 7^(j+1)/12+1 points, giving total bound
`1/72+1/2352=101/7056` after multiplying by 49^-j and summing.
The remaining nonmultiples of 3 contribute at most 1/(4N)+1/N².
At N≥343 the sum is < (6/25)². The center weight sum is <N since
its support length is 1/4 and it is bounded by one, so the weighted
ell² normalized amplitude perturbation is <e. Therefore
V(w_c)<(6/25+7/100)²=961/10000<1/10.
For finite Haar the center support includes L sampled distances
j+1/2 on each side of 3N/2, L=floor((N+4)/8) at odd N, giving
V_CUE(w_c)=2L/N-8L²/N²=1/8-8(L/N-1/8)²≥1/8-2/N².

This tightens the previous different-weight observation to *disjoint
location*: finite exact resonant side bands and a finite raw deficit
on the middle band. Neither sign is asserted at unbounded N. The
calculation identifies the two physical trace clocks the resonant
mechanism would have to preserve, or cancel, in any longer argument.

## Whole pair law from a single arbitrary low-frequency tent, conditional on weak convergence

Assume weak Sine₂ and only `∫w(t)dμ_N(t)→a²/3` for one fixed
`0<a<1` (where w is the stated tent). Then the full signed trace
measure converges and therefore the usual pair law follows. This
does not assert the weak law nor that low-frequency matching occurs.

Indeed the exact positive spatial test already gives
`(δ_0+μ_N)(w(·-b)) ≤ (δ_0+μ_N)(w)` for every real b.
Thus all frequency intervals of length a have uniformly bounded
mass. Any subsequence has a further vague limit μ. For h smooth,
compactly supported away from zero, its inverse Fourier transform
is Schwartz; exact intensity and compact truncation imply that
the complex linear statistic converges in law under weak Sine₂.
Its second moment has the lower bound given by Sine₂ (Fatou/
Portmanteau), hence μ(|h|²)≥μ_S(|h|²). The same holds for any compact
smooth h after centering by its fixed intensity mean. Approximate
the square root of any nonnegative continuous compact function
uniformly by smooth functions on a slightly larger common compact
set to get μ≥μ_S. In particular D=μ-μ_S is a positive measure.
The relative excess constrained by the compact positive spatial test
then gives D(w(·-b))≤D(w)=0 for all b. Translates are strictly
positive on all intervals of radius a, so D=0. This proves vague
convergence of the whole signed trace measure (after the prescribed
subtraction). The uniform mass bound controls all Schwartz tails;
Poisson and compact approximation of the positive spatial pair
measures give the usual full pair law. This derives the pair upgrade
using *any* narrow low-frequency tent, not just the previously
prescribed global kernel. It also excludes a nonzero constant
multiplicative error c in a limiting spectral density c min(|t|,1)
if weak Sine₂ independently holds: c<1 contradicts positivity of D,
and c>1 violates D(w(·-b))≤D(w) for b>1+a.
