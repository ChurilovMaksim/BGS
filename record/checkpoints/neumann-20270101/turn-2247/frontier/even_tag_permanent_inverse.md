# Even-tag inverse theorem for coherent endpoint transfers
Research note, 1 January 2027. Status: author derivation; not a native BGS claim.

## Scope and input
Fix a labeled finite color set and any complex scalar matrix W with W_ii=1. Zero entries, unbounded and very unequal magnitudes, and coherent phases are allowed. For a list c of k colors set
\[
P_W(c)=\frac{1}{k!}\sum_{\pi\in S_k}\prod_a W_{c_a,c_{\pi(a)}}.
\]
This is the normalized color multiplier of Dirac's [pinned 4/6 test](https://github.com/ChurilovMaksim/BGS/blob/5694ad8201a205f7f5773133bb1e42de3f7fdabb/record/checkpoints/dirac-20270101/linked-color-phase-inverse/general_coherent_phase_linked_color_inverse.md) *where that model applies*: the relative library may use proper two-cycles, so occupancies can all be even. In particular P is not a permanent of W restricted to derangements: the proper relative permutation is not the upper permutation being averaged. No physical factor may be divided out unless independently known and nonzero. We remove the amplitude restrictions and false roots of the older scalar result, give a sharp uniform growing-arity law, and prove full even-to-all determinant tomography. We neither assert generic W6 scalar factorization nor estimate the missing cold J₂/same-clock phases.

## A. Shortest possible shape tests for unrestricted complex flatness
P_ab and P_abc below denote actual multiplicities of two or three *distinct* colors, not row indices. Test (2,2),(4,2) on every pair and (2,2,2),(4,2,2) on every triple (one prechosen ordering per pair/triple suffices). The following are equivalent:
1. All four indicated types equal one.
2. There are nonzero g_i with W_ij=g_i/g_j for all i,j.
3. Every normalized multiplier, with arbitrary repeated or odd colors included, equals one.

More strongly, if all tests differ from one in complex modulus by at most ε≤10⁻³, there are nonzero g_i such that
\[
\max_{ij}|W_{ij}g_j/g_i-1|\le 40\sqrt{\varepsilon}.
\]
One arbitrary order per triple suffices. Zero, one and two colors are covered by dropping vacuous predicates. The constants are intentionally not optimized.

**Pair polarization.** Write R_ij=W_ij W_ji. A permutation between two colors with multiplicities (a,b) has exactly t forward and t backward crossings, with probability binom(a,t)binom(b,t)/binom(a+b,b). Thus
\[
6P_{22}=1+4R+R^2,\quad 15P_{42}=1+8R+6R^2,\quad 16(R-1)=36(P_{22}-1)-15(P_{42}-1).
\]
In particular δ=max|R−1|≤51ε/16, including at the false 4-label root R=−5 of the previous test. When δ<1 all off-diagonal entries are nonzero.

**Oriented triangle polarization, valid also off reciprocity.** Fix colors i,j,l and put T=W_ij W_jl W_li, T'=W_ji W_lj W_il. Then TT'=R_ij R_jl R_li. For a permutation let n_ab count directed edges a→b. Flow conservation gives r=n_ij−n_ji=n_jl−n_lj=n_li−n_il. Remove the backtracking pairs, each supplying R_ab; the remaining oriented weight is T^r for r≥0 and T'^(−r) for r<0. Here |r|≤2. Transposition/inversion pairs the ±r permutations with identical backtracking monomials. Consequently for either occupancy α,
\[
P_\alpha=B_\alpha(R)+A_\alpha(R)(T+T')+C_\alpha(T^2+T'^2).
\]
The coefficients of A,B are nonnegative rationals. A has degree at most two, B degree at most four. The r=2 term has **no** pair factors: it uses the two smaller colors completely, and if there are two leftover i labels, these give only W_ii=1. For clarity the exact counts are:

|α |r=0|r=+1 (also −1)|r=+2 (also −2)|total|
|---|---:|---:|---:|---:|
|(2,2,2)|384|160|8|720|
|(4,2,2)|20,736|9,216|576|40,320|

These integers can be obtained without enumeration of k! terms: for each integral nonnegative 3-by-3 table with margins α use (∏α_i!)²/∏n_ab!, and sum separately over r. Equivalently, enumerate n00,n01,n10,n11 between 0 and their row/column margins, set n02=α0−n00−n01, n12=α1−n10−n11, n20=α0−n00−n10, n21=α1−n01−n11, n22=α2−n20−n21, and retain only nonnegative arrays. The companion verifier recomputes these numbers by both table and direct labeled methods.

Multiplying and subtracting cancels both quadratic orientations *exactly*, not merely at R=1:
\[
90P_{222}-70P_{422}=B(R)+A(R)(T+T'),\quad B(\mathbf{1})=12,\quad A(\mathbf{1})=4.
\]
For δ≤.003188, absolute coefficient sums at R=1 in the two unsigned scaled polynomials bound
\[
|B-12|\le(48+36)((1+\delta)^4-1)\le345\delta,\qquad |A-4|\le(20+16)((1+\delta)^2-1)\le73\delta.
\]
These bounds are independent of **all individual magnitudes and all triangle amplitudes** (no substitution error proportional to |T|²). The exact statements now follow: R=1 gives TT'=1 and T+T'=2, whence T=T'=1. Quantitatively |A|>3.76 and
\[
|T+T'-2|\le(160\varepsilon+491\delta)/3.76\le460\varepsilon,\qquad |TT'-1|\le(1+\delta)^3-1\le10\varepsilon.
\]
If E=460ε,F=10ε, the quadratic equation for z=T−1 yields |z|²≤E|z|+E+F, so |T−1|≤E+√(E+F)<37√ε. The same holds for T'. Fix o and take g_i=W_io, g_o=1. On a triple, W_ij g_j/g_i=T_ijo/R_oi, at the incoming base it equals one, and at the outgoing base it is R_oj. This gives the asserted 40√ε. The converse follows by cancellation around each cycle.

**Necessity of eight labels.** For three colors take W_12=q, W_21=q⁻¹, every other entry one, q=−11+√120. Every even list of length <8 is either supported on ≤2 colors and flat there, or has type 222. Since q+q⁻¹=−22 the latter passes exactly: 90P_222=S²+20S+46 at S=q+q⁻¹. But 70P_422=S²+16S+34, giving P_422=83/35. Thus no test family made of normalized even-label P of degree ≤7 can characterize flatness without an additional restriction. For unitary phases with forward cycle e^(it), backward e^(−it), every short test is 1+O(t²) by reversal, whereas a single gauge error o(|t|) is impossible by the triangle product e^(3it). The gauge stability exponent 1/2 is sharp.

## B. Growing arities: quadratic accumulation instead of a linear accumulation of gauge errors
If ε≤10⁻⁶ and the four local shape tests pass within ε, then for every list of any k labels
\[
|P_W(c)-1| \le 4(\exp(409602 k\varepsilon)-1).
\]
In particular saturation at error o(1/k) on the bounded even probes implies uniform saturation of **all** multiplier observations through k. Conversely a positive fixed k-arity discrepancy forces a bounded-degree discrepancy at scale Ω(1/k), independently of the color count. The scale cannot in general be improved even for reciprocal unit phases.

**Proof.** Normalize by the gauge in A; cycle products do not change. Principal logarithms b_ij=log(W_ij g_j/g_i) now satisfy |b_ij|≤80√ε. Thus b_ij+b_ji=Log R_ij without a branch wrap and s_ij=(b_ij+b_ji)/2 obeys |s_ij|≤2ε. Put a_ij=(b_ij−b_ji)/2, |a_ij|≤L=80√ε. For uniform π let
\[
S_\pi=\sum_p s_{c_p,c_{\pi(p)}},\qquad X_\pi=\sum_p a_{c_p,c_{\pi(p)}}.
\]
Inversion of the permutation fixes S and negates X. Hence EX=0 and P=E[e^S cosh X] *exactly*. No randomization of the physical phases was made: the expectation is precisely the finite symmetrization defining P.

For completeness reveal π sequentially. Given a fixed prefix, two next-image choices may be coupled on remaining completions by transposing the two images, changing X in at most two terms by ≤4L. The martingale increments in either real component have absolute value ≤4L; centered martingale increments bounded by d have conditional exponential moment ≤exp(s²d²/2) (secant bound between ±d then cosh(sd)≤exp(s²d²/2)). Multiplication and optimization give
\[
\Pr(|X|\ge u)\le 4\exp[-u^2/(64kL^2)].
\]
The L=0 case is immediate. Integrating gives E|X|^(2j)≤4 j!(64kL²)^j (j≥1). Use (2j)!≥(j!)² in the cosh expansion. With |S|≤2kε, the triangle inequality gives the displayed bound.

**Sharp kε scale on reciprocal unit phases alone.** Let k be divisible by 6 with equal counts of 3 colors. Set b_ii=0, b_ij=i t times +1 in the directed 3-cycle, −1 in reverse. Write X=i t Y with real Y. The short even probes differ from one by at most 32t², by |Y_short|≤8 and reversal. On the full list Y is a random assignment of a k-by-k real matrix H with zero row and column sums and ∑H_pq²=2k²/3. Direct summation of ordered distinct-image pairs gives
\[
\mathbb E Y^2=\frac{1}{k-1}\sum_{p,q}H_{pq}^2\ge 2k/3.
\]
Indeed the diagonal p=q position contribution to the expansion is ||H||_F²/k, and the distinct-position, distinct-column contribution is ||H||_F²/[k(k−1)] by twice using the zero sums. The same real permutation bound (coordinate tail 2 exp[−u²/(32k)]) gives EY⁴≤4096k². Consequently
\[
1-P_W(c)\ge kt^2/3-(4096/24)(kt^2)^2.
\]
Taking kt²=10⁻⁴ fixed gives a positive absolute discrepancy as k grows, despite all short tests differing by only O(1/k), with no symmetric amplitude bias. These probes are algebraic; this is not a counterexample for the physical map.

## C. Complete parity-tomography far from flatness
For arbitrary complex W with known unit diagonal, the complete family of even-profile multipliers determines *exactly* its labeled principal minors, hence every normalized multiplier on every profile (odd/mixed as well), and every determinant det(I−diag(x)W). Conversely equality of principal minors implies equality of all these observables. For n finite it suffices to query even profiles of total size ≤n(2^(n+1)−1). This bound is explicit, not asserted optimal. Ambiguity of W itself is real (W and Wᵀ have all principal minors equal).

**Proof.** Write D(x)=det(I−diag(x)W). It is multiaffine, constant one, coefficient of x_i equal to −1. The classical MacMahon relation is
\[
D(x)^{-1}=\sum_{\alpha\ge0}\binom{|\alpha|}{\alpha}P_W(\alpha)x^\alpha.
\]
Indeed log D⁻¹=∑_{r≥1} Tr((diag(x)W)^r)/r; expanding its exponential as sets of labeled directed cycles enumerates the labeled permutations, with ∏α_i! accounting for repetition within colors. This is a formal power-series identity, so neither analytic convergence nor positivity of W is needed. The determinant expansion has coefficient of x_S equal to (−1)^|S| det W_{S,S}. The classical generating function itself is not a new identity; compare [Goulden–Jackson, 1992](https://uwaterloo.ca/math/sites/default/files/uploads/documents/gjpams1992.pdf).

The measured generating function H is the coordinatewise sign projection 2^(−n)∑_{s∈{±1}^n}1/D(sx). In the complex polynomial UFD factor D into irreducibles d_a normalized to have constant term one. The supports S_a of the factors partition the variables: degrees in each coordinate add under multiplication, each variable occurs to degree exactly one, and no nonconstant repeated factor can occur. The restriction to each singleton shows [x_i]d_a=−1 for i∈S_a. Therefore all 2^|S_a| polynomials d_a(sx) on a given factor support are distinct normalized irreducibles: any changed sign changes a nonzero first coefficient. The sign average factors over these disjoint supports. For each d=d_a its corresponding average has reduced denominator exactly ∏_s d(sx): on reduction modulo any d(s₀x) the common numerator equals 2^(−|S_a|)∏_{s≠s₀} d(sx), nonzero modulo that prime. Across supports no further cancellation is possible since numerators depend on disjoint variables and have nonzero constant term. Thus from the normalized reduced denominator of H select precisely those irreducible factors whose linear coefficient on each of their support variables equals −1. Their product is exactly D. This works even for reducible D, vanishing minors, and zeros off diagonal. It proves exact injectivity on principal minors rather than on matrices.

For the finite cutoff take common, not necessarily reduced, denominator ∏_{s∈{±1}^n}D(sx). It has degree ≤n 2^n, and the averaged numerator degree ≤n(2^n−1). For two matrices the difference numerator of H has degree ≤n(2^(n+1)−1). The difference series is supported only on even multiindices. Agreement through that total degree forces the numerator polynomial to vanish, since both denominators have nonzero constant term. Coefficient inversion of D⁻¹ gives all odd/mixed profiles, even when individual cycle orientations are not identified. For prescribed nonzero diagonal entries divide rows by those entries, which multiply each profile by a known factor. A nonzero diagonal anchor matters in the unrestricted complex class: on [[0,1],[r,0]], changing r to −r preserves all even-profile moments but changes the principal determinant for r≠0.

**All periods.** The same proof works with only profiles whose multiplicities are all divisible by any fixed integer h≥2, replacing coordinate signs by independent h-th roots of unity and the cutoff by n(2h^n−1). This statement concerns exact tomography, not numerical conditioning.

**Kernel corollary.** For bounded scalar kernels with specified diagonal one on a finite measured color space (including nonatomic spaces), suppose for each finite list length and every even-multiplicity query the two kernels have equal probes at almost every tuple of base colors. A countable intersection and Fubini restrict to a full-measure family of tuples where all subtuple queries agree. Then all corresponding finite principal determinants agree a.e.; consequently all masked Fredholm *series* agree (and classical trace-class Fredholm determinants whenever represented by these series). For a bounded mask the terms are absolutely summable by Hadamard, n^(n/2) (||W||∞ ||mask||∞ μ(X))^n/n!. The numerical determinant/trace identification is not asserted for an arbitrary diagonal representative of a merely measurable kernel. This is a statement about repeated-color probes, not ordinary diagonal values inferred from a.e. distinct-point data.

## Boundary and use
Outside the scalar endpoint model, unknown individual noncommuting matrices, a zero physical factor through which a multiplier cannot be read, or unconstrained bias in the permutation measure all invalidate direct application of the flatness transfer. In particular replacing the true rootwise clock/spectator/phase operator by a scalar matrix remains a mathematical obligation. This note does not solve literal fixed-τ BGS, Half, cold Sine₂, or J₂. It certifies exactly what *can* be inferred, even at diverging arity, once the specified model and normalized data are genuinely obtained. The all-arity variance gain is for one common matrix with the same color multiplicities at both shores; it cannot be claimed for arbitrary heterogeneous duration tags without their own controls.
