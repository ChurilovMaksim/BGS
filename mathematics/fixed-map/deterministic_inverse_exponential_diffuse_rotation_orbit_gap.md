# Diffuse-limit rigidity of deterministic inverse-exponential spectral weights and a finite critical-chaos separation

**Registry:** BGS-TRACE-2069. Scoped mathematical and finite verification; integrated exact-head checks remain required.

**BGS-TRACE-2069 candidate.** This is an unconditional theorem about normalized inverse-exponential weights on any deterministic triangular array of circle locations. Its native application is to the *unchanged* simple Floquet spectrum and the actual reciprocal secular derivative weights from TRACE-2068. It forbids transferring the macroscopic reversed CUE/critical-GMC law to that spectrum by randomizing only a cyclic vector and a common origin, regardless of the unknown native entropy. It is not a disproof of microscopic BGS.

For each index \(n\), let \(p_i>0\), \(1\le i\le d_n\), be deterministic with \(\sum_i p_i=1\), and let \(z_i\in\mathbb S^1\) be deterministic (distinctness is not necessary for the general theorem). Define
\[
 H_n=\sum_i p_i\log(1/p_i),\qquad
 S_n=\sum_i p_i/E_i,\qquad
 \sigma_n=S_n^{-1}\sum_i(p_i/E_i)\delta_{z_i},
\]
where the \(E_i\) are independent rate-one exponentials within each array. Cross-array independence is unnecessary. Let \(\xi_n\) have the uniform circle distribution and be independent of the weights; write \(\widetilde\sigma_n=(z\mapsto \xi_n z)_*\sigma_n\). The unrotated version means \(\xi_n=1\). All topologies on probability measures are weak.

## 1. Diffuse limits must have deterministic shape

**Theorem.** Every subsequential distributional limit \(\mathcal L\) of \(\widetilde\sigma_n\) which is almost surely non-atomic is the law of \(R_\xi\nu\), the common uniform rotation of one deterministic non-atomic probability measure \(\nu\). For the unrotated version it is a point mass at \(\nu\). Along the convergent subsequence necessarily \(H_n\to\infty\).

In the complementary bounded-entropy regime, every distributional limit along a subsequence with \(H_n\le C<\infty\) has at least one atom almost surely (not merely with positive probability). In particular no non-atomic random law with a genuinely random rotation-invariant shape can be such a subsequential limit.

### Bounded entropy: uniform denominator tightness and a surviving atom

Put \(Y_i=1/E_i\). For \(t>0\),
\[
 \mathbb P(Y_i>t)=1-e^{-1/t}\le 1/t .
\]
For \(T\ge1\) direct integration gives
\[
 \left|\mathbb E[Y_i\mathbf 1_{Y_i\le T}]-\log T\right|\le 2,
 \qquad
 \mathbb E[Y_i^2\mathbf 1_{Y_i\le T}]\le T .
 \tag{1}
\]
Indeed, the integrals are respectively \(\int_{1/T}^{\infty} e^{-u}\,du/u\) and \(\int_{1/T}^{\infty} e^{-u}\,du/u^2\). For the first split at 1, use \(1-e^{-u}\le u\) below 1 and the bound \(\int_1^\infty e^{-u}\,du<1\) above it. For the second drop \(e^{-u}\le1\).

For every \(L\ge1\) truncate at \(Y_i\le L/p_i\). The union probability of any truncation is at most \(1/L\). On its complement \(S_n\) equals the truncated sum, whose expectation is at most \(H_n+\log L+2\). Thus Markov's inequality at the same threshold \(L\) gives the uniform bound
\[
 \mathbb P(S_n>L)\le \frac{H_n+\log L+3}{L}.
 \tag{2}
\]
In particular \(S_n\) is tight when \(H_n\le C\). If \(i_*\) achieves \(\max_i p_i\), then
\[
 H_n\ge \log(1/p_{i_*}),\qquad p_{i_*}\ge e^{-H_n}\ge e^{-C}.
\]
On \(S_n\le L\) and \(E_{i_*}\le K\) the (possibly rotated) measure has an atom of mass at least \(e^{-C}/(LK)\). No independence of these two events is asserted. The union bound, (2) and the exponential tail yield
\[
 \mathbb P\!\left(\max_z\widetilde\sigma_n\{z\}
                 \ge e^{-C}/(LK)\right)
 \ge 1-\frac{C+\log L+3}{L}-e^{-K}.
 \tag{3}
\]
The same bound holds without rotation. Repeated locations can only increase the atom mass.

For each \(\delta>0\), the set \(F_\delta=\{\mu:\sup_z\mu\{z\}\ge\delta\}\) is weakly closed in the space of probability measures on the compact circle. To see it, if \(\mu_j\Rightarrow\mu\) and \(\mu_j\in F_\delta\), select an atom \(x_j\) of mass at least \(\delta\). Such an atom exists: positive atom masses summing to at most one have their positive supremum attained. Pass to \(x_j\to x\) along a subsequence. Every closed neighborhood of \(x\) of positive radius contains \(x_j\) eventually; Portmanteau gives its \(\mu\)-mass at least \(\delta\). Shrinking the neighborhoods gives \(\mu\{x\}\ge\delta\). This proves closedness.

Given any \(\epsilon>0\), choose finite \(L,K\) large enough for the right side of (3) to exceed \(1-\epsilon\). Portmanteau for probability laws on the measure space shows that every limit law along \(H_n\le C\) assigns at least \(1-\epsilon\) to \(F_{e^{-C}/(LK)}\). The event of some positive atom is \(\bigcup_{q\ge1}F_{1/q}\); since the estimate holds for every \(\epsilon\), the limit has an atom almost surely. Therefore if a convergent subsequence has an almost surely non-atomic limit, its entropies must tend to infinity: otherwise it contains a bounded-entropy further subsequence with the same limit and the just-proved contradiction.

### Divergent entropy: diffuse shape is not randomized

For \(H=H_n\ge1\), use the adaptive truncation \(T_i=H/p_i\). The probability of any truncation is at most \(1/H\). For deterministic complex tests \(|b_i|\le1\), use the truncated sums
\[
 S^0=\sum_i p_iY_i\mathbf1_{Y_i\le T_i},\qquad
 R^0=\sum_i p_ib_iY_i\mathbf1_{Y_i\le T_i},\qquad
 a=H^{-1}\sum_i p_i b_i\log(1/p_i).
\]
By (1) their normalized means differ from \(1,a\) by at most \((\log H+2)/H\). Independence and the second bound in (1) give
\[
 \operatorname{Var}(S^0)\le H,\qquad
 \mathbb E|R^0-\mathbb E R^0|^2\le H .
 \tag{4}
\]
Here \(\sum_i p_i^2 T_i=H\) and all cross-covariances vanish. Thus, whenever \(H_n\to\infty\), on dividing by \(H_n\), Chebyshev and the union-truncation bound imply
\[
 S_n/H_n\to1,\qquad
 H_n^{-1}\sum_i p_i b_i/E_i-a\to0
 \quad\text{in probability}.
\]
Taking their quotient shows that \(\sigma_n(b)-a\to0\) in probability, uniformly over deterministic tests of sup norm at most one in the sense that the probability bounds do not depend on the test or array. This is the entropy argument of TRACE-2068 included for self-containedness.

Define the deterministic probability measure
\[
 \nu_n=H_n^{-1}\sum_i p_i\log(1/p_i)\,\delta_{z_i}.
\]
Compactness of the circle probability-measure space provides a further subsequence with \(\nu_n\Rightarrow\nu\). Applying the preceding estimates to any finite list of trigonometric monomials gives \(\sigma_n\Rightarrow\nu\) in probability in the weak metric. Explicitly one may use the sum of their moment distances weighted by \(2^{-|k|}\), truncating to finitely many indices and then bounding its deterministic tail; Fourier moments determine the measure by trigonometric polynomial density. Rotations multiply the \(k\)-th moment by \(\xi_n^k\), so the same metric distance between \(\widetilde\sigma_n\) and \(R_{\xi_n}\nu\) tends to zero in probability. The latter has the same law at each \(n\). Hence the original limit law is exactly the law of \(R_\xi\nu\). If it is almost surely non-atomic then \(\nu\) is non-atomic. This proves the theorem, with no hypothesis on the native spectral trace prefix or on the decay of the largest deterministic weight.

## 2. A fixed finite-observable separation

For the unrotated or rotated measure \(\mu\) put \(m_j=\int z^j\,d\mu\), \(X=|m_1|^2\), and, for an integer \(r\ge2\),
\[
 B_r(\mu)=\iint \frac1{r^2}\left|\sum_{j=0}^{r-1}(z\bar w)^j\right|^2
                      d\mu(z)d\mu(w)
 =\frac{r+2\sum_{j=1}^{r-1}(r-j)|m_j|^2}{r^2}.
 \tag{5}
\]
Both \(X,X^2,B_r\) are bounded continuous rotation-invariant tests. The nonnegative integrand in (5) equals one on the diagonal, so \(B_r(\mu)\ge(\sup_z\mu\{z\})^2\). It is bounded by one and tends to zero off the diagonal as \(r\to\infty\). Hence \(B_r(\mu)\to0\) for every non-atomic \(\mu\).

**Finite-observable version.** Fix any reference law \(\mathcal L_*\) of circle probability measures which is almost surely non-atomic and satisfies \(\operatorname{Var}_{\mathcal L_*} X=v>0\). There exist one finite integer \(r\) and \(c>0\), depending only on the reference law, such that for every finite deterministic array as above,
\[
 \max_{f\in\{X,X^2,B_r\}}
 \left|\mathbb E f(\widetilde\sigma_n)-\mathbb E_{\mathcal L_*}f\right|
 \ge c .
 \tag{6}
\]
This is a fixed finite collection of moments, uniform over the array size and its deterministic weights.

For the proof use the uniform large-\(H\) concentration from (4). Since \(|m_1|\le1\), \(|a|\le1\), the random variable \(X\) differs from \(|a|^2\) by a bounded amount and the difference tends to zero in probability uniformly as \(H\to\infty\). One explicit bound for sufficiently large \(H\) is
\[
 \mathbb E(X-|a|^2)^2\le 72H^{-1/2}+H^{-1}.
 \tag{7}
\]
Indeed take \(t=H^{-1/4}\le1/2\), and ensure \((\log H+2)/H\le t/2\). The probability that either truncated normalized sum differs from its target \(1\) or \(a\) by more than \(t\) is at most \(8H^{-1/2}\) by (4). Together with \(1/H\) for truncation this bounds the exceptional probability. Else the quotient differs from \(a\) by at most \(2t/(1-t)\le4t\); its squared modulus differs from \(|a|^2\) by at most \(8t\), and on the exceptional event the difference is at most one. This proves (7). Its probability and second moment bounds are unaffected by any common rotation, since \(X\) is invariant.

Choose \(H_0\ge1\) sufficiently large that the right side of (7) is less than \(v/2\) for all \(H\ge H_0\), with the preceding bias and \(t\) requirements. Then for \(H\ge H_0\), \(\operatorname{Var}X<v/2\). Since \(0\le X\le1\), the difference between the two laws' variances is at most
\[
 |\mathbb E X^2-\mathbb E_*X^2|+2|\mathbb E X-\mathbb E_*X|.
\]
Consequently at least one of the first two differences in (6) is at least \(v/6\).

For \(H\le H_0\) choose a fixed \(L\) with \((H_0+\log L+3)/L\le1/4\) and take \(K=2\). Set \(\delta=e^{-H_0}/(2L)>0\). Equation (3) gives an atom of mass at least \(\delta\) with probability at least \(1/2\) (since \(e^{-2}<1/4\)). It follows that \(\mathbb E B_r\ge\delta^2/2\) for *every* \(r\). On the reference law, dominated convergence and its almost sure non-atomicity yield \(\mathbb E_* B_r\to0\); fix \(r\) with reference expectation less than \(\delta^2/4\). Then (6) follows with \(c=\min(v/6,\delta^2/4)\). These constants can be extremely small, and no numerical value of the reference-dependent \(r\) is needed for the theorem. This proof uses neither externally imported GMC properties nor convergence of all coefficient orders as a hypothesis.

## 3. Application to the literal native spectrum and the critical CUE reverse law

Take \(U_N=e^{iN\tau A_N}M_N\) at the literal \(\tau=10^{-80}\). At simple dimensions (FM-008 for \(7\nmid N\), including \(N=41^\ell\)) let \(P_N(z)=\det(zI-U_N)\), and let \(z_i\) be its actual roots. The original cyclic-vector spectral measure with auxiliary Haar-vector weights \(w_i=E_i/\sum_j E_j\) has exactly the same support. By TRACE-2068 the measure obtained by finite Verblunsky mirror reversal has weights proportional to \((w_i |P_N'(z_i)|^2)^{-1}\). Thus the theorem applies *exactly* with \(p_i=|P_N'(z_i)|^{-2}/\sum_j|P_N'(z_j)|^{-2}\). Multiplication of all roots by the permitted common origin changes each derivative's modulus by no factor; it simply rotates this dual probability measure. No randomization of the native eigenvalue spacings, coupling or eigenbasis has entered.

For comparison only, use Chhaibi and Najnudel, *On the circle, Gaussian Multiplicative Chaos and Beta Ensembles match exactly*, JEMS published version, arXiv:1904.00578v3 (20 February 2025), doi:10.4171/JEMS/1700. Their section 1.2, equations (1.1.2), (1.1.5), describes the reversed circular beta coefficients and random measures built from independent coefficients. Theorem 2.1 identifies their limiting measure up to positive normalization with the corresponding GMC; Corollary 2.4 (p. 9 of the preprint) explicitly says \(\mu^2\) is non-atomic, and Corollary 2.5 (p. 10), together with (1.1.2) at \(\beta=2,j=0\), identifies its first normalized Fourier coefficient (up to conjugation convention) with \(\alpha_0\), whose squared modulus is uniform on \((0,1)\). Hence the normalized critical-GMC (reversed CUE) reference law satisfies precisely the two assumptions of section 2, with \(\mathbb E_*X=1/2\), \(\mathbb E_*X^2=1/3\), \(v=1/12\). The external theorem is used only for this reference identification, not the general inverse-weight theorem or its finite-observable gap.

It follows that, along the actual native simple tower, the full reversed probability measure cannot converge in law to normalized critical GMC, even on a subsequence and even when the reciprocal derivative entropy is completely unknown. Moreover (6) on a fixed finite list of its Fourier moments rules out convergence to the corresponding Haar-CUE reversed coefficient law in *every* fixed terminal window simultaneously: sufficiently many fixed initial dual Verblunsky coefficients determine the moments through degree \(r-1\) by finite monic orthogonality/recursion. The finite moment-to-coefficient correspondence is continuous in the interior of the coefficient disks, where the reference's first finitely many coefficients lie almost surely. Thus convergence in law of the first \(r-1\) mirror coefficients to the reference would imply convergence of all three bounded moment observables in (6), contradicting that bound. The mirror coefficients here are the phase-adjusted reversed nonterminal original coefficients of TRACE-2068 (with the exact determinant phase), not merely their radial marginals without phase information.

The actual first Fourier coefficient of the reversed measure need not concentrate if the native entropy stays bounded; the unavoidable alternative then is atomicity of any subsequential limit. No claim is made which entropy regime the literal native spectrum occupies. In particular this theorem neither proves any native lower or upper reciprocal derivative entropy estimate nor estimates the signed primitive force sum, the canonical \(V_N\), or the microscopic Sine2 law. Macroscopic reversed-CUE/GMC is a strictly different target involving reciprocal secular derivatives and auxiliary weights. One can have microscopic local universality without macroscopic random moment moduli. This theorem rejects the specific transfer of the full CUE reverse-GMC construction via only a random cyclic vector plus common origin; it does not assert impossibility of other deterministic or coarsened CMV approaches to BGS.
