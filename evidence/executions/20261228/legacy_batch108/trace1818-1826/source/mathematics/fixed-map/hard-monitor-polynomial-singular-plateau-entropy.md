# The complete polynomial singular plateau and the Rényi pressure slope of the hard monitor

**Registry:** BGS-TRACE-1826. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**Integration companion, not a result about the unmonitored form factor.** This note combines the capped collision-pressure/rank argument with the smooth middle-factor method. It supplies the passage from a near-one singular band to all polynomial singular thresholds, and identifies the pressure from a positive quantum entropy. The analytical cutoff and time scales are specified below; none of the estimates is a lower bound for algebraic eigenvalues of the nonnormal monitor.

## Statement

Use the identical fixed physical tower, four-endpoint ordinary hard aperture \(P\), unitary \(Q\), rank-two reducing \(\Pi\), complement \(E\), \(A=(PQP)|_E\), expansion factor \(\lambda\), \(H=\log\lambda\) and actual collision dimension \(D_2\) of the capped pressure-rank proof. Recall \(2-10^{-244}<D_2<2\), and graph pressure \(p=-HD_2/2\). Put \(R_h=N^4\lambda^{-hD_2}\) and \(C_h=(A^{2h})^*A^{2h}\) on \(E\).

For every fixed \(0<\alpha<1/D_2\), \(L,\gamma>0\), uniformly at integers \(0\le h\le\alpha\log_\lambda N\) and large native levels,
\[
 \#\{j:\sigma_j(A^{2h})\ge s\}\asymp R_h
 \quad\text{for every }N^{-L}\le s\le(1-N^{-\gamma})^{1/2}. \tag{1}
\]
The lower and upper constants and onset may depend on the previously fixed parameters and coupling. In fact there are rank-\(O(R_h)\) approximants to \(A^{2h}\) whose operator norm errors are \(O_K(N^{-K})\) for each fixed \(K>0\). This notation does not promise a uniform bound when \(K\) grows with \(N\). The interval of matching clocks includes some strictly super-half-Ehrenfest clocks; the positive margin is non-effective here and the frontier \(\alpha=1/D_2\) is excluded.

For each fixed \(q>0\),
\[
 \operatorname{Tr} C_h^q\asymp_q R_h. \tag{2}
\]
Let \(\omega_h=C_h/\operatorname{Tr}C_h\). Its Rényi entropies for all fixed orders \(0<q\le\infty\), using von Neumann entropy at \(q=1\), satisfy
\[
  H_q(\omega_h)=4\log N-hD_2\log\lambda+O_q(1). \tag{3}
\]
In particular, for any allowed sequence \(h(N)\to\infty\), the slope \((4\log N-H_q(\omega_h))/(h\log\lambda)\) converges to the same actual \(D_2\). The statement is not about order zero/exact rank, a unitary spectral entropy, or an asymptotic prefactor for the count.

## Proof of all-order upper approximation

**1. Exact hard-to-smooth bridge at the endpoints.** In the unwrapped ordinary total-label coordinates \(G=\{\max(|s(k)|,|u(k)|)\le a\}\) of TRACE-1603, \(a=2048\tau N\). Choose a fixed smooth physical multiplier \(b\in[0,1]\), equal to one on \(G/N\), zero outside \(2G/N\), using the small ordinary torus lift. Let \(B=b(k/N)\) in the commuting physical total functional calculus and \(K=BQ\), a contraction. Use the actual finite collective kick truncation \(Q_c\) in TRACE-1603, with error \(\delta\le 2^{-\lceil64\tau N\rceil}\). A nonzero path contributing to \(P(BQ_c)^tP\) has endpoints in \(G\) and intermediate residues in \(2G\). Choose the unique ordinary representatives of its intermediate vertices in \(2G\). An edge with innovation \(e\) satisfies \(k'=Tk+e\bmod N\), \(\|e\|_\infty\le9\lceil64\tau N\rceil\). Since \(2(8\sqrt 2)a+9\lceil64\tau N\rceil<N\), this relation is a literal equality for these representatives. For every lifted path with endpoints in \(G\), stable-forward and unstable-backward iteration with \(|s(e)|,|u(e)|\le16\lceil64\tau N\rceil\) confines every intermediate vertex to \(G\), by the two strict TRACE-1603 invariance margins. The weights \(b\) on such paths are all one. Therefore
\[
   P(BQ_c)^tP=(PQ_cP)^t\quad (t\ge1)
\]
exactly, as operators on the retained fibre. Telescoping the step error on both sides gives \((PQP)^t=PK^tP+O_K(N^{-K})\) for each fixed \(K\) and polynomially bounded \(t\). This is not the false replacement by \(P Q^tP\): paths wrapping in the unrestricted finite fibre have not been admitted. The Haar complement either reduces the cutoffs or may be imposed by contracting the final approximation on both sides.

**2. Signed localization under the smooth mask.** Observe \(K=BQ\) and \(K^*=Q^*B\). For any fixed leg \(i\) use the positive anti-Wick moment \({\cal A}_N(a_{i,j}^u)\) of the TRACE-1312 frozen and smoothly capped squared distance around its freely propagated center. Here \(u\) is any fixed positive integer and the full tensor state may be entangled. Multiplying its full tensor observable on both sides by the smooth fixed \(B\) retains in the finite anti-Wick symbolic expansion the principal term \(b^2 a_{i,j}^u\); conjugating by \(Q\) gives the appropriate classical pullback. In the reverse order use \(Q^*B\) and apply \(b^2\) on the other side of the classical step. At order \(N^{-\ell}\) the differential order on the variable observable is at most \(2\ell\). Indeed the direct and inverse anti-Wick heat terms of order \(j\) use at most \(2j\) derivatives, the fixed-step unitary pullback expansion is TRACE-1312 with the same bound, and the smooth Weyl composition at order \(j\) differentiates the variable observable at most \(j\) times on each product, the orders adding under composition. For the last assertion one can expand the exact ordinary Weyl Fourier product phase to order \(j\); its Taylor remainder is bounded by the \(j+1\) order Fourier moments of the two factors, with higher fixed derivatives absorbing the tails. All derivatives hitting the fixed \(b\) are bounded independently of \(N\); its narrow physical support is fixed, not an \(N\)-shrinking transition layer.

The leading symbol is pointwise bounded by the same \(L_{i,j}^{2u}a_{i,j}^u\) as in TRACE-1312 since \(0\le b\le1\). Every lower-order term with \(\ell\le u\) is bounded by \(C_u a_{i,j}^{u-\ell}\): at the current center of leg \(i\) it vanishes to the required order, uniformly in the other legs; outside its small local core, use the same \(r\)-derivative bounds as TRACE-1312. This does not use a product decomposition of the state after the first mask. The operator remainder at each fixed moment order \(u\) is bounded by an absolute \(C_u N^{-u}\) after choosing the cap-radius exponent small; it is majorized by the constant \(1\) in the normalized recurrence, not by the possibly vanishing \(E_{0,j}=\|\psi_j\|^2\). With that scalar majorant (subprobability), the source induction on fixed positive moments gives the same \(C_u(1+j)^u N^{-u}e^{2uS_{i,j}}\) bound up to the source fixed-step moving-metric factor \(e^{O(ujr)}\), where \(S_{i,j}\) denotes its signed cumulative expansion. This factor stays bounded. One final unmasked \(Q\) or \(Q^*\) also obeys the same estimate. For signed clocks with all \(S_{i,j}\le(1/2-\mu)\log N\), take the moment order large enough, and the cap radius exponent small enough thereafter, to obtain an arbitrarily high inverse-power tensor Husimi bound outside a fixed neighborhood of the freely propagated product center. The union bound for this subprobability uses its four marginal localization bounds; independence is unnecessary.

Let escape mean that center's total is outside a fixed enlargement of \(\operatorname{supp} b\), still in the small physical lift regime. The bounded symbol \(b^2\) and all its derivatives then vanish on a fixed neighborhood of the center. The finite anti-Wick inverse heat expansion, including its operator remainder, gives \(\|B\psi_j\|=O_K(N^{-K})\) for the corresponding pre-mask damped packet, at any desired fixed order. Forward at \(j\ge1\) the mask is applied at \(j\). Backward at center date \(-j\), including \(j=0\), use the application of \(B\) *before* the following \(Q^*\). Remaining steps are contractions. For \(h\ge2\) test opposite signed dates only through \(h-1\); this avoids any missing endpoint mask in either factor \(K^h,(K^*)^h\). The bounded index shift changes pressure constants only. Bounded \(h\), including \(h=0,1\), have the trivial \(O(R_h)\) ambient upper bound.

**3. The physical thickening preserves the stopped pressure bound.** For \(h\ge2\) use \(n_\pm=\min(h-1,n_\pm^{\rm adaptive})\) with \(a_N=(1/2-\mu)\log N\). Let \(S\) be the discrete coherent-grid middle centers that do not escape at their tested signed dates. Choose \(0<\eta<\mu\) and \(\rho=N^{-1/2+\eta}\). Thicken \(S\) by this physical product-coordinate distance, with at most a fixed geometric factor in comparisons between coordinate norms. For any such center \(z\) and neighboring continuous \(y\), in the frozen moving metrics of \(z\) the individual displacement obeys
\[
 d_{j+1}\le e^{\phi_{i,j}} d_j+C d_j^2,\qquad d_0\le C\rho .
\]
This follows from the actual \(C^2\) step, the adapted one-step derivative bound at \(z_j\), and uniform equivalence of the frozen norms; inverse time uses its own moving norm and log. While the signed center stop applies, \(e^{S_{i,j}}\le e^{a_N}\), and the logs are positive. Bootstrap \(d_j\le 2C \rho e^{S_{i,j}}\) using \((1+C'e^{a_N}\rho)^{O(\log N)}=1+o(1)\). Hence \(\max d_j=O(N^{\eta-\mu})\). The ordinary arithmetical center survives a slightly wider fixed buffer, and the Hölder expansion certificates move by \(O((1+h)N^{-\beta(\mu-\eta)})=o(1)\) for some fixed \(\beta>0\).

It need not be true that \(y\)'s own stop dates are identical to \(z\)'s. Group \(y\) by *witnessing dates and legs of \(z\)*. On every early stop the transferred lower certificate for \(y\) is still \(\ge a_N-C\); a capped block requires none. The same small-lift two-sided rectangle, graph cover, and two-block pressure estimates as in the capped pressure-rank proof therefore bound the continuous thickened fraction by
\[
   m^{\otimes4}(S_\rho)\le C\big(e^{(h-1)p}+C(1+h)e^{-a_N}\big)^2 . \tag{4}
\]
No multiplicity control on assigning a point to multiple witnesses is needed for an upper bound. Changing \(\rho\) by any fixed factor does not change the estimate. The discrete fraction for this thickening satisfies the same upper by surrounding each of its \(N^{-1}\)-mesh centers with its equal-volume cell, a subset of a slightly larger thickening. Choose \(\mu>0\) with \(\alpha D_2/2<1/2-\mu\). Equation (4) is \(O(\lambda^{-hD_2})\) uniformly.

**4. A single intermediate rank projection.** With the ordinary tight middle frame and its weights \(w=N^{-4}\), write \(M_T=\sum_{z\in T}w|\Gamma_z\rangle\langle\Gamma_z|\) for any grid subset \(T\). The resolution \(M_{\rm all}=I\) is exact. The middle expansion \(P K^h I K^hP\) can be restricted to \(M_S\) at operator error \(O_K(N^{-K})\): outside \(S\) at least one of the vectors \(K^h\Gamma_z,(K^*)^h\Gamma_z\) is inverse-power small as above. Sum their rank-one norms and absorb the total weight \(N^4\) by requesting a larger fixed order. Put \(J=\mathbf1_{[1/2,1]}(M_{S_\rho})\). The exact norm and Gaussian overlap estimates on the torus coherent grid imply uniformly for \(z\in S\)
\[
 \|(I-J)\Gamma_z\|^2
  \le 2\langle\Gamma_z,(I-M_{S_\rho})\Gamma_z\rangle=O_K(N^{-K}).
\]
Indeed every center outside the thickening is at distance \(>\rho\), so the wrapped Gaussian overlap is power-small since \(\sqrt N\,\rho=N^\eta\); summation over the polynomial frame does not change this. Hence \(\|(I-J)M_S\|=O_K(N^{-K})\). Replacing \(M_S\) by \(J M_S\) in the middle product costs another arbitrary inverse power. The rank is at most \(\operatorname{rank}J\le2\operatorname{Tr}M_{S_\rho}=O(N^4\lambda^{-hD_2})\) by (4). This proves the claimed upper approximation and the upper count in (1). For example take approximation exponent strictly greater than \(L\) to avoid any endpoint issue. The matching lower count comes from the fixed-spare-expansion, covariance-cap lower bound of the capped pressure-rank proof, after the exact rank-two Haar subtraction. Nothing about the rank of the raw nonorthogonal sum \(M_S\) itself is presumed.

## Pressure moments and entropy

All eigenvalues of \(C_h\) are in \([0,1]\). The near-one lower count in (1) gives the lower half of (2) for each fixed \(q>0\). For the upper, split off the rank-\(O(R_h)\) singular component. Every remaining singular value of \(A^{2h}\) is \(O_L(N^{-L})\) for each chosen fixed \(L\). Thus the remaining sum of \(q\)-th powers of the eigenvalues of \(C_h\) is bounded by \(C_{L,q}N^{4-2Lq}\); choose \(2Lq>\alpha D_2\). This proves (2). For \(q\ne1,\infty\), insert (2) and its \(q=1\) case into \((1-q)^{-1}\log\operatorname{Tr}\omega_h^q\); for \(q=\infty\) use \(\|C_h\|=1-o(1)\). At order one, if \(p_j\) are the nonzero normalized eigenvalues, Jensen gives
\[
 -\log\sum p_j^2\le-\sum p_j\log p_j\le 2\log\sum\sqrt{p_j},
\]
so the result at \(q=2,1/2\) sandwiches von Neumann entropy. Constants need not be uniform in \(q\).

## Scope

The exact hard-to-smooth bridge uses the special ordinary finite-kick no-return geometry, not an arbitrary abstract compression. Thickening uses individually bounded signed expansion *until the selected stopping dates*; it makes no global post-stop chaos claim. The first-exit/Hilbert–Schmidt proof remains useful as an independent upper bound with fewer hypotheses. With uncapped stops the same argument gives the separate smooth-adaptive \(N^{3+\epsilon}\) fixed-radius upper and all-order logarithmic-block approximants (see the smooth-monitor manuscript); no overlap with a lower bound for the algebraic spectrum is asserted. An unsigned Schatten or entropy statement cannot alone recover the signed correlations in the BGS conjecture.

**Dependency record.** Capped proof SHA-256 `6226f3d5690a2dd67909aa387e1a40a11b1688ec643042b0615ea4b66142096c`; exact checkpoint provenance and canonical TRACE-1307/1312/1315/1603 sources are recorded there. The proposed all-threshold result additionally needs every step of the smooth bridge plus masked propagation, survivor thickening and middle projector argument just provided. The earlier finite first-exit Lean/replay certificate certifies only its stated finite scope, not this entire semiclassical proof.
