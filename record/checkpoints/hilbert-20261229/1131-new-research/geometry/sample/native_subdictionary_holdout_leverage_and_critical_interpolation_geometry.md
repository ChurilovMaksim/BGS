# The critical self-target shortcut disappears under adaptive coherent holdout

Use the genuine iid native pulse features \(X_i=F(Y_i)\), \(\|X_i\|=\sqrt L\), of the critical covariance theorem (4998c91dd91fd510b2a388a5eaf216af29cfc66b765393f8864c6e1d47af6675). Fix \(M/L\to\alpha>1\), \(\rho_N=L/M\to\rho\in(0,1)\). A target in that theorem is predetermined: reusing a test word already in the training sample changes its cost. Here the difference is resolved simultaneously for arbitrary sparse coherent combinations and deletion sets *chosen after seeing every word*, without introducing fictitious continuous pulses.

Let \(S=XX^T/M\) for the matrix of columns \(X_i\), and \(H=X^T S^{-1}X/M\) on the full-rank event. For **every** fixed \(\epsilon>0\),
\[
 \max_i|H_{ii}-\rho_N|=O_{\mathbb P}(N^{-1+\epsilon}),\qquad
 \max_{i\ne j}|H_{ij}|=O_{\mathbb P}(N^\epsilon/\sqrt L).             \tag{1}
\]
Full rank has probability tending to one. In statistics \(H_{ii}\) is the individual leverage score: the total is **exactly** \(L\). The first estimate is uniform over all words, not just an average.

Fix a deterministic unit vector \(v_N\) in the real feature space, e.g. \(F(U^\ell)/\sqrt L\) for the physical short prefix, and any \(k\le\sqrt L\,N^{-\delta}\) with fixed \(\delta>0\). Delete any set \(J\) of sampled words, and select any further retained set \(T\) disjoint from \(J\), \(|J|+|T|\le k\). For any real \(a,c_j\) put \(z=a\sqrt L\,v_N+\sum_{j\in J\cup T}c_jX_j\). With the natural empirical normalization by \(M-|J|\) on the remaining dictionary, its *exact* minimal quadratic reproduction cost satisfies
\[
 {C_{2,-J}(z)^2\over L}=
   {\lvert a\rvert^2+\sum_{j\in J}|c_j|^2\over1-\rho}
           +\sum_{j\in T}|c_j|^2
       +o_{\mathbb P}(1)\left(|a|^2+\sum_{j\in J\cup T}|c_j|^2\right).      \tag{2}
\]
The error is **one uniform error** over all such sets, labels and coefficients. Every remaining dictionary is full rank with probability tending to one, simultaneously. The corresponding full population cost squared divided by \(L\) is \((1+o_{\mathbb P}(1))(|a|^2+\sum|c_j|^2)\). A word picked from the training list therefore has population-optimal quadratic cost when kept, but the predetermined-target inflation \((1-\rho)^{-1/2}\) **immediately returns upon hiding its own row**. Both effects hold for all words, not only a randomly chosen one. The new external deterministic direction and every held-out sparse channel combination have the same inflation; every retained sparse combination does not. This is a finite-sample interpolation geometry, not an identification of the physical signed Heisenberg covariance.

## 1. Uniform leverage and coherence with truly independent probes

First, the previous lower-edge argument gives inverse-norm tightness *simultaneously after every deletion of at most two rows*. To see this without an invalid union bound over random inverse norms, partition the index set into a fixed number \(b\) of equally sized blocks with \((1-2/b)\alpha>1\). Deleting any two entire blocks leaves a supercritical iid sample. The finitely many complement covariances \(M^{-1}\sum_{l\ {\rm retained}}X_lX_l^T\) have jointly tight inverse norms, since the normalization differs from their own sample means by a fixed bounded factor. Every one- or two-row deletion dominates one of these complements. Thus outside arbitrarily small probability every original leave-one/leave-two inverse exists and is bounded by the same dimension-independent \(K\). When testing an individual deletion we truncate using the event that **that deletion's inverse** is bounded by \(K\), independent of the removed rows, not a purported independent common truncation.

Write \(G=S^{-1}\), \(G_i=(S-X_iX_i^T/M)^{-1}\) and similarly \(G_{ij}\) for two removals. In estimating conditional tails set the inverse to zero on a singular deleted sample. The Casimir-speed proof of the critical theorem and its fixed-order moment transfer give, for every deterministic symmetric contraction \(B\), uniformly at each fixed even \(u\),
\[
 \mathbb E_\mu\left|L^{-1}F^TBF-\operatorname{tr}B/L\right|^u
                                     \le C_{u,h}N^{-u}+O_{u,h}(N^{-\infty}).
\]
Using it conditionally on a bounded \(G_i\), Markov at \(K N^{-1+\epsilon}\) and a union bound over the polynomially many rows show
\[
 \max_i|X_i^T G_i X_i/L-\operatorname{tr}G_i/L|
                                 =O_{\mathbb P}(N^{-1+\epsilon}).
\]
Furthermore \(G_i-G\) is positive rank one and bounded by \(G_i\); hence every normalized trace on the right differs from the common \(\operatorname{tr}G/L\) by \(O_{\mathbb P}(1/L)\). Set \(b_i=X_i^TG_iX_i/M\). The quotient \(H_{ii}=b_i/(1+b_i)\) is 1-Lipschitz in the nonnegative \(b_i\), so all diagonals differ from a common scalar by the same displayed order. Their exact average is \(\operatorname{tr}H/M=\rho_N\), proving the first part of (1) without needing a rate for convergence of the unregularized trace.

Conditional on \(G_{ij},X_j\) with \(\|G_{ij}\|\le K\), every fixed projection moment bounds \(\|\langle X_i,G_{ij}X_j\rangle\|_{L^u}\le C_{u,h}K\sqrt L\). A union bound over all pairs therefore bounds the maximum of the raw divided-by-\(M\) cross terms by \(O_{\mathbb P}(N^\epsilon/\sqrt L)\), using a sufficiently large fixed \(u\). For \(A=\{i,j\}\), put \(B_A=X_A^TG_{ij}X_A/M\). Two-column Woodbury gives \(H_{AA}=B_A(I+B_A)^{-1}\); its off-diagonal entry is exactly \((B_A)_{12}/\det(I+B_A)\), with denominator at least one. This proves the second estimate of (1). The same one-row argument gives
\[
       \max_i|\langle v_N,G X_i\rangle|=O_{\mathbb P}(N^\epsilon)
\]
because \(GX_i=G_iX_i/(1+b_i)\); here the predetermined \(v_N\) is essential. For the unwhitened features the simpler conditional projection estimate gives \(\max_{i\ne j}|X_i^TX_j|/L=O_{\mathbb P}(N^\epsilon/\sqrt L)\) and \(\max_i|\langle v_N,X_i\rangle|/\sqrt L=O_{\mathbb P}(N^\epsilon/\sqrt L)\). These statements do not estimate the largest operator eigenvalue by testing individual matrix entries.

## 2. Arbitrary adaptive small erasures and coherent inputs

Choose \(\epsilon<\min(1/2,\delta/3)\). On every set \(A\) of at most \(k\) indices the row-sum bound from (1) gives \(H_{AA}=\rho_N I+o_{\mathbb P}(1)\) in operator norm, simultaneously. Thus \(I-H_{JJ}\) is uniformly invertible for all deletion sets. The rank subtraction formula gives the inverse of the *\(1/M\)-normalized* remaining covariance:
\[
   G^{(-J)}=G+\frac1M G X_J(I-H_{JJ})^{-1}X_J^T G .
\]
This also proves simultaneous exact full rank. On the block of held-out feature columns, \(X_J^T G^{(-J)}X_J/L=\rho_N^{-1}H_{JJ}(I-H_{JJ})^{-1}=(1-\rho)^{-1}I+o_{\mathbb P}(1)\). On retained columns the corresponding block is \(\rho_N^{-1}(H_{TT}+H_{TJ}(I-H_{JJ})^{-1}H_{JT})=I+o_{\mathbb P}(1)\). The mixed cross block is \(\rho_N^{-1}H_{TJ}(I-H_{JJ})^{-1}=o_{\mathbb P}(1)\), since the combined restricted matrix is nearly diagonal in operator norm.

For the additional deterministic input the critical theorem gives \(v_N^T G v_N=(1-\rho)^{-1}+o_{\mathbb P}(1)\). All its cross coordinates with the original selected unit columns \(X_j/\sqrt L\) in this metric have combined Euclidean norm \(O_{\mathbb P}(\sqrt k\,N^\epsilon/\sqrt L)=o_{\mathbb P}(1)\). Applying the same rank-correction formula changes the diagonal by \(o_{\mathbb P}(1)\) (its correction is the squared held-out cross norm, multiplied by a bounded operator and \(\rho_N\)) and leaves the new mixed cross blocks \(o_{\mathbb P}(1)\). Renormalizing the leftover sample average multiplies its inverse by \((M-|J|)/M=1-o(1)\), uniformly. These block estimates prove (2) as a quadratic-form operator estimate, not just on individual coefficient lists. The raw-Gram bounds above and \(\Sigma_0^{-1}=I+o(1)\) give the asserted population cost simultaneously. The fitted weights may be highly signed; no positivity, microscopic spectral law or exemption from exact native design assumptions is implicit.
