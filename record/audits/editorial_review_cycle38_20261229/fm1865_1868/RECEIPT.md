# Independent mathematical/editorial audit — cycle 38 (2026-12-29)

## Scope, decision and integration

Reviewed BGS-TRACE-1865–1868 against recovered exact Git baseline
`a0aaeef504b186244062de381b6e85271d707827` and observed main
`aa6ead355603807cc44f44dc7e1a3fb1ab13b1e6` (2046 current registry rows).
All four own source blobs and their own linked verifiers/formalization files
agree byte-for-byte between these two baselines. The current main has some
edited antecedents (1847 and 1848); inspected exact diff. Their relevant
weighted Cauchy lower bound and exact bare-energy formula are unchanged.
TRACE1847 now links only the actual retained PrefixAbelEnergyFinite.lean
rather than also the removed PrefixCauchy.lean from the older baseline; this
is reconciled in the live registry, not a missing current dependency.

**Decision:** scoped analytic PASS for 1865, 1867, 1868; conditional
implication only for 1866, whose state must remain verification-pending.
No proof-breaking contradiction or numerical counterexample to their
stated scope was confirmed. No promotion to native weak-prefix, raw
unmarked V_N, or BGS asymptotics. The audit corrects one missing directly
invoked proof dependency, several precision issues, and the scholarly
presentation. No push, C0 edit, prior seal replacement, or claims of
new Lean compilation. The 5+4+6+4=19 existing named finite Lean
constituents were inspected, not rebuilt by this package.

Apply the four `trace1865-source.patch` through `trace1868-source.patch`,
`trace1865-1868-tex.patch`, and `trace1865-dependency.patch`. The latter
adds TRACE1847 to 1865 dependencies; both baseline and live main closure
contain 681 ancestor IDs and no path back to 1865. The six patches
applied cleanly against copies of exact current main and also against
the recovered baseline. Root needs to regenerate exact changed-contract
and file hashes in inventory/ledgers, link this immutable receipt and
independent verifier output to the four reviewed rows, and perform full
preflight. The patches alone do not claim integrated-head verification.

## TRACE1865: winding variance and critical harmonic interpolation

The centred law is exact: on the unfolded length-N circle, the empirical
count staircase falls with derivative -1 between atoms and jumps by one
per label. Split multiple jumps into labelled unit segments. Integrating
a primitive of an arbitrary continuous test over one complete sawtooth
cycle gives the equality of the mixture of unit intervals with the
Lebesgue distribution of the staircase; cyclic seam re-labelling and
the lift shift are handled together. In particular mean zero is verified,
variance adds exactly 1/12, and the circular Bernoulli kernel agrees with
the Fourier pair sum normalization. The analytic determinant logarithm
is the unwrapped branch at zero, not the principal determinant phase:
each scalar argument has absolute size at most pi/2 at interior radii,
so the radial boundary and Parseval identities have the stated signs
and normalization.

Shortest displacements to the rotated regular clock are no larger than
the centred labelled lifts. TRACE1864(7) bounds every dyadic octave by
(558+396/t) times the sum of min(4s^2/t,s), t=N/K, for the unit
discrepancy clock. The Fejer/short-arc/long-arc proof remains valid
for K>=1 even when t<1; this previously implicit scope is important
for the full Abel tail. At s<=1 the sum is O(s^2); at s>1 the scales
t>=4s sum geometrically to O(s), the scales 4<t<4s number
O(log(2+s)) and each costs O(s). In the weighted high octaves
K>=N/4 the factor exp(-theta K/N) controls both (1+K/N) and
(K/N)(1+K/N), with constants uniform in the grid origin. This
proves the per-label min cost and the L2/Hilbert norm estimate.
Cauchy-Schwarz and the tangent bound for log(2+s) give the min
(V,sqrt(V)[1+log(2+sqrt(V))]) after averaging. V=0 is the exact
rotated clock, not division by zero.

**Missing dependency now made explicit:** the nonnegative sign of
sqrt(E_theta/N)-sqrt(-log(1-exp(-theta))) uses TRACE1847(1) at
r=exp(-theta/N), ordinary integer multiplicities. The Cauchy Gram
identity G-11*=sDGD* gives 1*G^{-1}1=1-s^q by the rank-one determinant
lemma. Weighted Cauchy and integration give E(r)>=L_q(r)>=L_N(r)
because q<=N in this setting. Arbitrary positive real masses without
q<=N are not silently substituted. The exact Cauchy inverse identity
was independently checked for 90 rational complex Gram fixtures.

Small variance comparator: the cosine move on the 41-grid has exact
centred displacement square average h^2/2; its first nonzero
microscopic chosen Fourier coefficient is i*pi*h/41+O(h^2), giving
a strict quadratic lower order on the prefix. Repeated clusters
of k labels in every q translated cells have variance
(k^2-1)/12+O(kN^-2) and harmonic prefix ~ k log k, because only
multiples of q contribute and all strict prefix multiples see a
cluster phase variation O(N^-2). For N=41^n take the largest 41-power
not exceeding logN/loglogN (within a fixed factor), so the sharp
little-o threshold cannot be weakened generally to big-O. The
smooth global density drift comparator indeed has its first mode
~sqrt(N) in ordinary traces while the higher Taylor coefficients
before degree m vanish by root-of-unity alias exclusion; factorial
tail yields a bounded P/N despite S2 >= cN. These are independent
spectral comparators, not the fixed map.

For the actual TRACE113 low-window cap, choose b small enough that
rho^floor(b log N)=o(N). For order-K Fejer, positivity and the
first K-1 trace bound give count O(N/K) in each length-1/K angular
cell via the near-origin lower bound of the kernel. The same
large-sieve estimate (4) of 1864 after multiplying coefficients
by the block translation phase works for *every* K-block.
The sum of squared counts is O(N^2/K), hence block L2 sum O(N^2);
divide by (jK)^2 and sum j>=1 to get O(N^2/K^2). This block
justification is now explicit in both prose and TeX. It is not a
native polylogarithmic upper bound. TRACE1829 comparator cluster
variance lower bound follows from exact pair-square identity
on a linearly charted cluster fraction. No unsupported new
comparison is introduced.

## TRACE1866: positive-density highpass

For merely measurable f with 0<c<=f<=C and mass N, F(t)=int f
is increasing bi-Lipschitz on its periodic lift. The mean-zero
staircase Fourier coefficient has magnitude |p_m-q_m|/(2pi m),
so T_f/(2pi^2) is the centred physical Lebesgue variance. Mapping
to F-coordinates uses density-weighted integration and re-centres
at the new mean, which can only lower weighted squared error
relative to any other centre. This gives transformed variance
at most C times the physical variance. Use the exact unit-clock
law from 1865; transform the corresponding matched quantile
positions back by the inverse lift before reducing modulo N, so
shortest physical s<=|d|/c. Reference count on every interval
is <=C|I|+1. The generalized 1864 proof works with this cap:
short bins <=3Ct/2+1; long destination count q obeys
q^2<=2(Ct+1)q+4C sum s_a by sorting; same Fejer square sum
and triangle yield C'(1+t^-1) per-label min cost for all integer K.
Summing the same prefix/Abel octaves and tangent estimate is valid.

The quantile reference itself has centred staircase uniformly
bounded by 1, so its discrete-to-continuous Fourier difference
squared/m^2 sums <=2pi^2. The strict prefix conversion m<N/4
and full Abel conversion sup_m m e^(-theta m/N)=N/(e theta)
give the additive constant. The smooth drift comparator is
admissible and has q_1=sqrt(N)/2 exactly, all higher q_m=0:
T_f=O(1) with P/N=O(1) while ordinary full winding S2>=cN.
For exact low-mode projection, Fourier orthogonality gives q_m=p_m
for m<=K and 0 beyond. The proof yields a genuine sufficient
condition, not a proof that the actual high-tail meets it.

The separately registered cycle21 finite actual enclosure
for 1<=n<=16 at tau=10^-80, K=n, T_K<111n+2 and positivity
c=1/2, remains valid as a bound on the entire infinite clock
series at those finite sizes. Its direct order/perturbation
proof was verified in cycle21 and is not silently extrapolated.
This cycle independently exercises the conditional analytic
interface and replays its registered verifier; it does not
duplicate the cycle21 finite full-tail computation. The high-tail
premise over the genuine tower is open, so no registry promotion.

## TRACE1867: counting-staircase equivalence and bare hierarchy

The increasing graph proof integrates dG(u-t) over one period
and therefore identifies the *signed* quantile displacement
distribution with the staircase at any real centering constant.
Quantile lifts have periodic differences u-T_c(u), hence two
independently centred maps can share a uniform u modulo N even
though their labelled lift intervals start at different centres.
The bare clock sawtooth identity follows by summing fractional
parts over one l-clock; actual singleton and eight repeated clocks
all share the phase (1458). Conditional expectation for
nested frequencies 5*41^s gives exact covariance a/(12b).
Independent base-41 digits of {5u} are uniform on 0..40;
coefficients c_j=(1-41^-j)/40 for j<=n, with geometric tail
beyond n. Direct rational summation gives sum c_j^2 <= (n+1)/1600,
digit variance 140 and variance scale 28/5 after multiplication
by eight. Convexity on [-20,20], cosh(20t)<=exp(200t^2), independent
cylinders and absolute geometric tail justify Chernoff for the
whole sum; singleton is bounded by 1/2 and need not be independent.
The explicit difference from the first n independent equal
coefficients is bounded uniformly, giving the actual bare spatial
CLT and (not a statistical law of U_N). The direct integral over
every distinct bare tooth interval at n=1,2,3 exactly matches
the closed variance formula, independently of covariance summation.

Tail sufficiency: enlarge cutoff to max(H,(logN)^3/4), decreasing
tail mass and preserving H log(2+H)=o(logN). On the joint uniform
source two labelled quantile inverse couplings have a doubly
stochastic label coupling. If the output geodesic s>2H, the
direct lift distances a,b satisfy s<=a+b<=2max(a,b), and at least
one exceeds H; the displayed two-term tail bound follows.
A convex combination of permutation couplings ensures one
actual matching with no larger single cost, not a nearest-neighbour
proxy or a simultaneous minimizer for distinct costs.

Necessity: composing a favourable matching with uniform-to-bare
coupling gives uniform-to-X with small long cost. Signed arc
flux J has derivative dt-sum delta_x, including seam and chosen
tie directions; short flux at any point has absolute value
<=4L as source may be only within distance 2L, even if many arcs
overlap. Long flux normalized L1 <=e_N by Fubini. Then |-J-f_X|
is a constant with size <=4L+e_N by zero mean f_X; threshold
excess <=e_N at 8L+e_N. The claimed first-moment tail at
16L+2e_N follows from z 1_{z>2A}<=2(z-A)_+. Fixed p>2 and
gamma<p-1 permit b with gamma/(p-1)<b<1; Markov truncation is
then o(1). Under this criterion TRACE1864's stronger cutoff
result uses *both* bare squared unit-bin occupancy <=9N and
B=8n+1. It does not use the weaker bounded-mean route,
nor prove an actual native tail hypothesis.

Single radius reverse norm estimate: analytic-log branch
imaginary part has the sign of the Poisson-smoothed staircase.
The Poisson density at d(t,0)<=1 has explicit positive lower
bound 2 theta exp(-2theta)/(theta^2+4pi^2): numerator
1-exp(-2theta/N)>=(2theta/N)exp(-2theta/N), denominator
(1-r)^2+2r(1-cos(2pi t/N)) <= (theta^2+4pi^2)/N^2.
The derivative f_r'=sum P_r-1 is >=-1. Integrating across
three adjacent unit bins bounds the middle count by the
difference of neighbouring smoothed values plus 3; normalized
p-average and cyclic summation give (8). Schwartz periodized
bandlimited kernel J has uniformly bounded absolute integral
and first moment. Translating f_X by s crosses at most
ceil(|s|)+2 bins and yields the stated Minkowski bound in terms
of bin Lp norm. The inverse multiplier of exp(theta|xi|)
is used only on the compactly supported smooth cutoff b;
distributional second derivative is a finite measure, so the
periodized inverse transform has uniform L1. This is a real
frequency cutoff inverse, not unrestricted deconvolution.
Combining these proves reverse boundary norm at one fixed
Planck radius, not simply the easy forward convolution bound.
Analytic mean of the fourth power is zero, yielding the
real/imaginary L4 comparison by Holder without a principal
argument assumption.

The exact-prefix nonnative comparator uses d=41^ceil(log_41(2q+1))
so 2q<d, d=O(q), m=N/d integer eventually. The central half-cell
array is simple, internal distance 1/2 in unfolded units, and
the zero-prefix normalization B_k is bounded below by 1/sqrt2
for k<=q, independently of the stronger d>>q condition.
The Gram inverse only needs 2q<d. Its small derivative
variation follows from coefficient radius O(N^-b*) and
q=O(logN); mean-zero shift preserves determinant and
inter-envelope spacing. The coefficient at k=d remains a
fixed positive fraction of N, proving the large log norms
by Fourier coefficient Hölder. These are deliberately
nonnative spectra retaining the original eigenbasis only,
not the original action. Finite n=30,31,32 prefix caps (10)
rechecked by an independent integer-isqrt outward comparison
from TRACE997's true common-seam upper distances and the
certified bare energy interval. Values remain (13.057,13.624),
(9.075,18.421), and [0,207.112); the interval for n32
does not assume positive lower bound. No change to the
already finite cutoff scope.

## TRACE1868: primitive log, matched moments and Clark transfer

Use TRACE1208's actual period trace law and genuine scalar
ground factors with exact rerooting and phase. TRACE1249's
all-clock positive rooted diagonal normalization and
relative exponential transverse error transfer to rooted
ground squares uniformly: for large m invert the relative
1+O(e^-cm) factor; bounded m can be handled with the original
uniform per-step bounds and finite root counts. The imprimitive
root sum is bounded by C times the sum of (.415)^(2(m-d))
over proper divisors d; extend to all 1<=d<=floor(m/2)
to obtain <=(.415)^m/(1-(.415)^2). This proves the
exact primitive square normalization m sum |alpha|^2=1+O(e^-cm)
uniformly. Similarly the entire proper repeat block in ordinary
trace is bounded by C/(1-(.415)^2), with no C raised to the
repetition number. For its analytic log coefficients b_m,
|b_m|<=C/m, giving L2; the square convolution bound
sum_{j=1}^{k-1}1/(j(k-j))=2H_{k-1}/k gives the L4 norm from
a summable squared bound. These are absolutely bounded
norms, not absolute convergence of the entire unsigned
primitive library on the boundary. The transverse primitive
singleton sum has geometric ratio at most
1.0002 sqrt(lambda) .175 <1/2 and converges uniformly.
The exact trace germ and the actual |p_m|<=N bound justify
analytic convergence of F_N on every interior radius after
subtracting these two series; no unproved rearrangement of
the all-period unsigned library is required.

Matched second and fourth moments follow by independent labelled
multiplicity counting, with 2(sum |a|^2)^2 - sum |a|^4 correcting
the duplicate label count. Rename solely this local positive
matched mass to M_{2,N}^{diag}; it must not be confused with
the canonical complete unmarked raw statistic V_N of the
project. Since m sum |alpha|^2=1+O(e^-cm), diagonal mass
at radius exp(-theta/N) is logN+O(1); fourth amplitude
sum is finite by max amplitude decay. Full carrier selects
period sums, not independent primitive labels; unmatched
remainder is signed total minus matched and can cancel.
Weak harmonic-prefix criterion from L2 requires the reverse
radial-to-boundary norm of TRACE1867(7) and TRACE1865(4);
the new prose now states this crucial direction explicitly.
For L4 the growing-tail threshold follows likewise and
Holder gives a weaker gamma<4 sufficient for the L2 route.
Neither target is established for actual unmatched terms.

The constructive rephase keeps each primitive phase multiplier
1 through the original TRACE651 prefix. At subsequent periods,
the known phase-insensitive half-pressure side sum grows
uniformly beyond N+O(1) from q=(1/P+a)logN, and largest side
is negligible. Polygon disk feasibility permits solving the
remaining target trace after already assigned repeats.
This recursively sets all periods and reproduces an exact
finite comparator characteristic polynomial by matching the
analytic germ. Equal-primitive multiplicity-matched data
are preserved to every degree; generic cross-primitive
signed interference and literal fixed physical kick are
not preserved. Both the uniform repeat bound and transverse
deletion are phase-invariant. The nonnative large log norms
therefore give a true information barrier for the preserved
data rather than a native BGS counterexample.

Clark transfer: Jacobi's complementary-minor identity gives
g(z)=sum w/(1-z lambda), w>=0 normalized. Re g>1/2 exactly
because 2Re(1/(1-z lambda))-1=(1-|z|^2)/|1-z lambda|^2.
At every interior radius the analytic g^s has mean 1
and argument in (-s pi/2,s pi/2), yielding bounded L^s
modulus and an exponential upper tail for log|g|.
The negative real log and imaginary log are bounded,
so each fixed finite Lp is uniformly bounded. Log branches
are the analytic zero branches; cyclicity is unnecessary
for this interior identity. Exact deep Krylov determinant
factor and companion small log norm from 1563/1564/1062
transfer to actual physical exterior with C_p+o(1),
not a bound on the exterior itself.

Sparse-lag arithmetic deletion from 1860 controls a positive
mask of rooted shifts with the indicated short bounded polynomial
and nonzero 41-primary image. The same-set relative ground
comparison transfers the exponential bound to ground products;
bounded m can be absorbed into a fixed constant. Restrict to
least-period roots and distinct geometric orbits. Each pair
of geometric primitives has m^2 rooted representatives and
equal scalar under rerooting, so a selected rooted mask costs
C exp(-cm)/m^2 in |G_m|^2. The improved text explicitly states
that only this mask fraction is removed, not an entire
geometric pair merely because one rooted representative
qualifies. The same-geometric positive matched contribution
is kept. The full complementary absolute mass is still
exponential by the half-pressure side lower bound; signed
unitarity constrains the ground sum without proving the
additional average cancellation. No extension to unequal
period four-orbit correlation is claimed.

## Provenance and source hash preservation

The historical recovered consumers contained literal historical
digests that are not equal to their current recovered sources:
- TRACE1865 reference to octave inequality used
  `ae7b30be5b7f8edde46d5c93f4c7f119c26e0b1ce4e34b359137add210e38f5e`.
  Recovered 1864 is `0c644024ad71ee85b7799db3385211e2fa82361f627db191efbef7870a7b12b4`;
  cycle37 edited 1864 is `43933ee49006fc5ecc9ae9bc4e29ef21908d8871ad86ff25dacf4876fb9a5c7d`.
  Actual octave inequality (7) remains sound and was rechecked.
- TRACE1868 credits Clark companion 1869's historical
  `37a88f3d67f5008005cc5d59380a933d61ebeec8ac322d60becf110724d73e6e`;
  recovered source SHA is
  `dbb7a8f02d3d318a40cdcfc00f52f555a5c3754f054024fddec1c9fb508918f8`.
  1868 gives independent proof, so no new logical dependency on
  1869 is required by crediting parallel work. The later TRACE1869
  consumer of 1867 itself contains historical
  `9533a631ef15895b78aa5acd7ea0a5efbea404877cddd582c4ef8ab9d52ebe15`
  rather than recovered 1867's
  `2f3bf5cb559e06d18b11b7076c36de525d99b74a38145402109a5c50e00cd435`;
  report to next reviewer rather than silently rewriting original.
- TRACE1868 cites sparse-lag 1860 historical
  `46547b754dfcce2a042b9bba16abd26f8d9f58814dd99a0698cd8e2eda6496a7`.
  Recovered source SHA is
  `ddd0e30f19d6c540cdcb5b28bac3d5bcc2bec22b1370e4e1c849eabba8403cd8`;
  cycle36 corrected source is
  `4d1e9678d1c038aebd641e2f41a4d8bae48c0c85a71ec1949da7a0d5d3532370`.
  The theorem is valid in its declared scope and 1868's
  mask application has been checked against actual sources.

Original source files are retained as *.old.md, not modified in
place or relabelled as historical matches. New scholarly source
and TeX use stable theorem references instead of printing ambiguous
historical digests in prose; exact provenance here distinguishes
historical and recovered versions. See source-scope-hashes.json
for every registered immediate antecedent available in the baseline,
including exact old/current source and linked verifier/Lean hashes.
No claim that unavailable original local source bytes were recovered.

## Reproducibility and controls

Run `python independent.py` and `python -O independent.py`; the
explicit non-assert checks ran **49,462 exact rational checks** each,
with byte-identical logs (SHA256
`cbd1ef5113c4afb1e2296ec23970816bc0b78b1e19fa82fdcd89fe8c2c3b68fa`).
The independently implemented script uses rational sawtooth
integrals including first absolute tails and ties/seams,
exact Bernoulli pair checks, transformed weighted integration,
periodic inverse distances, exact bare interval integration
through n=3 and independent digit covariance/Hoeffding
normalizations through n=64, two-edge tail and excess
inequalities, integer-square-root native finite prefix
enclosures, ordered pair multiplicity fourth, proper repeat
and harmonic convolution, Gaussian-rational Cauchy Gram
and Clark identities. Five intentional corruptions
(--wrong-center, --wrong-variance, --wrong-marker, --wrong-mass,
--wrong-floor) each fail with explicit ArithmeticError in normal
and optimized modes. Checks are constituent evidence, not
full analytic theorems or native asymptotics.

All four registered verifiers freshly passed in normal interpreter
mode. They explicitly reject optimized mode (assertion-based);
do not misdescribe them as -O passing. The logs distinguish
exact and floating fixtures, not native spectrum simulations.
19 existing named Lean constituent lemmas were read and mapped
(5 in WindingVarianceFinite, 4 in BandlimitedWindingFinite,
6 in CountingStaircaseGuard, 4 in PrimitiveLogMatchedGuard);
their continuum/Fourier/CLT/analytic/native limitations are
explicit. No fresh Lean build in this package.

TeX isolated sections compiled twice with actual compatible
preamble and external label stubs (two referenced existing
section labels). Final PDF 17 pages, 395347 bytes, SHA256
`24d62db706cc899ed110ab3ebb9f86f9ad28c080c80b45d769be00febf25aba0`;
no warning/overfull/underfull/error lines in second compiler
log. All pages rendered and contact sheet inspected. The
old converter's literal asterisk lists are now true itemized
lists in sections 1865 and 1867; `\over` was replaced by
semantic-equivalent standard `\frac` throughout these four
sections. Source hashes in TeX agree with new Markdown,
all existing labels retained, two exact cross-references
added, actual finite high-tail proof from earlier audit
preserved in 1866. Last isolated page has short continuation
naturally filled by next section in full manuscript. Full
manuscript build and integrated registry gates remain root tasks.
