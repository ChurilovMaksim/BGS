# Cycle 40 scoped mathematical/editorial audit, 2026-12-29

The numbering jumps from TRACE1872 to TRACE1876 in both actual observed
main aa6ead355603807cc44f44dc7e1a3fb1ab13b1e6 (2046 rows) and the
root's read-only union 118d3481. TRACE1873–1875 are absent *registry IDs*,
not missing claim source files. With the lead reviewer's direction this
audit covers the next four existing rows TRACE1876–1879. All four primary
sources and registered direct proof companions were read. No fatal
scientific defect or state promotion. Source-scope-hashes.json binds
the exact current primary/companion and immediate antecedent sources,
Lean and verifier paths. The main/union differing 1850 source is a
prior comparison, not a new assumption. Cycle38/39 corrected versions
of 1867/1870–1872 were also consulted. No repository writes.

## 1876 — folded support-rank entropy

For fixed-dimensional hyperbolic A, choose equivalent adapted norms on
E_s,E_u with one-step stable contraction and unstable inverse contraction.
The forward Bowen body B_l has volume comparable to exp(-h l): the
two endpoint constraints bound the stable initial component by O(1)
and the unstable terminal component by O(1); the matching inner product
body is entirely within B_l by adapted contraction. Disjoint half-Bowen
body packing in a bounded enlargement gives O(exp(h l)) translated
covers of the fundamental cube. At scale R in that cover each
coordinate at each clock crosses O(1+R) half-integer seams. The finite
affine hyperplane arrangement has polynomially many relatively open
strata of all dimensions; even seam points determine the same half-open
integer floor. Hence unrestricted patterns cost h l plus O(log(2+l)),
and a fixed word constrains all its possible starts to a translate of
B_l via the exact real difference recurrence. Full cyclic words are
injective by invertibility of A^m-I.

Upper: partition folded base time at every projected active interval
boundary and base seam. All individual fold activity flags are constant
on pieces. At rank R omit one eligible fold per independent column,
never more than one selected occurrence of that column; the observed
active runs are bounded by q+r(2q+1), so their entropy cost is hD.
For each local omitted start select a nonzero minor in the active
columns, then adjugate the chosen integer equations on the torus.
The divisor b is nonzero and bounded by fixed M; unknown starts are
confined to at most |b|^d translates of C_M r k B_l obtained by
choosing arbitrary real lifts of known starts in translated Bowen
bodies and dividing modulo bZ^d. Observed words do not themselves
determine their starts. The enlarged radius is O(m), so each remaining
word incurs polynomial cost even at half-integer seams. Fixed r and
q components imply total O((q+1)log(2m)) uncertainty.

Lower: stable radius c rho, unstable initial radius A_u^{-(m-u)}
applied to c rho ball give an honest freely evolving small lift
through the whole complementary window, including its endpoints.
Image by A^m-I has volume >=c rho^d exp(h u); average lattice
counts on translates of the half-body and subtract one lattice point
in a winning translate, yielding this lower order in the full
symmetric convex body while also containing zero. Small lifts
ensure distinct torus points. Sum one packet per disjoint active
component, take rho ~1/((k+1)(q+1)) with fixed sufficiently small
constant; every off-window representative of their sums AND
differences remains strictly centered, hence zero carry. If two
packet sums coincide, on any chosen packet's own active interval
the difference equals the negative sum of all the other differences,
which follow small free real lifts there. On its complement the
chosen difference itself has small free lifts. Hence its cyclic
word is identically zero and that difference vanishes. This proves
injectivity, not a false assertion that arbitrary S_E is a subgroup.

**Concrete new local explanatory control.** At exact native linear
cat L, m=2, x=(3/4,1/4), y=(1/4,3/4), E={edge 0}: each is
periodic and its word respectively ((2,-1),(0,0)) and
((-2,1),(0,0)). Their difference on the torus is (1/2,1/2)
whose half-open centered word is ((-1,0),(-1,0)), so it is not
in S_E. This directly witnesses the seam obstruction, now added
to the source. Independent m=6 finite group at denominator 39200
with two disjoint windows {0,1,2} and {4,5}, rho=1/10, gives
packet family counts 13 and 3, all 39 sums distinct, and all
1,521 ordered differences retain zero at complementary edge 3.
The finite control does not prove the general entropy remainder;
it validates the essential distinction in the lower construction.

To bound image entropy, inactive columns contribute small free
lifts through the whole corresponding folded piece, while all
active-column terms factor through the connected torus image
parametrized by R independent column coordinates: integer
denominator multiplication is surjective, including nonsaturated
column lattices. Cover the R arbitrary parameter starts by Bowen
bodies and the inactive background by a uniformly bounded Bowen
body; output words cost h R l plus poly(m), and the g-cyclic full
word is unique. Largest fibre then subtract one member inside the
chosen small packets, preserving literal support and making the
homogeneous constraint exact. This is a homogeneous entropy
lower, not a uniform affine lower.

Application: P onto G_g because (A^g-I)P=A^m-I and the integer
matrix P is invertible over R. Inclusion (A^j-I)G_m in ker P
and exact kernel cardinality |G_g| give equality, with the latter
additional factor in the actual double-hit count, not included in
folded support (2). Two-calendar union fold width, rather than
only total activity, enters the strict negative exponent condition.
For the specific .44m two-arc support at m=2p odd prime, folded
width .42m+O(1) leaves .96m incidence exponent at the half divisor;
other proper divisors small. Erasing any one endpoint neighborhood
reduces entropy as stated so the many-arc example is genuinely
outside half-window carry support, not necessarily outside every
eligible alignment of the same geometric pair. Lower obstruction
for repeated schedule E=p^-1([0,u)) uses homogeneous (2) to produce
exp[H(g+(2k-1)u)] compatible rooted incidences. Removing zero
offset, same orbit offsets, imprimitive roots, and same geometric
pair costs strictly smaller exponents in the stated threshold
regime; division by at most m^2 yields actual distinct primitive
geometric pairs with two eligible displacement-orbit labels.
Two-sided native pressure bound gives modulus floor; no random
physical phase is substituted. Independent signs on *label choices*
and independent uniform angle furnish existence of adversarial
assignment with grouped l1 >=1/pi of multiple-label absolute
weight. The exact finite sign/axis test reproduces the averaged
selection algebra with a weaker finite-axis bound. Neither proof
asserts a large unmarked pair sum or violates the below-threshold
signed cancellation.

## 1877 — rank-one de-annealing, positive canonical and optional inputs

For cyclic seed, strict interior exterior spectrum follows from
compression norm equality: any unit-circle exterior eigenvector
would be a genuine eigenvector orthogonal to the cyclic seed.
Jacobi complementary-minor identity and determinant lemma yield
p_a=q(1-aB), B=1-1/g, degree-N finite Blaschke, B(0)=0. At the
reciprocal native poles all spectral weights are positive so no
residue cancellation. Boundary argument strictly increases;
physical convention F_N=-beta(-2pi x/N)/(2pi) gives positive
velocity and root levels s mod1. det U_s=a det U makes total
unfolded matched displacement N times lifted phase increment,
even through arbitrary seam. In the proof's transport inequality
we now write |x_j(t)-x_j(s)| rather than derivative-like x'_j-x_j;
one origin T, integrated over one period and periodized copies,
bounds the Laplace test difference by ||f'||_1 times shortest
phase arc, even when f spans several full periods. No independent
origins or assignment of a new coupling.

A fixed large phase error persists on an arc of length at least
min(1,M/ell), giving cubic bound by the phase average squared
error. Stationarity/Jensen reduce this to the full mixed law's
bounded continuous spatial-average squared deviation. Weak
convergence at fixed averaging length and the ergodic mean
theorem as length grows give all moving phases. Tightness from
unit intensity and uniqueness of smooth positive Laplace
functionals yield full weak process convergence. This is not
uniform integrability of the pair statistics. For Sine2, block
determinant Hadamard–Fischer on positive semidefinite I-Q
for disjoint supports gives nonpositive covariance; finite
projections converge trace-norm, and the overlap part contributes
<=2R/L. Difference of variances/means is bounded by the displayed
two Laplace discrepancies. No appeal to phase independence.

The positive powers B^k orthonormal in H2 from inner boundary
modulus and B(0)=0. The log expansion partial sums converge in
H2 by sum k^-2, and the coefficients equal the trace difference
on compact subdisks. Exact full diagonal pi²/6 and two-pin
Euclidean coefficient sum delta(2pi-delta)/2 follow by Bernoulli
Fourier identity; not a finite band equality. A separate
nontrivial rational Blaschke B=z(z-1/4)/(1-z/4) was tested
with exact 56-degree power series and rigorous Cauchy tails:
on |z|=2, |B|<=9, so tail inner products after degree 56
bounded by 9^(j+k)/(3*4^56); all 36 pair Gram identities
fall in these enclosures. This is exact constituent evidence
for the return-power isometry, not a new native spectral model.
Canonical weight sup t sqrt(w)=6 and H2 triangle give 6/sqrt(K)
return truncation; retained returns still require m~N and
the entire exterior ordinary trace.

Exact floor count uses right-continuous endpoint convention,
F_N(T+v)-s floors minus F_N(T+u)-s, including full periods.
Uniform auxiliary phase gives a *single common* fractional
rounding variable independent of T. The union-void identity
consists exactly of avoiding the image arcs on one unit circle;
length >=1 covers the circle, wrapping and overlaps retained.
For weak subsequential limit, expected measure <=Lebesgue by
lower semicontinuity and unit finite intensity, so rational
endpoints almost surely empty. Void probabilities of all
finite rational unions determine joint occupied-bin laws by
inclusion-exclusion. Refining bins yields only the simple
support; compare its Lebesgue intensity with limit intensity
upper to exclude all excess multiplicity. Thus full weak law,
not merely single-separation gaps. Independent rational shared
rounding/arc sweep confirms exact means and void identities
with overlaps, negative positions and multiple turns.

Even comparison 2M clock: polynomial trace cubic gives Fourier
coefficient squares mean 8r^6+72r²(1-r²)^2; by continuity reaches
8/3, yet pin r fixed has value zero for every M. At a=-1,r=1/2
the gap comparison demonstrates differing void probabilities.
Appending a spectator and making port weight epsilon=N^-3 gives
trace-norm projection perturbation and canonical-l2 discrepancy
O(sqrt N epsilon), preserving odd nonnative pin limit. This
is only a counterexample to one annealed scalar implication,
not actual fixed physical kick or ergodic full-law theorem.

Positive canonical companion: Fourier triangle h and explicit
phi=e^{3pi ix}sinc(pi x/4)^2 have integrable phi and phi';
unit-intensity cutoff approximations give convergence in
distribution of X under weak Sine, hence only the lower
second-moment semicontinuity. Sine structure factor equals
one on support of h, giving 8/3. After full-law de-annealing
liminf inf pin energy>=8/3; H2 two-pin norm gives uniform
square-root energy Hölder. If q=min energy and M=max sqrt
energy-sqrt q, an arc of length M²/(2C²) has energy excess
>=M²/4, hence M^4<=8C²(mean-q), now made explicit. One
annealed upper bound plus full law suffices for uniform pin
scalar; no additional count UI assumption. Positive exterior
C3 orthogonality integrates a powers exactly; nonnegative
return truncation tail <=36/K, exterior trace untruncated.
For random ports with common U, fixed near-pin arcs compare
every realization to same U through monotone interpolation.
Stationary submixtures on a fixed positive-mass arc and its
complement converge by extremality of ergodic Sine2 and
tightness, so same argument gives common pin. For arbitrary
phase-dependent ports no all-phase assertion or unconditional
C3 orthogonality; optional clipped-square tests state separate
sufficient variance conditions.

Haar-port appendix: independent mean-one exponential weights
normalize to uniform simplex. Fixed-phase interlacing follows
positive cotangent residues, and after δ sum phases conditional
Jacobian from Cauchy determinant gives listed density; integrating
δ/2pi, determinant correction normalization retained. At
nonidentity phase secular cotangent decreases in a native gap,
S_l sign says perturbed point passed; exact count difference
S_v-S_u in {-1,0,1}, even with several full periods. Same
exponentials at all endpoints, no independent signs. Multiply
each rational scalar characteristic denominator by product
D(lambda) to obtain Q_t, whose divided real part is exactly one;
independent Gaussian-rational tests of this identity and CF
modulus pass. At most 2d polynomial evaluations is for each
t, not one finite universal list for entire CF. Native integer
counts additional. Count-information bridge explicitly remains
conditional on the stronger TRACE1880 entropy input. Rank-one
count difference <=1 transfers fixed-interval squared UI of
full mixture to pin; plus TRACE1880's existing conditional
Fourier normalization and local UI gives pair and canonical
convergence. No native information bound or higher moment
implication established. TRACE1564 is now added as explicit
co-cited direct antecedent to 1877's opening/motion interface
(same actual source as 1563 on the native side). Its ancestor
closure has 621 IDs and no path back to 1877; no state change.

## 1878 — continuous mixed graphs, rational support and entropy smoothing

Linear structural conjugacy gives equivariant continuous G
intertwining every fixed nonzero L^q. Its lift Ay+t+p(y)
has periodic p, and equivariance forces p(L^q y)=L^q p(y)
(after subtracting at zero). Both positive and negative times
bounded imply p=0 by hyperbolicity. Nonzero integer commuting
blocks have full rank because a rational invariant line
would be an irrational eigendirection of L^q; L^q and L
share simple real eigendirections. Fourier maximum at actual
peak orbit a_* gives M<=M^{d_i} with 0<M<1, so sole nonzero
block, which must send a_* into +/- L^T iterate; commuting
and rational basis span imply +/- L^n. Nonzero anchors
detect translations via 7t1=2t1=t2=0. Reflection translation
must be fixed under L itself by full L invariant measure and
trivial stabilizer, not merely L^q; both real and imaginary
parts of native e2 coefficient nonzero rule out the remaining
half-grid reflections. Reusing an input in two output rows
contradicts full output product because graph has zero mass
under independent non-atomic area. This proves arbitrary
continuous product factor classification, not measurable factors.
Balanced projective anchors exclude time shifts; a graph
positive restriction is invariant for common multiple of
iterates, and dominated ergodic full marginals normalize
to original ones. Countably many affine graphs only.
Choi marginal caveat retained: product maximally mixed
same-sign marginal is only for specified unitary Choi class;
fixed-test common clock and winding phase defects imply
invariant limits and support constraints under the stated
limits. Does not force every arbitrary quantum near-mode
close to a graph.

Uniform mixed-tube exclusion: fixed anchor M-M² extremely tiny
but positive; two marginal time-dependent expectations
separate by this amount. On tube one compares logarithmic
classical orbit segment (not long-time quantum approximation),
so discrepancy <=C lambda^T epsilon; at sufficiently small
epsilon at least one one-sided centered average must deviate.
Relative positive Gibbs cylinder bound tensorizes by
(1+C e^-cg)^k on synchronized rectangular atoms then sums.
Choose cylinder radius l~log(kR) and gap g~log k to make
approximation and relative product errors below fixed Delta
margin; Hölder over P interlaced classes contributes Pth
roots with no spurious prefactor P, Markov gives exponent
-c T/P. Deterministic offset phases at each date do not
affect bounded-observable MGF. Finite exact grid coupling
is performed for either marginal separately, with native
Holder h and kR small; large kR regime bound automatic by
probability<=1. Finite family count union bound explicit;
no supremum over unrestricted translations inside event.

Rational affine companion uses two actual external-to-row
proof sources already in proof_dependencies:
physical_three_clock_hybrid_resonances.md §1 strict entropy
increase under adding independent nonsingular centralizer
image to invariant non-Haar law (Bernoulli generator equality
would force independence and translate invariance), and
rational_correspondence_rigidity_20261202.md §§1–2 actual
projected-law equality classification via connected finite
cover and trivial native stabilizer. They were read directly,
not inferred from weighted physical subgroup suppression.
Non-atomicity and Poincare recurrence exclude rational circles
with distinct iterated directions; full product rules out
all proper rational affine marginal subspaces. Positive
minimal dimension 2k coset must be periodic by recurrence,
intersection components otherwise smaller dimension and
zero mass. Its tangent is rational invertible graph;
clear denominators and use strict independent-addition
entropy to exclude mixed row, then exact finite-cover
measure equality forces integral time powers. Thus genuine
graph not hidden finite correspondence. Anchored finite
charge support restricts periodic atom fibers; full product
marginal laws force their sum shift to stabilize mu^*k,
whose three anchor coefficients detect zero translation.
Residual after removing countable graph exceptions is invariant
and still has full normalized factors. A positive
2k+1 coset would be periodic; rational invariant tangent
is module over irreducible quadratic minimal polynomial
of L^q, hence even dimension, contradiction. Only k=2
therefore excludes all proper rational cosets inside the
6-dimensional sum torus. No Hausdorff dimension assertion.

Entropy smoothing companion: last unstable eigenvalue term
dominates all previous digit terms when d<lambda^r-1,
so only zero Fourier word survives Haar integral product
normalization, including negative eigenvalues. Standard
separated Bowen balls with fixed small radius injectively
lift to stable strip/unstable shrinking width, Haar volume
c_eta exp(-(n-1)rH); disjoint partition upper and maximal
cover lower prove pressure rH. Variational inequality
before Jensen smoothing, normalized positive polynomial
of degree d, gives exact entropy cost r delta. Approximate
log of continuous density by epsilon shift for entropy
supremum. Degree-one cosine chord bound and exact
I''>=1 yield all-frequency coefficient bound; native
d=4,r=1 allowed but degree 5 has exact relation from
(x+1)(x²-6x+1), strictly positive kernel example gives
2049/2048 Haar integral. Independent exact exhaustive
6,561 degree-four words and 625 degree-five support
choices verify this distinction. Low-deficit band-energy
test polynomial w gives expectation 2S, Haar square 2S,
nonzero-frequency error <=4dBS by Cauchy of coefficient
l1; log lower bound on |w|<=2dB then yields (5) under
6dB<1. Sharp linear leading constant from equilibrium
pressure Taylor is standard fixed-potential mixing
Anosov input; actual pressure-jet error via Cauchy
derivative and analytic tau disk gives pressure-only
M<98.32 tau, not a numerical improvement over the exact
peak and no maximizing orbit claim. Independent-copy
Fourier product M^D and scaled bump coefficient l1
uniform in rho give logarithmic-copy weak shrinking
aperture, not total variation; each fixed D untranslated
signed sum remains ergodic invariant non-Haar and hence
singular to Haar. All relevant native Fourier/pressure,
Gibbs, and rational finite-cover direct proof locators
already present in 1878 proof_dependencies; no additional
dependency promotion.

## 1879 — actual factorial W6 lattice and shrinking slit

Physical ordinary trace expansion at all periods uses
geometric primitive labels with exact repeats and winding.
From actual uniform rooted diagonal and ground-relative
error, primitive sum d sum|alpha|²=1+O(e^-cd) by deleting
imprimitive repeats using exact ground powers and q<1.
TRACE1237 §1 really invokes all-period TRACE1229 §6
principal-charge doubled-phase exponent including O(d/N);
primitive restriction allowed and N large absorbs rate.
This gives identical-sign d sum beta²<=C N rho^d, and
absolute bound <=C, not a half-density singleton estimate.
A common primitive divisor in r signed factors contributes
absolute C_r d^(r-1)q^(M-2d); for r>=3 or two distinct
times M>=3d, hence exponentially summable q^(M/3)
times polynomial. Two equal-time proper divisor contributions
small; opposite-sign full diagonal m+exp, identical-sign
min(1,N rho^m). Mobius inversion of label injectivity then
isolates partial equal-time opposite-sign pairings on
macroscopic clocks, with full signed singleton p_m and
exponentially small error. Independent finite integer
label-partition inversion checks general injective products,
not W6 random amplitudes.

At fixed positive a,N even supertiny, absolute repeat
mass per time O(1) by geometric proper divisor sum.
The decaying h_m implies absolute reorder of repeats;
signed primitive-only time singleton sum equals full trace
minus them, dominated using actual unitarity. Therefore
period-ordered sum of linear factors gives exact t·X,
with no unsigned full primitive singleton sum assumed.
Individual primitive v factor bounded by C L(t)d|alpha|/N
and sup <=C L(t)/N; cubic sum by square mass and q^d
bounded independent of a. Fixed positive a makes square
sum finite, so genus-one compensated product normally
converges entire in complex t after linear sum. Equal
clock pair expansion absolutely justified by same square
mass and regulator before removing h<=1 in error bound.
Off-diagonal/unequal clock exponential sum and opposite
sign diagonal yield deterministic reference Gram Sigma
(not physical count covariance); same-sign O(log²N)
sum via min(1,N rho^m) yields regulator-uniform remainder.
For L(t)<=cN, all factors inside log disk; remainder
relative/exponential, not uniform absolute raw product
bound and not automatically o(1) at box edge.

Exact two-radius kernel Q_s=2P_s-P_2s numerator factors
2 sinh(s)(cosh(s)-1)(cosh(s)+1+cos phi)>0.
For a<=N both denominators quadratic and numerator O(s³)
yield unfolded density C a³/(a²+y²)^2, first moment O(a),
tail cubic; integrating min(2,w*endpoint error) gives
a min(w,w^(1/3)) by split at a w^(1/3). Telescope over
N levels and intervals after common-origin normalization
cancels N exactly, including maximal multiplicity.
Reciprocal integer phases sharp count e^(ivC)=1, so
deterministic ratio is exp(-iv L) with correct Wick
normalization and separate exp(error)-1. Growing integer
harmonics require both aK^(1/3)→0 and K log N/N→0.
No fixed-window off-lattice characteristic function.
Endpoint Gram reference kernel weighted logarithms
4,-4,1; signs telescope common log N even for coalesced
endpoints, clipping ratio logs uniformly as a→0 with
no lower relation to N. Thin slit positive smoothed count
expectation exactly ell, Re t<=0 ensures |e^(tc)-1|<=|t|c
and reference product-normalized convergence in L1.
For Sigma=(H(0)-H(ell))/pi², tiny regulator expansions
give G(ell/a) on any ratio and O((a+ell)/N) finite-size
error. Large ratio constant 81pi/32 from
4log pi−4log(2pi/3)+log(pi/2); this is product
normalization not full off-lattice count law. Weighted
oriented endpoint jumps also permit noninteger periodic
directions when phase step constant; clustered endpoints
remove hull error bounded by hull length, preserving
same common origin. No boundary a=0 product, no Re t>0
moment claim, and no full native count distribution.

## Reproducibility and exact provenance

Independent exact verifier normal and -O outputs byte-identical:
**47,428** checks, six explicit corruptions (--wrong-fold,
--wrong-floor, --wrong-mean, --wrong-lacunary, --wrong-kernel,
--wrong-wick) each fail in both modes. Tests cover finite group
support, quotient kernel/image, multicolumn folded rank rotations,
the explicit nontrivial actual seam witness and packet injection,
ordered multi-label sign assignment average, common-floor and
union-arc exact integration, nontrivial Blaschke powers with
rigorous rational coefficient-tail bounds, Gaussian-rational
Haar-port endpoint CF, counterexample mean polynomial, centralizer
and reflection-anchor arithmetic, lacunary zero words, exact
positive two-radius factor, log multiplier and factorial partition
algebra. All are finite constituents, not full analytic proofs.

All six registered verifiers freshly pass in normal mode,
including the previously skipped optional actual N=41 native
high-precision replay. That optional script builds the literal
Hermitian nearest-neighbour A_N, metaplectic M_N and U_N from
fixed_map_path_model.md at tau=1e-80 and decimal precision 112.
Observed max kick entry 6.218631871e-80, unitarity residual
2.598852441e-113, radial eigen residual 2.858737686e-112,
trace consistency residual 1.337149705e-110; smoothing
CDF-vs-Fourier discrepancy 6.128e-14. Macroscopic double-precision
common-origin quadrature cubic-tail ratios at a=.06,.015,.003
and k=1,8,64 range .163182 to .280496. The eigensystem/trace
calculations are high precision NUMERICAL, not rigorous interval
enclosures; the subsequent quadrature does not resolve the tiny
phase splitting and does not calculate physical W6 monodromies.
Fresh log SHA e9f6c397cb1cecd290ad159aba962e0fe45864180db76e56fa4a0c8ef39a3fe4.
No asymptotic claim from these data. Existing 27 finite named
Lean declarations in 5 linked modules have limited scope;
no new Lean compilation by this package.

Historical 1876 checkpoint grothendieck-fourth-wave-20261227,
commit ba19276defaa1093ffb058aea023e4ba9e35f4fb, named three
record/checkpoints paths; these are historical locators not
active current checkout paths. Old source and exact path strings
preserved in source-scope-hashes.json and 1876.old.md. Current
proof references identify stable TRACE1870, TRACE1872 and
the current many-arc companion, without claiming the prior
unavailable checkpoint bytes were recovered. The actual
new 1876 seam example is independent and reproducible.
Existing dependencies and companions (notably 1880 forward
direct reference in 1877) were checked as proved conditional
theorems within scope; no new unproved native premise
is silently promoted.

## TeX / integration

Nine source patches (four primary, five immediate companions),
one TeX patch and explicit TRACE1564 direct-dependency patch
apply cleanly to current read-only union. Source hashes in TeX
are updated, all existing labels preserved. Removed stale
“candidate/proposed/fourth baton” wording without changing
mathematical status, historical source locator display, and
legacy literal math escaped overflow in 1877/haar. Final
isolated 26-page PDF, 428480 bytes, SHA256
64ea4efe22d76dafd5930d28ce1b3182f56e9a0a3e80c5b72229352e964f5074.
Two passes, second zero warnings, overfull/underfull boxes or
errors. Rendered all 26 pages and inspected contact sheet.
Full manuscript build, claim verification inventory/contract
hashes, source/proof dependency evidence and mandatory exact-head
CI are separate root actions. Never overwrite prior seals.
