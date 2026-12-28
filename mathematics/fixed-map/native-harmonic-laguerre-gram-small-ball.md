# Stable harmonic character decomposition, relative Laguerre moment Gram, and microscopic trace small-ball bounds

**Registry:** BGS-TRACE-1790. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**Candidate new analytic theorem, for independent review.** Retain the actual weak triangular strength β, arithmetic N=41^n, full compatible deck matrix law and the degree-sensitive harmonic rate of `heisenberg-harmonic-commutator-gauge-corridor.md`, final SHA 500fe11039be45daa18c45b0777322fd8dcd9d61781ddf8f4553535729d906d3, or the weaker harmonic kinetic source. The latter is not required separately when the stronger gauge corridor applies. The partial matching row was already shown surjective and used for relative trace norms in `heisenberg-harmonic-relative-trace-moderate-deviations.md`, SHA 3f312d4f664b89136a245f7e271340217647b1d96e0437d048f35151526f9096. Here an exact alternating-component contraction estimate and uniform block Gram bound upgrade that row to a group isomorphism in a stable growing-degree range. This yields degree-weighted Laguerre polynomial expectation bounds, relative polynomial-square Gram, and two-sided small-ball comparison at scale 1/r in **trace squared modulus**, complementing the compatible moderate upper tail. No fixed physical τ, literal pin, local eigenphase law, or exact small-tail ratio claimed.

## 1. Statement

Put s=β², X=Ns, r≥2 integral, and use the exact gauge raw corridor
\[
 X\to\infty,\qquad s r^2 M_N(H_N)\to0,
 \quad H_N=\sqrt N\max(r^2,r(1+n)^2),
\]
with the four-term envelope M_N of the gauge theorem. This implies r=o(N^{1/6}). Assume additionally X/log N→∞ and r→∞ for the vanishing-error/small-ball statements. For every fixed a>0, all clocks m≥aN and compatible h, write V for the actual sampled return endpoint, Z=|Tr V|², q_N=N² e^{-c_a X}, with c_a>0 as in the actual harmonic rate. Let L_d(x)=∑_{j=0}^d(-1)^j binom(d,j)x^j/j! denote ordinary Laguerre polynomials, orthonormal against e^{-x}dx on [0,∞). Then, uniformly all 1≤d≤r,
\[
                   |\mathbb E_{h,m} L_d(Z)|\le C\frac{q_N^d}{d!}.          \tag{1}
\]
For every complex polynomial p of degree at most k, 1≤k≤r/2,
\[
 \boxed{\left|\mathbb E_{h,m}|p(Z)|^2-\int_0^\infty|p(x)|^2e^{-x}dx\right|
       \le C(e^{C' k q_N}-1)\int_0^\infty|p(x)|^2e^{-x}dx .}                \tag{2}
\]
Thus in the orthonormal Laguerre basis to degree k, the positive moment Gram matrix of Z tends to identity in **operator norm uniformly at k≤r/2**, rather than just entrywise moment matching. There is also the weighted-polynomial estimate, for 2k+1≤r,
\[
 \left|\mathbb E Z|p(Z)|^2-\int_0^\infty x|p(x)|^2e^{-x}dx\right|
       \le C k(e^{C' k q_N}-1)\int_0^\infty|p(x)|^2e^{-x}dx .                \tag{3}
\]
This last bound is an absolute error relative to the unweighted polynomial norm, not a weighted relative estimate for arbitrary p.

There exist fixed positive constants c,C, independent of all dimension, h,m,x parameters, such that eventually, uniformly every x≥0,
\[
             \mathbb P_{h,m}(Z\le x)\le C(x+1/r),                          \tag{4}
\]
and uniformly when 48/r≤x≤1,
\[
                   c x\le\mathbb P_{h,m}(Z\le x)\le C x .                   \tag{5}
\]
The lower constant may be small; no claim of ratio→1 or the sharp transition constant at x~1/r. For X=(log N)^2, r=⌊N^γ⌋ for any fixed 0<γ<1/6 meets the hypotheses, giving genuine polynomial small-ball control of actual compatible trace magnitude alongside the already proved moderate-deviation upper tail up to degree r. This is a trace-statistic statement, not an eigenangle level repulsion theorem.

## 2. Exact alternating matching graph and stable group isomorphism

Write H=C^N, K_j=H^{⊗j}⊗bar H^{⊗j}, H_j its harmonic intersection of kernels of all normalized one-Bell contractions as in the audited harmonic source; H_0=K_0 trivial. For fixed r, a partial matching P of r−d disjoint left/right pairs defines the isometric group intertwiner E_P:K_d→K_r inserting Ω=N^-1/2∑_a e_a⊗bar e_a at each pair, in natural ordering of the remaining left and right slots. There are M_{r,d}=binom(r,d)^2(r−d)! such matchings. The row of their restrictions to H_d across all d is surjective, by the already proved induction K_r=H_r+∑_{ij}E_{ij}K_{r−1}. Composed disjoint insertions agree exactly independently of order; every partial matching occurs once in the row. This is the upper multiplicity count of the previous trace theorem. We prove that here the row is *also injective*.

Consider the cross map E_P^* E_Q:K_e→K_d where P size r−d, Q size r−e, and project on harmonic input and output. Draw the bipartite graph on r left and r right sites with one colored edge for every P pair and another color for every Q pair, including parallel edges when they agree. Each vertex has at most one edge of each color; its components are alternating closed cycles (including two parallel edges), alternating paths, and isolated vertices. Equivalently, on product basis indices the paired Bell edges each impose equality of the adjacent labels and contribute coefficient N^-1/2; the remaining labels are the free input indices for Q and free output indices for P. This explicitly determines every matrix entry by summing consistent label assignments over internal vertices. There is no implicit noncommuting chart product in this graph calculation.

- A closed component has no free endpoints, contributes a sum over one unconstrained common label, hence factor N in addition to its edge normalization factors. Its length is even, with equally many edges of each color. A common P=Q edge is a two-parallel-edge cycle contributing N and two factors N^-1/2, i.e. coefficient one.
- A nontrivial path has endpoints unpaired in exactly one of P,Q. These are free output slots (unpaired in P) or free input slots (unpaired in Q). If both endpoints are unpaired in Q, the path imposes an equality between two free input labels, one left one right since path length is odd (starts and finishes with P edges). This is an unnormalized Bell contraction on two input free slots. Its restriction to H_e vanishes, independently of all other disjoint path constraints, by the defining normalized-contraction kernels. If both endpoints are unpaired in P, the adjoint case gives an unnormalized Bell insertion on two free output slots, orthogonal to H_d. Consequently any such same-type-free-endpoint path makes the harmonic cross map zero. These statements hold for entangled input/output by linearity of the disjoint coordinate contraction sums; no product state assumption.
- If a path connects a P-free endpoint to a Q-free endpoint, its length is even (starts with one color and ends with the other), so the endpoints are of the same left/right type and their free labels must agree. Each such path transports one free label, with no free internal index sum. An isolated vertex is simply the identity on the common input/output free label. If every path is of this non-killing type, there must be exactly as many free input as free output labels: d=e. All free maps then form a unitary permutation of the left free slots and separately of the right free slots. Such permutations preserve H_d, since its contraction set contains all left/right pairs.

Therefore if d≠e the harmonic cross map is exactly zero. For d=e, write b=r-d and C(P,Q) for the number of alternating closed cycle components. For the non-killing diagram, the total normalization from both Bell insertions is N^{-b}, while its C(P,Q) internal free sums give N^{C(P,Q)}. Thus the harmonic cross map is exactly N^{-ℓ} times a unitary free-slot permutation restricted to H_d, where
\[
                    \ell=b-C(P,Q) .                                       \tag{6}
\]
For a killing diagram its cross map is zero. When P=Q every cycle is a parallel pair, ℓ=0, map identity. When P≠Q and non-killing, ℓ≥1. This proves both the stated exact normalization and the cross-degree orthogonality.

We now bound uniformly the off-diagonal row sum of the same-degree insertion Gram. Fix P. In a non-killing diagram decompose the b edges of P by components. A closed component with k≥2 P edges contributes deficit k−1 in (6), and changes k P edges, which is at most 2(k−1). A nontrivial path with k≥1 P edges has equally many Q edges, contributes deficit k and changes k P edges. Every common parallel edge contributes zero deficit and no changed edge. Hence the number of changed P pairs is at most 2ℓ. If exactly j P edges change, Q has exactly j new edges (both matchings have cardinality b) and the remaining b−j edges equal P. Choosing removed edges costs at most r^j, choosing new ordered endpoint pairs costs at most r^{2j}; distinctness constraints can only reduce the count. Summing over 1≤j≤2ℓ bounds the number at any deficit ℓ≥1 by
\[
                     (2\ell)r^{6\ell}\le(4r^6)^\ell .                     \tag{7}
\]
This count deliberately overestimates orderings of the new edges, but is sufficient at our exact degree scaling. It is finite and uniform even if some H_d is zero.

Let G_d be the block Gram of the row E_P restricted to H_d over all P of a fixed size. Its diagonal blocks are identity. The off-diagonal blocks have the norm just proved, zero for killing diagrams and N^{-ℓ} otherwise. By (7), the row sum of off-diagonal block norms is bounded by
\[
                     \sum_{\ell\ge1}(4r^6/N)^\ell=o(1) .                   \tag{8}
\]
The column sum is the same bound since the Gram is selfadjoint. The elementary block Schur inequality (apply scalar row/column sum estimate to component norms) gives ||G_d−I||≤this bound, uniformly d. Because r=o(N^{1/6}), eventually 4r^6/N→0 and G_d is positive definite with all eigenvalues near one. Hence the row is injective on the same-degree copies of H_d; by cross-degree orthogonality it is injective on their full direct sum across d. Its already proved surjectivity now gives a group isomorphism. Its polar is a unitary group intertwiner; there is no need to identify the individual irreducible constituents of H_d. In particular for every j≤r (same bounds with j in place of r), the degree-j character identity is exactly
\[
  \operatorname{Tr}_{\mathcal K_j}\rho_j(U)=|\operatorname{Tr}U|^{2j}
                 =\sum_{d=0}^j \binom jd^2(j-d)!\,\chi_{\mathcal H_d}(U).  \tag{9}
\]
Here χ_{H_d} is the trace of the degree-d restricted group action. This exact identity applies to every unitary U, not just Haar. The stable-range proof is self-contained and does not rely on representation-theoretic multiplicity classification. It also reproduces Haar invariant rank j! when positive harmonic levels have no Haar invariants.

## 3. Exact Laguerre characters and native exponential expectation

Using binom(j,d)^2(j-d)!/j!=binom(j,d)/d!, (9) gives for Z=|Tr U|²
\[
          Z^j/j!=\sum_{d=0}^j\binom jd\,\chi_{\mathcal H_d}(U)/d! .           \tag{10}
\]
Binomial inversion yields the exact polynomial identity throughout the stable range
\[
 \frac{\chi_{\mathcal H_d}(U)}{d!}
     =\sum_{j=0}^d(-1)^{d-j}\binom dj Z^j/j!=(-1)^d L_d(Z).                 \tag{11}
\]
The harmonic sector of the actual compatible moment has operator norm ≤C exp[-cβ²d(m−1)], under the already audited gauge theorem. At m≥aN, its ordinary internal trace is the expectation of χ_{H_d}(V). Dimension bound dim H_d≤N^{2d} and (11) thus give (1). In particular L0=1 exactly. This is a different and substantially finer statement than relative raw monomial moments: the expectation decays with the Laguerre degree d even after rescaling its combinatorial coefficients.

For clarity the orthonormality and recurrence needed below follow from the explicit polynomials, without an external normalization convention. Rodrigues formula \(e^{-x}L_d(x)=\frac1{d!}\frac{d^d}{dx^d}(e^{-x}x^d)\) follows by expanding the derivative. Integrating against polynomials of degree less than d by parts d times gives zero (boundary at 0 vanishes from x^d and its first d−1 derivatives, and at infinity from exponential). Integrating against L_d itself gives 1, since its leading coefficient is (-1)^d/d!, last derivative (-1)^d, and ∫_0∞x^d e^-x dx=d! by induction. Hence these L_d are orthonormal. The exact multiplication recurrence, verified by expansion of the same binomial coefficients (or by orthogonality and leading and next coefficients), is
\[
                   x L_j=-(j+1)L_{j+1}+(2j+1)L_j-j L_{j-1},              \tag{12}
\]
with absent j=−1 term at j=0.

## 4. Uniform relative polynomial-square moment Gram

Let ||p||_2 denote ordinary L² against e^-x dx. For a polynomial q of degree ≤b, (12) and triangle inequality on the three orthonormal coefficient shifts give ||xq||_2≤4(b+1)||q||_2. Iterating for deg p≤k gives
\[
                    \|x^j p\|_2\le[4(k+j)]^j\|p\|_2\quad(j\ge1).          \tag{13}
\]
This is not a bound of multiplication by x on the whole Hilbert space; it is a finite polynomial-degree estimate whose degree increases at each step. For complex p use Cauchy-Schwarz to get ∫x^j|p|² e^-x dx≤||x^j p||_2||p||_2. Expand |p|²=∑_{d=0}^{2k} a_d L_d, so a0=||p||². Applying the explicit L_d coefficients and (13), for d≤2k,
\[
 |a_d|\le\|p\|_2^2\sum_{j=0}^d\binom dj[4(k+j)]^j/j!
              \le\|p\|_2^2(C k)^d,\quad k\ge1 .                          \tag{14}
\]
Indeed k+j≤3k here; drop 1/j! and use (1+12k)^d≤(13k)^d. By (1), the expectation of nonconstant terms is bounded by C||p||²∑_{d≥1}(Ckq_N)^d/d!=C||p||²(e^{Ckq_N}−1), which proves (2). The bound is uniform over all polynomials including their N-dependent coefficients and complex values. In an orthonormal Laguerre basis it is precisely a Loewner upper/lower deviation of the actual moment Gram from identity, or equivalently its operator norm error. Since r=o(N^{1/6}) and X/log N→∞, q_N tends to zero faster than any power of N, so the uniform error vanishes.

For the polynomial x|p|² of degree 2k+1, its Laguerre coefficient of d≤2k+1 is bounded instead by Ck||p||²(C'k)^d, using x^{j+1} in (13) and k+j+1≤3k+2≤5k for k≥1. The constant term is exactly ∫x|p|²e^-x; apply (1) to the rest to prove (3). In particular the weighted absolute error is O(k² q_N||p||²) uniformly k≤(r−1)/2 eventually. This may be smaller than a weighted scale 1/k² for polynomials with norm ~1/k, because r³q_N→0. This observation is used explicitly, not an assumed relative weighted Gram estimate.

## 5. Upper small-ball and lower small-ball at scale 1/r

Let K=floor((r−1)/2), which tends to infinity. For 1≤k≤K all estimates (2),(3) apply. The elementary expansion of L_j gives for x≥0, j≤k,
\[
            |L_j(x)|\le e^{kx},\qquad |L_j(x)-1|\le e^{kx}-1 .             \tag{15}
\]
Indeed binom(j,m)x^m/m!≤(jx)^m/(m!)²≤(jx)^m/m! and sum the exponential. The estimates include j=0. Use first the polynomial
\[
                        p_k(x)=\frac1{k+1}\sum_{j=0}^kL_j(x).
\]
It has ||p_k||²=1/(k+1). On 0≤x≤1/(4k), (15) gives p_k(x)>1/2 because e^{1/4}−1<1/2. By (2), eventually uniformly all k,
\[
                  \Pr(Z\le1/(4k))\le\frac{4(1+o(1))}{k+1}.                 \tag{16}
\]
For an arbitrary x≥0, if x≤1/(4K), use k=K and obtain O(1/r). If 1/(4K)<x≤1/8, take k=floor(1/(4x)), satisfying 1≤k≤K and x≤1/(4k), to get O(x), since k+1>1/(4x). If x>1/8, the trivial ≤1≤8x suffices. This proves (4), including x=0 (no assumed exact nonzero trace or absolute continuity of the finite law).

For a lower bound choose the triangular weights
\[
 a_j=1-\frac{j}{k+1},\quad 0\le j\le k,\qquad
 S=\sum_{j=0}^k a_j=\frac{k+2}2,\quad
                  u_k(x)=S^{-1}\sum_{j=0}^k a_j L_j(x).
\]
These are nonnegative weights summing after normalization to one. Exact Exp normalization and (12) give
\[
 \begin{split}
 \|u_k\|_2^2&=\frac{2(2k+3)}{3(k+1)(k+2)}\in[1/(k+1),\,4/(3(k+1))],\\
 \int_0^\infty x u_k(x)^2e^{-x}dx
 &= S^{-2}\sum_{j=0}^k(j+1)|a_j-a_{j+1}|^2
   =\frac{2}{(k+1)(k+2)},\qquad a_{k+1}=0 .
 \end{split}                                                               \tag{17}
\]
The middle Dirichlet form is simply the expansion of the symmetric tridiagonal matrix (12), with diagonal 2j+1 and offdiagonal −(j+1). The triangular weights have each increment 1/(k+1), giving the explicit formula. The two norms provide a polynomial-square **localized at zero** in the required mean-x sense.

By (2), eventually E u_k(Z)^2≥3/[4(k+1)] uniformly k≤K. By (3), the absolute error of the weighted expectation is O(k² q_N/(k+1))=O(k q_N), which is o(1/[(k+1)(k+2)]) since r³q_N→0. Thus eventually
\[
                    \mathbb E Z u_k(Z)^2\le\frac3{(k+1)(k+2)}.              \tag{18}
\]
On Z>R_k=12/(k+2) its contribution to unweighted u_k² expectation is at most R_k^-1 times (18), at most 1/[4(k+1)]. Therefore at least 1/[2(k+1)] of the unweighted polynomial-square expectation lies on Z≤R_k. On this interval kZ≤12 and the positive normalized coefficients of u_k plus (15) imply |u_k(Z)|≤e^{12}. Consequently
\[
                 \Pr(Z\le12/(k+2))\ge\frac{e^{-24}}{2(k+1)} .               \tag{19}
\]
For any 48/r≤x≤1, choose k=ceil(12/x). For all sufficiently large r, 12≤k≤r/4+1≤K and 12/(k+2)≤x. Also k+1≤12/x+2≤14/x, so (19) gives P(Z≤x)≥e^{-24}x/28. Together with (4) and x≥48/r, this proves (5). All multiplicative constants are fixed and uniform in allowed h,m,x. The result gives no particular lower bound below the smaller threshold C/r and does not assert relative convergence of P(Z≤x)/x; finite sampling/density is not inferred.

## 6. Scope and verification targets

The new stable group isomorphism strengthens the earlier surjective row trace bound using a support-local alternating-graph exact normalization and a simple r^6/N Gram estimate; the exponent agrees with the raw gauge corridor but no sharp harmonic representation stable limit is asserted. The native input is the degree-sensitive actual conditional harmonic norm, not a synthetic independent Haar matrix law. The polynomial Gram and small-ball argument uses exact Laguerre characters with ordinary trace measure normalization. Suitable independent finite controls: explicitly realize partial matching insertion matrices and cross diagrams including same-type killing paths and d≠e, check predicted Gram norm and exact character multiplicity for small stable N,r, verify Laguerre binomial inversion and recurrence, polynomial-square coefficient arithmetic and triangular norms, and finite probability controls where available. Lean may certify narrow arithmetic/Laguerre identities, not the full diagram proof, gauge dynamics or asymptotic native law. No literature priority asserted for ordinary Laguerre theory or familiar Bell tensor diagrams.
