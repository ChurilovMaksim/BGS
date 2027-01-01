# All positive Hadamard intensity powers and exact native joint-gap recovery by a common multi-charge Cayley similarity

**Actual finite structural theorem for higher factorial universality.** Retain the unchanged original $U_N=e^{iN10^{-80}A_N}M_N$, original modular midpoint, zero character. We first prove every positive integer Hadamard power of the actual physical intensity matrix is invertible for every odd $N\ge3$ with $7\nmid N$ and every fixed nonzero real algebraic kick time. We then use the exact TRACE1005 charge independence and TRACE1115 physical cyclicity on $N=41^n$ to build a single common physical diagonal detector for any even number k of original copies, with only N stationary eigenstates at each generic balanced integer clock. Exact generalized Cayley ratios recover **joint** gap phases (not merely each scalar gap marginal) of all ordered k-tuples under a common similarity. These exact eigenvector-free observables yield a complete positive joint factorial criterion for weak Sine₂ if their actual microscopic limits can be proved. They do not prove any such convergence, and the original $J_2$ remains unproved. No random matrix, altered coupling, or extra origin randomness is used in the actual construction.

## 1. Hadamard powers: the new exact many-shore stationary visibility input

Let $U(t)=e^{itA_N}M_N$ for the original model and $M_{xi}(t)=|\psi_i(x)|^2$ for its simple unitary eigensystem at nonzero real algebraic t. The full rank theorem of 2fb0924f constructs at large imaginary time $t=-is$ oblique spectral projectors $\Pi_i(-is)$ whose physical diagonal vectors form a matrix $M_s$ tending to an algebraic matrix $M_\infty$ with reduction $I_N$ in the single FM-008 5-adic valuation (after the fixed physical path/eigenline ordering). Its proof uses the limiting oblique flags reducing to successive coordinate indicators; diagonal similarity leaves these diagonal entries unchanged. In particular for every fixed positive integer p,
\[
        (M_\infty)^{\circ p}\equiv I_N\pmod{\mathfrak m},
\]
so its determinant is a valuation unit and $M_s^{\circ p}$ is invertible for sufficiently large real s. This is stronger than invertibility of $M_s$ alone, which does not generally imply invertibility of its Hadamard powers. The argument works even if $5\mid N$ by the already audited generalized Vandermonde gauge.

We must transfer this witness to literal real algebraic t **without** treating the unknown actual eigenvalues as algebraic coefficients. Let $\chi_t(z)=\det(zI-U(t))$ and $f_{x,t}(z)=\operatorname{adj}(zI-U(t))_{xx}$. Reduce the polynomial $f_{x,t}(z)^p$ modulo monic $\chi_t(z)$ to its remainder $g_{x,t}$ of degree $<N$. All remainder coefficients are polynomial expressions in entries of U(t): monic polynomial reduction requires only multiplication and subtraction. Let $D_p(t)$ be the N×N matrix of coefficients of these remainders in ascending powers z. At simple eigenvalues $\lambda_i(t)$ one has the exact adjugate residue identity
\[
 g_{x,t}(\lambda_i)=f_{x,t}(\lambda_i)^p
          =(\Pi_i(t)_{xx})^p\,\chi_t'(\lambda_i)^p .                \tag{1}
\]
Thus the evaluation matrix factors $D_p(t)$ times the ordinary spectral Vandermonde, and also the entrywise pth power of the diagonal spectral projector matrix times a nonzero diagonal of $\chi_t'(\lambda_i)^p$. At sufficiently large imaginary time the latter is invertible by the preceding p-adic limiting witness and simple spectrum (FM-008 Rouché modulus flags). Hence $\det D_p(t)$ is not identically zero. It is a finite exponential polynomial with algebraic frequencies and coefficients, because every matrix entry of U(t) is a finite sum of $e^{ita_j}$ times algebraic coefficients, and $D_p$ is polynomial in those entries. Group equal frequencies and apply exactly the Lindemann–Weierstrass argument of FM-008 at any fixed nonzero real algebraic t. Therefore $D_p(t)$ is invertible there. With the actual unitary spectral projectors, $\Pi_i(t)_{xx}=M_{xi}(t)$, and (1) gives
\[
              \boxed{\det(M(t)^{\circ p})\ne0\quad\text{for every integer }p\ge1.}       \tag{2}
\]
No quantitative singular-value floor uniform in p or N is asserted, and no positive fractional exponent is covered by this polynomial witness. The result is a genuinely full-rank intensity hierarchy at the unchanged frozen quantization. It extends the exact rank theorem, not an extrapolation from per-column cyclicity.

## 2. Generic balanced charges with exact distinct subset sums

Fix even k=2p≥2. Work on the actual k-fold tensor Hilbert space, with p tensor factors of the original physical one-copy space and p of its complex conjugate; their order is fixed once. Let $u=(u_1,\ldots,u_k)$ be a nonzero integer charge vector of sum zero, with the first type of factors having $u_j>0$, the complex conjugate factors having $u_j<0$. Require that the subset sums of u be pairwise distinct except that the empty and full sets both sum to zero. Such a vector exists with any prescribed balanced order of signs: take k−1 signed powers of a fixed integer base $B\ge4$, with the largest power positive, choosing the remaining counts of signs so there are p positives and p−1 negatives. Assign the last missing negative to be minus the sum of those k−1 entries (strictly negative). Any coincidence of two subset sums, after eliminating that last balancing entry, is a combination of the first powers with coefficients in $\{-2,-1,0,1,2\}$. A nonzero such combination cannot vanish, by strict largest-power dominance since $B\ge4$. Hence coincidence occurs only for identical subsets or full vs empty (if all coefficients before elimination coincide with the last coefficient). Reorder into the fixed physical sign pattern if needed.

Multiply u by a fixed integer $L\ge3$. Then for every $j<k$ the neighboring charge vector $u^{(j)}=u+e_j-e_k$ has the **same sign pattern, sum zero and all proper subset sums distinct**: differences of two subset sums of the unperturbed scaled u are nonzero integer multiples of L, and the change for any two subsets from $e_j-e_k$ is at most 2. Empty/full still sum zero. This finite set of charges is enough to reconstruct every primitive gap to label k. Powers and detector ranks need not vary with N when k is fixed.

For any such u define the unmodified tensor unitary
\[
 W_u=\bigotimes_{u_j>0} U_N^{u_j}\ \otimes\!\bigotimes_{u_j<0} \overline{U_N}^{\,|u_j|},                 \tag{3}
\]
with factors ordered by the prescribed physical sign pattern. Its common tensor eigenbasis over all u has ordered labels $\mathbf i=(i_1,\ldots,i_k)$ and eigenphases $\Lambda_u(\mathbf i)=\prod_j \lambda_{i_j}^{u_j}$. TRACE1005 on the literal tower says a nonconstant integer exponent vector of total sum zero has nonalgebraic phase (in particular never 1). Grouping the charges by equal eigenlabel thus proves that the stationary eigenvalue 1 occurs *precisely* for all-equal tuples: every nonempty proper subset of the k positions has nonzero charge sum. Two non-all-equal tuples have distinct eigenphases: if the phase ratio were 1, each eigenlabel's subset charge sum would be identical by TRACE1005; proper subset-sum uniqueness then identifies exactly the same subsets and hence the same ordered tuple. This also distinguishes every nonstationary phase from 1. No independence or approximation of phases over N is used.

## 3. Exact full common cyclic detector and degree

Use the single fixed original position all-diagonal detector $P_k$ onto $\operatorname{span}\{e_x^{\otimes k}:x=1,\ldots,N\}$ (complex conjugate coordinate basis has the same real coordinate letters). Its rank is N, not $N^{k/2}$. Let $Q_k=I-P_k$. In the shared stationary eigenspace E spanned by the N all-equal tensor eigenoperators, the projection into this detector has coefficient matrix
\[
        (\psi_i(x)^p\,\overline{\psi_i(x)}^{\,p})_{x,i}=M^{\circ p},
\]
invertible by (2). Every nonstationary tensor eigenstate has nonzero overlap with the actual cyclic site vector $e_{x_0}^{\otimes k}$: each factor of its product is nonzero by TRACE1115. Since its phase is simple, the cyclic subspace generated by $P_k$ under any W_u is the **whole** $N^k$-dimensional space. In particular the unmodified exterior $C_u=Q_k W_u Q_k|_{Q_k}$ has strict subunit spectral radius and full matrix-return determinant degree $N^k$. Its exact coherent k'-echo mean clock by the simultaneous matrix Kac theorem is $k' N^{k-1}$ (here k' denotes echo order, not tensor count); this is a finite exact law rather than a statement of the distribution at scale N or at scale $N^{k-1}$.

## 4. Same Cayley similarity for all charges: recover the simultaneous gap spectrum

The crucial difference from independent scalar pencils at unrelated monitors is that both Q_k and the stationary E are **the same** for every chosen generic u. Put $R=I-E$, $X=R|_{Q_k}:Q_k\mathcal H\to R\mathcal H$. Since E has dimension N and $P_k$ sees it injectively, X is invertible, with no claimed conditioning estimate. For every u define directly from its physical exterior $A_u=I_{Q_k}-C_u$ and
\[
                  T_u=-A_u^{-1}A_u^* .                           \tag{4}
\]
As in the exact two-copy Cayley theorem, $A_u=X^*(I-W_u|_R)X$; that original restriction is invertible after subtracting I. Thus all these recovered matrices satisfy
\[
                   T_u=X^{-1}(W_u|_R)^*X                         \tag{5}
\]
under the **same** invertible similarity. Consequently they commute pairwise. Taking the ratio of the two allowed adjacent charge matrices gives
\[
        Z_j=T_u T_{u^{(j)}}^{-1}=X^{-1}(W_{u^{(j)}-u}|_R)X,
        \qquad j=1,\ldots,k-1 .                                 \tag{6}
\]
In the right side $W_{u^{(j)}-u}$ denotes the elementary phase operator with exponent difference $e_j-e_k$ in the same fixed tensor eigenbasis, i.e. product $W_{u^{(j)}}W_u^{-1}$; it need not itself be of generic balanced sign type or have stationary rank N. We do **not** invert its own contact pencil; (6) is the reason for using two well-defined generic charge pencils. The recovered commuting $Z_j$ have simultaneous eigenvalues
\[
             (\lambda_{i_1}/\lambda_{i_k},\ldots,\lambda_{i_{k-1}}/\lambda_{i_k})
\]
over every ordered tuple except the all-equal ones, once per tuple, including actual repeated labels of other types. This is a joint spectral reconstruction from original physical exteriors, not a reconstruction from marginal gap multisets or independent diagonalizations. Let $Z_k=I$. Exact simple one-body spectrum means $i_j=i_l$ iff the simultaneous eigenvalue of $Z_j Z_l^{-1}$ is 1. Thus the product of the spectral projections $I-E_{Z_jZ_l^{-1}}(\{1\})$ over $j<l$ is a finite commuting projection selecting exactly the **distinct-label** joint tuples. Each spectral projection here is computed by polynomial interpolation on the distinct eigenvalues of its diagonalizable finite matrix (or the exact finite Cesàro projection), not a small-gap tolerance. All $Z_j$ are simultaneously similar to commuting unitary matrices, though generally not normal in the physical exterior Hilbert metric.

The full joint eigenmeasure for any desired factorial order r≤k with r≥2 can alternatively be recovered by imposing $i_{r+1}=\cdots=i_k=i_r$ via the same exact equality projections, and distinctness of the first r labels. Every such r-tuple extends uniquely, and the all-equal tuple is never needed. This even-copy extension avoids assuming any odd-Hadamard intensity identity for unbalanced copies.

## 5. A complete family of positive microscopic joint probes, if their actual limits can be evaluated

The preceding exact commuting reconstruction gives the full relative factorial gap measure of any fixed order r≥2 without identifying Floquet eigenvectors. Exclude repeated labels as above, and take the reference label i_r. For each remaining distinct tuple and j<r, let $\vartheta_j\in(-\pi,\pi]$ be the principal argument of $\lambda_{i_j}/\lambda_{i_r}$, and $s_j=(N/\pi)\tan(\vartheta_j/2)$ the **signed** unfolded tangent displacement (with antipodal value infinity). At the literal tower exact algebraic gap distinction excludes antipodal ratio -1 for distinct labels, though the weights also handle it by zero. Define on the compact signed line $\mathcal K=\mathbb R\cup\{\infty\}$ (one-point compactification) the finite positive weighted relative factorial measure
\[
 \nu_{N,r}=\frac1N\sum_{\mathbf i\ \mathrm{distinct}}
        \prod_{j=1}^{r-1}(1+\pi^2 s_j^2)^{-1}\;\delta_{(s_1,\ldots,s_{r-1})}.       \tag{7}
\]
This is a deterministic multiple-gap measure; integration in the single actual common origin will recover ordinary local factorial moments below. Here signed rather than absolute displacements are retained at higher order, because signs and relative orientation can be correlated. The point at infinity identifies both signs of escape; the reference will have no atom there.

For rational b and positive rational a, define the continuous positive scalar test on $\mathcal K$
\[
                R_{a,b}(s)=\frac{1+\pi^2 s^2}{a^2+\pi^2(s-b)^2},\quad R_{a,b}(\infty)=1.    \tag{8}
\]
Take every finite product (including repetitions) of these functions in the r−1 variables, also allowing the empty product. Their integrals against (7) are nonnegative exact spectral traces of rational scalar test functions of the commuting recovered gap matrices (6), with the distinctness projection inserted. One may define these functions directly on eigenvalues via the tangent Cayley coordinate $-i(z-1)/(z+1)$ multiplied by $N/\pi$; no eigenbasis choice is required since finite polynomial interpolation or rational functional calculus defines the same commuting operators. Their positivity is positivity of the real simultaneous spectral weights, not a claim that the physical-coordinate matrix representations are self-adjoint in the standard metric. A common positive similarity metric exists by (5); no numerical conditioning is asserted. In particular this exact family uses the actual same-map spectrum in all factors and no extra sampling of roots or labels.

For Sine₂ the target measure is absolutely continuous on $\mathbb R^{r-1}$ with density
\[
 \prod_{j=1}^{r-1}(1+\pi^2 s_j^2)^{-1}
       \det[\operatorname{sinc}(\pi(s_i-s_j))]_{i,j=1}^r,
       \qquad s_r=0 .                                          \tag{9}
\]
It is finite since the sine kernel matrix is PSD with diagonal one, determinant in [0,1], and the weights integrable. The reference has no atoms at infinity in any coordinate. The real algebra of finite linear combinations of products (8) on $\mathcal K^{r-1}$ contains the constant function and separates points: in a differing coordinate choose b close to one finite value and a sufficiently small; a distinct finite or infinite point distinguishes it. Thus it is uniformly dense in continuous real functions by Stone–Weierstrass. If every positive product integral of (7) converges to that of (9), including the total mass test, compactness of bounded positive measures and uniqueness from this dense algebra give weak convergence on the compactification, with no prior factorial-moment UI hypothesis. Dividing by the strictly positive weight on bounded sets and using the uniform microscopic tangent-to-angle relation there gives convergence of the ordinary distinct-label relative r-point tests against every compactly supported continuous function. Conversely weighted weak convergence gives all these positive probe limits by continuity. The condition is explicitly sufficient, not asserted necessary, for a bare unweighted local law whose factorial moments could escape.

If these conditions are established for every r≥2, then the original common-origin spectra converge weakly to full Sine₂. Here is why the relative measures suffice: integrating the last anchor over the original length-N circle at intensity one and expanding the factorial sum translates the compact local test by that anchor. For a test with bounded support, all relative displacements involved are bounded; outside the corresponding principal displacement box no term contributes when N exceeds twice the support diameter. This exactly turns the relative tuple count normalized by 1/N into the full stationary factorial functional. Thus the recovered relative factorial convergence gives every compact full factorial moment integral to the sine determinant reference. Positivity supplies local first moment tightness; convergence of the next higher factorial moments bounds ordinary higher moments of compact counts and ensures their uniform integrability at each fixed order. The sine determinant bounds by one imply all its local factorial count moments are at most the corresponding powers of interval length, hence its local count moment laws have an everywhere finite exponential moment and are moment-determinate. For finitely many disjoint compact test regions likewise use their total count bound; moments determine the vector. Any weak subsequential limit of the original stationary point processes then has those count distributions (choose interval endpoints of zero target intensity), so equals Sine₂. This is the ordinary factorial-moment method, with only the original common-origin randomness. No separate unproved UI condition on native factorial tests is needed once the full weighted hierarchy converges.

The central obstacle remains the actual evaluation of the joint positive probes at their microscopic scale; even r=2's single-height scalar is unproved (2a0a310d identifies the precise pair Stieltjes criterion). The additional charges introduce no new ensemble, perturbation or dimension averaging. Their purpose is **exact joint spectral observability from the original tensor-contact exteriors**, rather than a purported universal value arising solely from algebraic independence. No rank-surgery stability for arbitrary joint product tests is asserted; the one-pair Hermitian interlacing argument does not automatically pass to simultaneous pencils. These restrictions are essential. This advances the complete higher-order native spectral mechanism structurally, while the actual weak Sine₂ and original J2 remain open.
