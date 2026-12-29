# Cycle 39 scoped mathematical/editorial audit, 2026-12-29

Reviewed TRACE1869–1872 on the root's read-only union snapshot (commit
118d3481; exact source/antecedent SHA256 entries in source-scope-hashes.json),
including TRACE1871's p7, p20, p21 companion constants and TRACE1872's
many-arc quotient companion. This is a source-level scoped review of
existing results; **no native asymptotic promotion**, new Lean compilation,
or C0 amendment. No new fatal proof-breaking defect found. All usual
exact-head integration and gates remain required. Five source patches
and one TeX patch apply against the same union; preserve prior source
seals. The four states stay proved in precisely their prior scope.

## 1869

The finite Jacobi complementary-minor ratio is analytic nonzero on the
open disk; unitary scalar resolvents have real part >1/2, convex weighted
sum with total weight one, analytic g^s in its half-plane for 0<s<1.
Angular mean equals g(0)^s=1, real-part lower factor cos(s*pi/2)
and bounded negative real log/imaginary log give all fixed finite p>=1
uniform interior-radius norms. Parseval of the zero-constant analytic
log gives coefficient-square <=pi^2/2 via its imaginary part; monotone
convergence is valid for weighted nonnegative squares. This bound is
not claimed optimal, nor a bound on either separate series. The Hilbert
triangle conversions use m<=K-1 on the strict prefix and
sup m exp(-theta m/N)=N/(e theta), with N the original dimension.
An exterior is contractive and need not have unitary counting staircase:
the first inequality concerns trace S2, interpreted as winding variance
only on the unitary side. Clarified that point and corrected the
ambiguous “boundary norms on interior radii” language.

The actual deep residual seed gives exact block triangular determinant
factorization with companion whose log sup norm is o(1) on |z|<=2.
Hence its coefficient L2 correction and all fixed interior-radius log
norms are o(1); no uniform claim for arbitrary rank-k compression.
TRACE1867's reverse boundary-to-Planck comparison can then combine
with the unitary log norm; the exterior itself is not endowed with
the boundary staircase. Clark twists leave the compression unchanged
because left multiplication acts identically on e-perp upon compression.
Cyclicity gives simple Clark roots; nonnegative discriminant deficit is
Hadamard. The radial discriminant inequality and common-exterior norm
comparison give (5), with C_theta=|log theta|+3theta/2 and two errors
pi/sqrt(2e theta). A small mean deficit suffices only for regularized
energies, not the raw boundary discriminant. The actual mean expression
from 1563 uses the difference of positive pole energy and label entropy;
neither separately bounded by this transfer.

The nonnative comparator preserves exact native normalized short
ordinary traces and determinant; the uniform-weight seed Gram and
residual companion are thereby identical over the allowed aperture, but
a large mesoscopic coefficient forces large regularized energy, hence
large Clark mean by (5). The finite clustered zero-prefix example
with constant multiplicity has O(N) prefix and huge mean deficit:
for nonidentity twists interlacing provides k-1 roots in each tiny arc;
at a=1 there is no strict interlacing with itself, but actual clustered
pin roots directly give a tiny gap. This was corrected explicitly.
A single squared gap <=exp(-2N^3), all other chords <=2, gives
deficit >=2N^3-O(N^2), consistent uniformly across the phase circle.
No implication that the original native physical kick has such a gap.

## 1870

All torus seam curves are primitive normals; determinant with dates
j,j' equals determinant at the difference because det L=1, with
bound C lambda^|j-j'|. Summing weighted pair counts gives O(lambda^h),
including transverse intersections and all-dimensional strata.
Each connected stratum fixes continuous centered coordinates with
the stipulated half-open seam; integer carries constant. Multiple
intersections only reduce total counts. Periodic affine recurrence
injects full digit words into points via L^m-I invertible. Fixed
zero union counted by even transition choices, not a new physical
clock origin; active arcs have C^q lambda^K possibilities, no
alphabet reduction. Matching periodic lower via strip width O(1)
in the stable coordinate and lambda^K in unstable; irrational
slope candidates hit a fixed positive interval with bounded gaps
by compactness. Sparse-word upper polynomial at x=1/240 gives
(4/3)240^(1/4)<lambda; subtract to retain true high-carry directions.

The total integer jump cutoff is not an elementary jump cutoff.
With sigma=19, Euler-number upper 11/4 (distinguished from
active fraction e), exact weighted Dyson upper and .17N floor
give exp(-3.225N) for large N. Stable past and unstable future
separately bound z_s,z_u; four end trims give a_j near origin.
Rational sqrt2 brackets verify aperture .207 and .037, centered
uniqueness, and strict no-deck remainder <.95N. Only nonaliased
lifted total-jump entries are pruned; full admitted blocks use
ordinary norm <=1+delta, not an absolute entrywise estimate.
The original p4 weights give same-type ratio sum and cross-type
sum, total slack 1/983040 below 1/120 before tiny far and cutoff
terms. Exact common-cut Parseval incurs sqrt(s) multiplicity,
before individual direction zero-block projection. At each nonempty
clock m>=log(2N)loglog(3N), so all polynomial N and endpoint weights
are subexponential in m; eH-(1-e)log120 strictly negative for
e<e*, and extraction exponent remains negative through 5N.
Alternative fixed rho/log schedule absorbs at most 8rho in exponent.
The proper/same-orbit root count O(m lambda^(m/2)) per direction
and true pressure modulus require the stricter e<1/2-eta*/H;
ground replacement error from uniform true diagonal is exponential.
Positive mass in chosen one-block family lower uses Holder
potential difference on active dates and summable two-end
geometric decay through blank, with O(m/N^2) uniformly bounded;
it is before signed root summation. No control of dense
distributed complement.

## 1871

The actual symbol is obtained from Laurent convolution of
(1-cos14piq)(1+cos2piq), with the fixed translated phase
e^{i alpha}=(-3+4i)/5; exact 32 Fourier terms and the stated
seven grouped moments recomputed independently. Weighted
generator moment D<8.23e18 follows using rational upper
2pi<44/7, e<2.719 and sqrt2<1.415; the rising-factorial
Dyson majorant with each jump increasing d by at most 9
gives (3), t=D tau, 9t tiny. Cut and projection monotonicity
clarified only in lifted integer entry sums, not folded
finite complex sums. Admitted full block pairs determined by
existence of a near edge, not an entry mask applied to a
unitary block. Near row and column Schur ratios use
same-type geometric shifts and forward-cross sum.
For each disallowed edge r'<121x and x>r/20. Same-type
ratio uses actual stable contraction or unstable reverse
geometry, forward cross ratio <=1; reverse cross obeys
x>=4sqrt2 r and r'<1.031x. Split at k'-k=2,3:
first case ratio base <=8x^2, second base <=9x^2 by
r' and r dyadic bounds and 9*.23925^2>1/2.
The different residual exponential factors are essential:
exact six rational Schur expressions verified; same-type
diagonal and cross-type offdiagonal block maxima combine
without double-counting. Final weighted norm <1e-13,
condition number (8R)^46. All three older p7/p20/p21
alternative proofs are separate companion routes and their
registered exact controls passed; no extra registry claims.

For the common rectangular cut the p23 clean factor is
10^(-13(m-K-8q)), endpoint cost (8R)^(46q), unchanged
global sqrt-support Parseval tail. Both strict exponent
inequalities checked, including full .94 through 3.8N and
binary .975 through 5N. Pre-Heisenberg cutoff permits
epsilon<13log10/(13log10+H), not boundary equality.
The binary primitive bound and full-alphabet primitive
ground mask remain separate entropy requirements.
No claim that high contraction controls nonclean returns,
whole geometric pairs, or the unmonitored trace target.

## 1872 and multi-arc companion

For distinct least-period-m geometric pairs simultaneous
rotation on rooted representatives is free, giving m
relative alignments with m roots each. Offset period may
be a proper divisor: use its whole displacement orbit
label, not divide by its own period. Equation (3) converts
rooted correlation into multiplicity r_O. Assign each
geometric pair to exactly one eligible displacement orbit,
coefficient one, and absolute excess (r-1)_+ bounds the
difference. Two different eligible alignments share a
first root (m choices), differ by unique j (1<=j<m), and
give (L^j-I)y=b-a. Exact common fixed subgroup is G_g,
g=gcd(j,m), so at most |G_g| possible y; no independence
or new marked cancellation assumption. The double-hit
absolute count yields (5), with primitive restrictions
dropped only in a count upper. Naive many-arc threshold
is e<(1-1/P)/2-eta*/H; the separate companion supersedes
this for many arcs, not an inconsistency with the ledger.

One active arc: fixed coset reduction v_m mod (L^g-I)Z^2
is necessary for b-a in image. Fixed-start zero strip
has v_s O(1), v_u O(lambda^K); within one quotient coset
differences (L^g-I)n have n_s O(1), n_u O(lambda^(K-g)),
hence O(1+lambda^(K-g)) by fixed-radius ball covering.
Rotations cost at most m, optional negative factor two.
Gives T<=Cm|S|(1+lambda^(K-g)), excess exponent
H[K+max(K,m/2)-m]+3e10tau*m plus logarithmic costs,
strictly negative below near-half for all clocks.

Many-arc sharper companion: fix an exact zero certificate
and quotient coset, choose one reference b0; trim two
edges each end (discard shorter), both lifts at safe vertices
bounded lambda^-2 and difference <1/2, so difference digits
zero on common safe edges without reflection/seam mistakes.
Complement E<=K+4q, at most q intervals. Quotient equality
gives sum_{t=0}^{k-1}L^{tg}d=0 on torus after cancelling
L^g-I over reals. Divide into k blocks and omit one
with >=|E|/k unknown edges, chosen solely from fixed certificate.
Remaining k-1 consecutive blocks encompass <=(1-1/k)|E|
unknown edges in at most q+1 pieces; exact seam-language
bound counts observed word. The affine recurrence through
each tg (including terminal t=k-1) gives p_tg=L^{tg}p0+w_t.
The torus relation forces integer sum of p_tg with
component size <=k/2; positive eigenvalues of
sum L^{tg} imply one p0 per observed word and integer sum,
at most (k+1)^2. Thus each coset has
exp(o(m))lambda^{(1-1/k)K} eligible offsets, uniformly k.
Multiplying by kernel lambda^(m/k) yields exponent
H[(2-1/k)e+1/k-1]+3e10tau+o(1), largest at smallest k>=P.
Threshold (P-1)/(2P-1)-eta*/H is strict: near 1/3 all,
2/5 odd and near half primes. No arbitrary individual
geometric-pair marks permitted; only single chosen orbit
label per pair. Positive absolute selected mass uses input
one-block bound divided by m and subtracts excess, preserving
large contrast. Corrected source reference to TRACE1868 §§1,5
(rather than nonexistent §6), and explicitly pointed to
the stronger companion.

## Historical source digests

Historical references were not replaced by unverified assertions
that the old bytes were recovered. Exact current source SHA and
the previous recovered copies are separately documented:
- 1869 quotes historical 9533a631ef15895b78aa5acd7ea0a5efbea404877cddd582c4ef8ab9d52ebe15
  for TRACE1867; recovered 2f3bf5cb559e06d18b11b7076c36de525d99b74a38145402109a5c50e00cd435,
  cycle38 verified revision 13a030ee71013b77ad4c26292c0d9e8829dad498ef0616e31836663cd3f52225.
- 1870/1871 reference historical 8fc814a7e62cff4f2c9f85135afc09a803e22995153043ed04ab20bcfcb7e840
  for TRACE1863; recovered 76cf624ab773b4bba82b3c9f48c61d6e9eccd4308b3cfdb24df2ca6ef9d19c89,
  cycle37 revision 51668f04873b94bfa314cc177f0b7b9c649394c4abd74711eeba3ff8abce0b3a.
- 1871/1872 quote historical c2ff2ceb9cce551e4d2d891ad322237ad58cf07bbbfc2e02825c758a63668fc2
  for TRACE1870; observed c02990dc30bf247b79cf03a99558210c57983818f6ff3e58e4f376724bb5bf04.
- 1872 companion quotes historical fbf1fd15869f2c6ec4b2addc381ffbf6a7b14eec6573dd34358b73735e401246
  for 1872 main source; observed d4929f42411c8523cf38fc6981cc34b2301e136ee2026830bb2e370552e8f06e.
Stable claim references now replace visible historical digests, while
old sources and receipt retain exact provenance. All corresponding
mathematics read against currently available sources. No proof
dependency added or removed; 1872 many-arc is an existing companion
linked in evidence, not a new claim.

## Replays

Independent.py ran 155,236 exact finite rational/arithmetic checks
normal and optimized, logs identical SHA256
77fc5ef98a013aa31f609cb8301f4770cd1a3f5ef1544608b355c697dc771d0f.
Five negative flags (--wrong-clock, --wrong-aperture, --wrong-symbol,
--wrong-quotient, --wrong-alignment) each fail with explicit
ArithmeticError in both modes. Independent rational matrices enumerate
8,104 periodic points at periods m=2..5, 38,880 integer digit checks,
9,256 exact reduction/time-drop identities and 41,167 pair incidence
checks without actual quantum phase simulation; separate exact norm,
aperture, entropy and Clark constituent arithmetic. All seven
registered verifiers passed in normal mode. Existing 50 finite
Lean declarations across seven linked modules counted/read for scope,
not fresh compilation; none means full analytic proof. No arbitrary
native phase or BGS conclusion in these checks.


## Final TeX and integration checks

The isolated excerpt of all four primary sections, the three clean
alternates and the many-arc companion compiled twice. Standard
TeX binomial and displayed long formulas eliminate legacy box and
amsmath warnings without changing mathematics. Final 22-page PDF,
435664 bytes, SHA256
29bda913a9e90ea44485eab8ac41f00537d793a60274726f634f0e3b78007ca1.
Second pass: zero warnings, overfull/underfull boxes or errors.
All 22 pages rendered; contact sheet visually inspected. The existing
section breaks and unchanged companion text remain in order. Source
patches plus TeX checked against the root's exact union. The historical
sources, original seals and evidence untouched. Root must synchronize
the four changed claim source hashes plus companion evidence
and regenerated manuscript/registry before full exact-head gates.
