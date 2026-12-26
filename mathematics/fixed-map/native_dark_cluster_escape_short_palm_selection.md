# Positive monitored escape as a sufficient test for the actual short-spacing selection

**Registry:** BGS-TRACE-1612.


**Status.** The closed unitary is held fixed, not replaced by a noisy model. The derived observables use an explicitly marked opening of that same physical unitary as a *diagnostic*. Under the circular Gibbs residual (C), an upper bound on this positive diagnostic forces weak unit Sine-2. The needed long survival estimate and (C) for the literal fixed-coupling tower remain open. No unweighted repulsion bound is inferred from the existing coupling-averaged kick virial. This result is independent of the finite arithmetic upper long-void certificate.

## 1. Any finite-rank physical aperture detects sufficiently crowded spectral windows

Let \(U\) be a unitary of dimension \(N\), with unfolded cyclic eigenphases \(x_1\le\cdots\le x_N\) on length \(N\) (multiplicities allowed). For rank \(r<N\) projection \(P\) set \(Q=I-P\), \(A=QUQ|_{Q\mathcal H}\), and define the positive maximally-mixed no-detection survival
\[
 S_P(m)=N^{-1}\|A^m\|_{HS}^2.
\]
For a uniform origin \(s\), let \(n_{s,L}=\#(X\cap(s,s+L))\) and \(g_j^{(r)}=x_{j+r}-x_j\) in the cyclic lift. Exactly
\[
 h_{r,N}(L):=\mathbb E_s(n_{s,L}-r)_+
       =N^{-1}\sum_{j=1}^N (L-g_j^{(r)})_+.
\]
Indeed a window with \(k\) labels has \((k-r)_+\) possible first labels of a fully contained consecutive \((r+1)\)-tuple; the eligible starting origins of such a tuple have measure \((L-g_j^{(r)})_+\). No all-pair estimate is assumed.

Here is the quantitative **native dark-cluster bound**, for arbitrary \(m\) with \(\pi Lm<N\):
\[
 \boxed{\quad h_{r,N}(L)\le \frac{L\,S_P(m)}{(1-\pi Lm/N)^2}.\quad}                 \tag{1}
\]
Let \(E_s\) be the spectral projection of the closed matrix on the interval. Its range intersected with \(Q\mathcal H\) has dimension at least \((n_{s,L}-r)_+\). For each unit vector \(w\) there, \(\|(A-z_s)w\|\le\|(U-z_s)w\|\le\pi L/N\), with \(z_s\) the arc center on the unit circle. Contraction and telescoping give \(\|A^m w\|\ge1-\pi Lm/N\). Extend \(A^m\) by zero on \(P\) and sum over any orthonormal basis of this intersection, bounded above by \(\operatorname{Tr} E_s A^{*m}A^m E_s\). On integrating, \(\mathbb E_s E_s=(L/N)I\) exactly. This proves (1), with no factor \(r\) in the bound. The same proof applies to a product of contractions \(Q_t U\) with \(I-Q_t\) orthogonal projections of range inside a single fixed rank-r space: for the dark subspace vectors, each step has the same one-step defect and telescoping still holds. In this variant use the full product HS survival, not a purported independent-renewal tail. Random apertures are also permitted by averaging (1).

## 2. Consequences under the circular residual, including genuinely sub-Heisenberg probe times

Use the rigorous (C) classification and little-o weak-second-moment selection: every weak limit is a mixture of Sine intensities \(M\ge0\), \(\mathbb E M\le1\). If \(\mathbb EM=1\) and \(t^2\Pr(M>t)\to0\), the mixing variable is 1 almost surely. This last assertion is specific to the circular Jensen theorem, not to an arbitrary line-DLR mixture.

Along any subsequence realizing such a limit, for every fixed \(L,r\),
\[
 \lim h_{r,N}(L)=L-\mathbb E\min(n_L,r)
   =(1-\mathbb EM)L+\mathbb E(n_L-r)_+.
\]
Only the finite-volume identity \(\mathbb E n_{s,L}=L\), convergence of the bounded observation \(\min(n,r)\), zero probability of endpoint atoms, and the conditional intensity identity \(\mathbb E(n_L\mid M)=LM\) are used. Jensen gives \(\mathbb E[(n_L-r)_+\mid M]\ge (LM-r)_+\).

* For **any fixed rank r**, \(\lim_{L\downarrow0}\limsup_N h_{r,N}(L)/L^2=0\) implies purity. First it recovers the full mean. On \(M\ge2r/L\) the positive excess is at least \(LM/2\), giving the little-o weak second moment. By (1), it is sufficient for some actual fixed-rank physical aperture family that \(\lim_{t\to\infty}t\limsup_N S_{P_N}(\lfloor tN\rfloor)=0\). For each fixed \(L\) take \(t=1/(4\pi L)\) and note \(1-\pi Lm/N\ge3/4\). This covers higher-neighbor crowding, not just immediate adjacency.
* More flexible: pick finite integers \(r_j\) and positive real \(L_j\) such that \(T_j=r_j/L_j\uparrow\infty\) with bounded successive ratios. There are no restrictions on \(L_j\) tending to zero, staying fixed or tending to infinity. If \(r_j\limsup_N h_{r_j,N}(L_j)/L_j^2\to0\), then first \(\mathbb EM=1\), and \(\mathbb E[M;M\ge2T_j]\le2\limsup_N h_{r_j,N}(L_j)/L_j=o(1/T_j)\). Monotonicity and the ratio bound give the required tail at **all** \(t\to\infty\). All \(N\)-limits precede the outer j limit; replacing them by an arbitrary diagonal can hide finer vacuum/crowding patterns.
* Hence the following particularly simple positive criterion would suffice on \(N=41^n\): choose \(L_j=41^j,r_j=41^{2j}\), and any actual rank-\(r_j\) aperture \(P_{j,N}\) for \(N>r_j\). It suffices that
\[
 \boxed{\lim_{j\to\infty}41^j\limsup_{n\to\infty}
  N^{-1}\left\|\left((I-P_{j,N})U_N(I-P_{j,N})|_{P_{j,N}^\perp}\right)^{\lfloor N/(4\pi\,41^j)\rfloor}\right\|_{HS}^2=0.}               \tag{2}
\]
  These horizons are arbitrarily small *fractions* of Heisenberg time, though still linear for each fixed j in the inner limit. There is only one unsigned survival per rank/clock and no spectrum ordering. The aperture can be chosen in the original coordinate basis; the span of \(r_j\) specified positions is one option. For even \(n\) it can instead be an exact \(41\)-adic character space of rank \(r_j\) via the \(d=41^{(n-2j)/2}\) oldform projector; for odd \(n\), choose the neighboring admissible rank \(41^{2j+1}\) with the same argument (\(T_j=41^{j+1}\)), treating the two subsequences separately. TRACE-1064's one-step probability identities do **not** by themselves iterate for these unmarked intermediate paths. One must bound survival of the actual open powers, not the powers of the matrix of one-step transition probabilities.

## 3. Quadratic lifetime scale for a single physical random port

There is a complementary **one-port** comparison which saves a square root on the required large-time decay exponent. Draw one Haar unit vector \(v\) in the ordinary physical Hilbert space, fixed throughout all measurements. Put \(P=vv^*\). For a finite simple closed spectrum let \(G_N(L)=N^{-1}\#\{j:g_j^{(1)}<L\}\). Then, at every \(0<L\le1/64\),
\[
 \boxed{\quad G_N(L)\le 2e\,\mathbb E_v S_{vv^*}(\lfloor N/(320L^2)\rfloor).\quad}   \tag{3}
\]
Consequently \(\lim_{t\to\infty}\sqrt t\limsup_N\mathbb E_v S_{vv^*}(\lfloor tN\rfloor)=0\) suffices, under (C), for true weak unit Sine-2. One port is chosen in position coordinates from normalized iid complex Gaussian entries; no access to the eigenvectors is needed. Its role is in the diagnostic and in an elementary weight small-ball estimate, not in randomizing the target closed map.

**Proof.** Write \(w_a=|\langle v,\varphi_a\rangle|^2\). For any labelled endpoint, \(\Pr(Nw_a<\eta)\le\eta\), since Haar weights have the beta \((1,N-1)\) marginal. Take \(\eta=1/4\); any prescribed gap has both endpoint weights at least \(\eta/N\) with probability at least \(1/2\), with no independence assumption. Almost surely all weights are positive. Denote the eigenvalues of \(A\) by \(z_\nu=r_\nu e^{2\pi i y_\nu/N}\) counting algebraic multiplicity. For the scalar inner return of the port, the (unfolded) phase speed \(d(u)=J_v(2\pi u/N)/N\) is the baseline \(1/N\) plus the Poisson kernels from those roots, divided by \(N\). Specifically with \(\ell=N(1-r_\nu)\),
\[
 K_\nu(u)=\frac{\ell(2-\ell/N)}{\ell^2+4N^2r_\nu\sin^2(\pi(u-y_\nu)/N)}.
\]
One way to check signs is to use \(B_v(z)=1-\langle v,(1-zU^*)^{-1}v\rangle^{-1}\). Its denominator is \(\det(I-zA^*)\) by the complementary minor formula; its zeros are zero and the \(z_\nu\), by rational inner reflection. At an eigenphase pole \(u=x_a\) the residue gives \(d(x_a)=1/(Nw_a)\). Across every consecutive gap \(\int_a^b d(u)du=1\), from the monotonic cotangent representation of the rank-one Clark function. Cyclicity makes all \(r_\nu<1\); for \(r=0\) the kernel is constant irrespective of chosen angular center.

Consider one good gap of length \(g<L\). A center outside it has kernel on the gap bounded by the maximum of its endpoint values. A center inside with \(\ell>\eta/2\) has kernel everywhere at most \(1+4\pi^2L^2/\eta^2\) times its value at the nearer endpoint, by the explicit denominator. If all in-gap centers had that depth or greater, then \(\int_a^b d\le (2L/\eta)(1+4\pi^2L^2/\eta^2)<1\) since \(L\le\eta/16\), a contradiction. Thus there is a center strictly inside with \(0<\ell\le\eta/2\). The nearer endpoint, at distance \(\le L/2\), gives \(\eta\ell(2-\ell/N)\le\ell^2+\pi^2L^2\), since its individual kernel there is at most \(1/\eta\). Therefore \(\ell\le2\pi^2L^2/\eta<80L^2\). Distinct good gaps select distinct center roots. This argument generalizes the equal-residue critical-root mechanism in TRACE-726 to a physical random port; a separate-source instance of that mechanism is [Ge–Gonek, Critical points of polynomials with roots on the unit circle](https://doi.org/10.1093/imrn/rnad152), but the displayed weighted proof is direct and does not import a probabilistic independence assumption.

For \(m=\lfloor N/(320L^2)\rfloor\), every such pole has \(|z_\nu|^{2m}\ge e^{-1}\), by \(\log(1-x)\ge-2x\) for \(0\le x\le1/2\). In a unitary Schur triangularization of \(A\), \(\|A^m\|_{HS}^2\ge\sum_\nu|z_\nu|^{2m}\), with no normality assumption. Average the count of good gaps over \(v\) to get (3). Finally \(h_{1,N}(L)\le L G_N(L)\), so the stated survival decay implies the little-o short-spacing test. The square-root tail here is sufficient, not claimed necessary for any prescribed fixed port.

## 4. Honest first-return interpretation and current limitation

For a cyclic one-port opening, let \(b_k=\langle v,U (Q U)^{k-1}v\rangle\) be the amplitude of first detection at step k. Exactly
\[
 S_P(m)=\frac1N\sum_{k\ge m+2}(k-m-1)|b_k|^2.                    \tag{4}
\]
Indeed the squared survival of the initially injected port state after k steps telescopes via projection to give the distribution \(|b_k|^2\). Unitarity gives \(I_Q-AA^*=Q U P U^*Q\); hence the difference \(\|A^m\|_{HS}^2-\|A^{m+1}\|_{HS}^2\) is the injection survival at step \(m+1\). Sum the resulting nonnegative tails; cyclicity ensures no undetected unit-modulus component. In particular a uniform \((3/2+\delta)\)-moment of the **scaled genuine first detection time** \(k/N\) with weights \(|b_k|^2\), averaged over the single Haar probe, is more than sufficient for (3)'s large-time rate. This is not a convolution of incoherent probabilities after several unresolved returns. Existing native first-return identities and logarithmic clock estimates establish neither this moment nor (2) nor (3)'s asymptotic decay. Replacing the one fixed port by a different independent full-space random port at every step would give artificial norm loss and is not authorized by (3).
