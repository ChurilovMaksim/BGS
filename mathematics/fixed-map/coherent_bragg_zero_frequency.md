# The complete single-frequency envelope, including frequencies tending to zero

**BGS-TRACE-392 (scoped).**

This completes the [attainment theorem](coherent_bragg_attainment.md) at the origin and permits a **prescribed** sequence of nonzero integer modes, still for abstract freely constructed spectra. Suppose \(\Xi\) is any stationary point process of intensity one, with no second-moment requirement. Write \(D=L^1\!-\!\lim_{R\to\infty}\Xi([0,R))/R\), so \(\mathbb E D=1\). For any prescribed \(k_N\ne0\) with \(k_N/N\to0\), the maximum possible value of \(\limsup_N|T_N(k_N)|\) among deterministic \(N\)-point spectra with \(\Xi_N\Rightarrow\Xi\) is
\[
  \boxed{\quad B_0(D)=\frac1\pi\int_0^\infty
            \sin\!\big(\pi\,\mathbb P[D>t]\big)\,dt. \quad}           \tag{1}
\]
It is attained on all dimensions as an actual limit. In particular every stationary target of **deterministic** density one, not only an ergodic target, excludes all persistent nonzero sublinear-time peaks. Conversely, if \(D\) is not constant, a persistent peak is possible even along \(k_N=1\), without changing the local limit.

**Upper bound.** Take a subsequence realizing the limsup, extract a complex amplitude \(c\), and pass to a joint limit of the local configuration and \(\chi_N=e(k_Nx/N)\). The mark \(\chi\) stays Haar on the unit circle, by \(k_N\ne0\); it is invariant under every fixed translation because \(k_N/N\to0\). For each compact smooth mass-one \(f\), the joint Fourier identity and first-moment uniform integrability give \(c=\mathbb E[(\Xi(f)-1)\chi]\). Average translates of \(f\) over an interval of length \(R\); the pairing is unchanged by invariance and the smoothed local density tends to \(D\) in \(L^1\). Hence \(c=\mathbb E[D\chi]\). Rotate the Haar mark by a constant so this expectation is real nonnegative. For any event \(E\) of probability \(p\),
\[
  \mathbb E[\mathbf1_E\,\operatorname{Re}\chi]
  \le \int_{-p/2}^{p/2}\cos(2\pi u)\,du=\sin(\pi p)/\pi .
\]
This holds even if \(E\) is not determined by \(\chi\): conditional event probabilities lie in \([0,1]\), and placing their mass on the largest values of \(\cos\) maximizes the integral (subtract the cosine level at the ends of the top arc). Apply the bound to \(\{D>t\}\) and integrate in \(t\), using \(\mathbb E D<\infty\). This proves (1) as an upper bound. The integral is finite by \(\sin(\pi p)/\pi\le p\); it vanishes precisely when \(D\) is constant. Indeed for nonconstant \(D\), for an interval of thresholds of positive length the tail probability belongs to \((0,1)\).

The optimal coupling of \(D\) and a Haar mark is explicit: for \(U\) uniform on \([-1/2,1/2]\), set \(D=Q_D(1-2|U|)\), \(\chi=e(U)\), where \(Q_D\) denotes a quantile function of the density law. Its upper level sets are the centered arcs up to null sets. In equivalent quantile notation,
\[
 B_0(D)=\int_0^1 Q_D(v)\,[-\cos(\pi v)]\,dv ,
\]
since \(-\cos(\pi v)\) is the quantile of \(\operatorname{Re}\chi\).

**Realizing the rearrangement by deterministic finite spectra.** Choose integers \(n=n_N\) with \(n\to\infty,\ n/N\to0\) and \(|k_N|/n\to0\), for instance \(n=\lfloor\sqrt{N(1+|k_N|)}\rfloor\). Partition the physical circle into \(n\) equal blocks of real length \(M=N/n\to\infty\). Draw \(n\) independent copies of the target restricted to \([0,M)\); denote their masses divided by \(M\) by \(d_i\). Permute these blocks so their \(d_i\)'s are in the same increasing order as the deterministic numbers \(w_h=\cos(2\pi k_N h/n)\), \(0\le h<n\), at the block starts. Ties may be broken arbitrarily.

The average of any bounded fixed-window observable over the separately **periodized** blocks is independent of their order. Its expectation tends to the target expectation by stationarity (only \(O_H(1/M)\) origins see a cut), and the independent bounded-variable law of large numbers applies before the permutation. Reassembly has at most \(O_H(1/M)\) seam probability, regardless of occupancy. Thus the local weak law tends to the target in probability. The sample mean of \(d_i\) tends to one: \(d_i\) has law \(D_M\to D\) in \(L^1\), so these variables are uniformly integrable and the independent triangular-array law of large numbers follows by truncation. As in the preceding note add or remove \(o_{\mathbb P}(N)\) labels to ensure the count is exactly \(N\).

Within one block the trace-phase difference from its value at the start has absolute value at most \(2\pi |k_N|/n\). Thus before count repair its real part differs from the sorted quadrature \(n^{-1}\sum_h d_{i(h)}w_h\) by at most \(2\pi |k_N|/n\) times the mean density, vanishing in probability. This sorted sum tends to (1). Here are details valid for unbounded \(D\). The empirical law of \(d_i\) converges in Wasserstein distance \(W_1\) in probability to the law of \(D\): couple independent pairs \((D_{M,i},D_i)\) by the target's \(L^1\) coupling, so the expected average discrepancy tends to zero; the ordinary empirical law of the independent \(D_i\)'s converges in \(W_1\) by truncation plus the bounded empirical distribution theorem. On the real line this is the \(L^1(0,1)\) distance of the quantiles. Meanwhile the phases \(k_N h/n\bmod1\) form a uniform grid of \(n/\gcd(n,k_N)\ge n/|k_N|\to\infty\) distinct values with equal multiplicity. Coupling each phase to its nearest grid cell in a uniform phase gives uniform error \(O(|k_N|/n)\) in the cosines and hence also in their quantile functions. The integral of the product of the two empirical quantiles, exactly the sorted sum, therefore tends to \(\int_0^1 Q_D(v)[-\cos(\pi v)]\,dv\). Use that the cosine quantile is bounded and \(\int Q_D=1\). Deterministic diagonal selection gives spectra of the required local limit and \(\liminf \operatorname{Re}T_N(k_N)\ge B_0(D)\); the upper bound already proved forces convergence in modulus to that number.

The distinction from the covariance atom is concrete. For the stationary mixture equally split between the empty process and a uniformly shifted half-spacing lattice of intensity two, \(D=0,2\) with equal probabilities. Here \(B_0(D)=2/\pi\), whereas \(\sqrt{\operatorname{Var}(D)}=1\). A finite realization even for \(k_N=1\) places the dense component in a contiguous half-circle; it has exactly the maximal limit \(2/\pi\) (use a subsequence of even \(N\), or adjust \(O(1)\) labels on odd dimensions). This mixture retains average intensity one.

## Specified linear-time carriers also attain the envelope

For a fixed \(\kappa\ne0\), equation (2) of the [attainment theorem](coherent_bragg_attainment.md) remains true with **any prescribed** \(k_N\ne0,\ \kappa_N=k_N/N\to\kappa\). Only a small change is needed in its block construction. Choose integers \(p_N\to\infty\) so slowly that
\[
 M_N=p_N/|\kappa_N|\to\infty,\qquad M_N=o(N),\qquad
                   M_N|\kappa_N-\kappa|\to0 .
\]
Such choices exist, e.g. by taking \(p_N\) of the order of the smaller of \(\sqrt N\) and \(|\kappa_N-\kappa|^{-1/2}\), omitting the latter when the difference is zero. Tile \(n=\lfloor N/M_N\rfloor\) blocks of length \(M_N\), leaving an empty remainder of length \(<M_N=o(N)\). Periodize and rotate each sampled block to make its **actual** \(\kappa_N\) coefficient real nonnegative; all starts have phase one since \(\kappa_NM_N\in\mathbb Z\). The normalized block coefficient at \(\kappa_N\) differs from its value at \(\kappa\) by at most \(2\pi M_N|\kappa_N-\kappa|D_{M_N}=o_{L^1}(1)\). The same triangular-array and geometry arguments, with an additional \(o(1)\) remainder-origin probability and \(o_{\mathbb P}(N)\) count repairs, yield \(|T_N(k_N)|\to\mathbb E|A_\kappa|\) and the target weak law after deterministic selection. This is a one-prescribed-frequency result: the simultaneous ergodic construction in the earlier note chooses its own compatible integer carriers.

**Scope.** These sharp envelopes describe arbitrary constructed finite spectra at fixed limiting frequency and retain the original local law and intensity. They neither predict a revival of a given fixed map nor certify the BGS convergence conjecture.
