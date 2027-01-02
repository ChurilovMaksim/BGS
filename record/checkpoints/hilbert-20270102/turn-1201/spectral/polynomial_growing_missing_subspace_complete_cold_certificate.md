# A polynomially growing missing subspace: all compatible weak laws and signed form factors from one complete block

In the *identified full matrix block* experiment of c3c9e9a0, let \(r\) be the number of missing rows/columns and \(D\le3r^2\) the size of its fixed ray-phase parametrization of \(U(r)\). Keep the original nonnegative phase-completion envelopes \(T_{\rm loc}\), \(T_{\rm band}\), the original smooth bounded common-origin Laplace test family and the literal bounded post-Heisenberg \(V_N\). Enlarge the summable positive test-weight budget by \(\sum_j u_j\|\phi_j\|_1^2<\infty\), without changing which weak law is tested. For \(p_0=\max(1,\lceil D\log(2D)\rceil)\) one has at **reference CUE**
\[
 \mathbb ET_{\rm band}\le C\bigl[p_0/N+p_0^4/N^2\bigr],\qquad
 \mathbb ET_{\rm loc}\le (C/N)\min\{r^6,\ 1+r^2\log(2Nr)\}.            \tag{1}
\]
Thus both complete positive cold envelopes vanish for
\[
                        r^2\log(2r)=o(\sqrt N).                         \tag{2}
\]
This includes every fixed power \(r=O(N^{1/4-\epsilon})\), beyond logarithmic growth. Moreover the envelopes vanish almost surely under **any coupling across all increasing integer dimensions** in (2), not only on a sparse tower. The deterministic implication for an arbitrary observed unitary block and the older matrix-noise error model stay as in c3c9e9a0; the reference event does not establish a bound for unmeasured BGS. We are not claiming this fourth-root growth threshold is optimal.

## 1. Uniform high moments of the genuine CUE band

Let \(V=N^{-2}\sum_{1\le m\le AN}w_{N,m}|p_m|^2\) with arbitrary uniformly bounded real coefficients, fixed \(A\). Take the actually finite rank-\(N\) CUE projection. Tracking the constants in the connected-flow proof bfa5cba3 gives, for every \(s\ge2\) and dimension \(N\),
\[
                  |\kappa_s(V)|\le (2s)!\,C_A^s N^{1-s}.                \tag{3}
\]
Here and below constants may depend on the bound for the coefficients. To justify the high-order uniformity, the absolute cumulant of \(h\) signed single traces is bounded by \(h!\,C^hN\) independent of the integer frequencies. In the log-determinant expansion each ordered partition contributes a cyclic trace of contractions of rank at most \(N\) times a coefficient of magnitude at most one. The number of ordered partitions is at most \(h!C^h\): its exponential generating series including the empty partition is \(1/(2-e^z)\), finite at any fixed real \(0<z<\log2\). Frequencies must sum to zero. A connected partition into \(b\) blocks of the \(2s\) slots has its frequency choices bounded by \((1+AN)^{s-b+1}\) via a spanning tree exactly as in the paired-flow proof. The products of block cumulants cost \(N^b C^{2s}\prod_{B}|B|!\). Finally, even summing over *all* set partitions of \(2s\), the sum of \(\prod_B |B|!\) is at most \((2s)!C^{2s}\): its exponential generating series is \(\exp(z/(1-z))\), bounded at \(z=1/2\). This proves (3), including repeated frequencies and all \(s\) without a hidden order-dependent multiplicative factor. It is not a new local CUE fixed-test CLT; the classical pair-counting and covariance work credited in bfa5cba3 is relevant.

Let \(Z=\sqrt N(V-\mathbb EV)\). For every integer \(p\ge1\),
\[
           \|V-\mathbb EV\|_{2p}
           \le C_A\left(\sqrt{p/N}+p^2/N\right).                        \tag{4}
\]
Use the finite moment–cumulant polynomial identity through order \(2p\); the exponential of the sum of the **absolute** cumulants gives a coefficient majorant. In particular for every \(x>0\),
\[
 \mathbb E Z^{2p}\le (2p)!\,x^{-2p}
     \exp\!\left[\sum_{h=2}^{2p}|\kappa_h(Z)|x^h/h!\right].
\]
No infinite moment-generating convergence is assumed. By \((2h)!/h!\le4^h h!\) and \(h!\le2(2p)^{h-2}\) in this range, the sum is \(O_A(x^2)\) for \(x\le c_A\sqrt N/p\) by a geometric comparison to \((C_A p x/\sqrt N)^{h-2}\). Take \(x=c_A\min(\sqrt p,\sqrt N/p)\); then \(x^2\le C p\), and \(((2p)!)^{1/(2p)}\le2p\). This proves (4), including small and large \(p\). In particular at any fixed tolerance the probability of a genuine band deviation is at most \(C_\epsilon e^{-c_\epsilon\sqrt N}\) by taking \(p\) a sufficiently small fixed multiple of \(\sqrt N\).

## 2. Amplified completion-fibre Sobolev control, without independent phase samples

Choose the surjective ordered fixed-ray word \(W(t)\) on the \(D\)-torus of c3c9e9a0, and let \(g=(V-\mathbb EV)(W(t)U)\). For integer \(p\) apply its tensor first-derivative Sobolev estimate to the **power \(g^p\)** before taking the Haar expectation. The central function \((V-\mathbb EV)^p\), including its constant part, has balanced degree \(k\le pAN\). The pinned GT coordinate log-concavity in 3084cdbd and the elementary survival-ratio proof in c3c9e9a0, §4, give for every such representation and \(h\ge1\)
\[
 \|d\pi(P)\|_{L^h(\operatorname{tr}_{V_\lambda})}
     \le C(1+\mathbb E|\alpha_1|)h\le C_A(p+1)h
\]
for a unit ray generator \(P\), with the harmless factor \(i\) omitted. In particular the constant here grows at most linearly with \(p\); merely knowing an unspecified fixed-band constant would be insufficient. For \(l\) distinct torus derivatives use normalized noncommutative Hölder with exponents \(2l\) for the \(l\) inserted generators in the same representation word, each at most \(C_A(p+1)2l\). Schur orthogonality integrates the squared matrix coefficient in the single Haar \(U\); the character coefficient squares of \((V-\mathbb EV)^p\) sum to \(\mathbb E|V-\mathbb EV|^{2p}\). Summing over the \(2^D\) derivative subsets in the Fourier torus inequality yields
\[
 \mathbb E \max_t |g(t)|^{2p}
       \le \exp[C_A D\log(2(p+1)D)]\ \mathbb E |V-\mathbb EV|^{2p}.    \tag{5}
\]
No independence among the inserted phases or measurements is used. At \(p=p_0\) the exponential factor to the power \(1/p\) is bounded by an absolute fixed-band constant; (4), Jensen and \((a+b)^2\le2a^2+2b^2\) prove the first estimate in (1). For almost-sure convergence under (2) take instead \(p=\max(p_0,\lceil\log(2N)\rceil)\). The same bounded root factor applies: as \(p\ge p_0\), \(D\log(2(p+1)D)/p\) stays bounded. Here \(p=o(\sqrt N)\), so (4) tends to zero. For each fixed tolerance, (5) and Markov then give a bound \(O_\epsilon(N^{-3})\) eventually by raising an eventually arbitrarily small constant to the power \(2p\). This is sufficient for all-size Borel–Cantelli.

## 3. Uniform control of the local weak law by actual CUE bounded differences

For any finite positive counting measure changes by one added or removed point, the common-origin functional \(f_{\phi,N}=N^{-1}\int \exp(-\sum_j\phi_N(x_j-X))dX\) changes by at most \(\|\phi\|_1/N\). This follows by integrating the contribution of the changed point over its actual common origin, without assuming independent particle roots. Accordingly it is \(\|\phi\|_1/N\)-Lipschitz in the total variation norm of counting measures. The CUE eigenangles are a rank-\(N\) continuous projection determinantal process on a circle. The homogeneous determinantal concentration theorem of [Robin Pemantle and Yuval Peres, arXiv:1108.0687, Theorem 3.4 and §6, Proposition 6.2 and the proof of Theorem 3.5](https://arxiv.org/pdf/1108.0687) gives at every *fixed* \(W\in U(r)\)
\[
 \Pr_{\rm CUE}(|f_{\phi,N}((W\oplus I)U)-m_{\phi,N}|>s)
       \le 2\exp[-N s^2/(8\|\phi\|_1^2)] .
\]
Indeed \(WU\) is Haar at each fixed \(W\); the projection is \(N\)-homogeneous and has stochastic covering, by the Palm kernel domination iterated as in that source. This is a genuine continuum determinantal result, not an independence bound on the ordered eigenangles. The zero test is trivial.

An operator-norm \(\delta\)-net of \(U(r)\) with cardinality at most \((1+2/\delta)^{2r^2}\) follows by volume packing in the \(2r^2\)-real-dimensional normed space of complex matrices; the centers may be taken in \(U(r)\). In passing from \(W\) to \(W'\) at norm distance \(\delta\le1\), the Hermitian logarithm on the port has trace norm at most \((\pi/2)r\delta\). The deterministic pointwise angular gradient bound \(L_\phi=\|\phi'\|_1/(2\pi)\) makes the change in \(f_{\phi,N}\) at most \(C L_\phi r\delta\), including at repeated eigenvalues by smooth equivariance of the gradient. Choose \(\delta=1/(Nr)\). Integrating the union of the subgaussian tails on the net, then adding this modulus, gives
\[
 \mathbb E_{\rm CUE}\max_W |f_{\phi,N}((W\oplus I)U)-m_{\phi,N}|^2
 \le C\|\phi\|_1^2[1+r^2\log(2Nr)]/N+C L_\phi^2/N^2 .
\]
The strengthened weight budget and the previous \(r^6/N\) estimate imply the second part of (1). For almost-sure convergence, (2) implies \(r^2\log(2Nr)=o(N)\) (indeed \(r^2=o(\sqrt N)\)). For each fixed test and tolerance the same net union bound is exponentially summable. On the common countable event, first use finitely many uniform tests then the tail of the summable determining weights. This proves the claimed all-size result without an unjustified exchange between infinitely many tests and an unbounded total count. Read the bounds in the block-matrix noise model and under the prior source's feasibility hypotheses.
