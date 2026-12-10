# Eigenphase matching, microscopic Palm clouds and escape across the full bounded Pell return regime

**Claim ID:** `BGS-TRACE-377`

**Scope.** Set \(N=h_r\), \(r\to\infty\) odd, \(t=N\tau_N\), \(a_N=t\sqrt r\), \(\kappa_N=Nt/\sqrt r=(N/r)a_N\). Frequencies/angles below use **radians**, so ordinary mean-spacing coordinates are obtained by dividing \(N\) times angle by \(2\pi\). The optical kernel and variance are those of the [Abel crossover](pinned_abel_crossover.md), \(\sigma^2=1650797/4000000\). The coupling varies; bounded \(a_N\) is the shrinking-coupling window of [FM-002](fixed_model_pell_crossover.md), not the large-\(N\) sequence at \(\tau_*=10^{-80}\).

1. If \(|\kappa_N|\to\infty\) and \(\sup |a_N|<\infty\), the **full** normalized Abel statistic \((r/N)L_N(\tau_N;s)\to0\), uniformly for \(s\) in compacts of \((0,\infty)\). This includes \(|\kappa_N|=O(N/r)\), with no condition \(\kappa_N^2 r^2/N\to0\). It does not assert \(L_N\to0\).
2. Pick an eigenvalue label \(I\) uniformly from the *actual* perturbed spectrum, with angles \(\theta_j\); write brackets for the principal angular difference. If \(\kappa_N\to\kappa\in\mathbb R\), the random **weighted neighbor measure at the mean-spacing scale**
   \[
   \frac rN\sum_{j=1}^N\delta_{N[\theta_j-\theta_I]}
       \ \Rightarrow\  \mathcal N(-\kappa X,\kappa^2\sigma^2),
   \qquad X\sim\mathcal N(0,\sigma^2)                                      \tag{P}
   \]
   in the vague topology. This is the **law of a random measure**, not merely its expectation (which is \(\mathcal N(0,2\kappa^2\sigma^2)\)). Deleting the anchor changes each bounded test by \(O(r/N)\). At \(\kappa=0\) the limit is \(\delta_0\). When \(\kappa\ne0\), for a fixed positive-length interval the scaled actual neighbor count converges in law to its mass under this randomly shifted Gaussian; the unscaled count tends to infinity in probability.
3. On the coarser clock-spacing scale, if \(a_N\to a\in\mathbb R\),
   \[
   \frac rN\sum_j\delta_{r[\theta_j-\theta_I]}
      \ \Rightarrow\ \sum_{k\in\mathbb Z}\mathcal N(2\pi k-a X,a^2\sigma^2).
                                                                          \tag{C}
   \]
   At zero this is the deterministic clock comb. For \(a\ne0\) its Gaussian periodic density is shifted by one random anchor, common to every term. It describes a coarse density, not individual mean-scale gaps when \(a\ne0\).
4. If \(a_N\to0\), the unweighted mean-scale process about an independent uniform origin tends vaguely in probability to the empty process. About a uniform particle, each fixed number of consecutive forward mean-scale gaps tends jointly to zero in probability. No such collapse is asserted at a nonzero limiting \(a\). The empty-process mechanism also follows from FM-002's near-scalar return; relate it to, rather than replace, the [existing finite Pell covering](pell_microscopic_window.md).

### A simultaneous matching, with two different norms

Let \(A=A_N\), \(M=M_N\) (globally rotated to \(M^r=I\)), \(Q=r^{-1}\sum_{j<r}\operatorname{Ad}_M^j A\), \(G=\sum_{j<r}(r-1-2j)\operatorname{Ad}_M^j A/(2r)\). Set \(W=e^{-itG}U_N(\tau_N)e^{itG}\), \(V=e^{itQ}M\). The existing [finite-symbol normal form, (1)](../../supplement/fixed_map/design-return/finite_symbol_normal_form.md) gives normalized Hilbert--Schmidt error \(\|W-V\|_2=O(t^2/\sqrt r)\) with a constant depending only on the fixed symbol. Its [sparse-orbit extension](../../supplement/fixed_map/design-return/sparse_orbit_theorem.md) covers all odd \(r\ge39\); it is essential not to replace that statement by the prime-index case.

There is **also** an operator-norm bound \(\|W-V\|_{op}=O(t^2)\). In the cited normal form, (7) bounds \([G,A]\) and \([A,Q]\) in operator norm by \(O(1/r)\). For \([G,Q]\) use the displayed Weyl sum immediately before (8), using \(\|\sum_j c_j T(v_j)\|_{op}\le\sum_j |c_j|\le r/2\) instead of orthogonality. The bound (6) on \(\gamma\) sums over all relative lags to \(12\pi\|v\|_1\|w\|_1\); hence \(\|[G,Q]\|_{op}\le6\pi F_1^2\). The same two unitary Duhamel comparisons (9) now give the claimed error, for every real \(t\).

For completeness these two bounds hold for the **same matching** of eigenangles. If \(\|WV^*-I\|_{op}<1\), let \(H=-i\log(WV^*)\) be the Hermitian principal logarithm. Scalar chord/arc comparison gives \(\|H\|_{op}\le2\|W-V\|_{op}\) and \(\|H\|_2\le2\|W-V\|_2\). Continue the eigenangles of \(e^{iuH}V\) along \(0\le u\le1\). Their instantaneous derivatives, counted in a repeated eigenspace \(P\), are the eigenvalues of \(PHP\): restrict the first-order derivative \(iH e^{iuH}V\) to that eigenspace; couplings across its spectral gap affect only second order. On a local eigenangle branch this also follows from the Hermitian matrix logarithm on separated arcs and one-parameter Hermitian perturbation. Continuous locally ordered angle lifts are Lipschitz, differentiable almost everywhere. At such times their maximum speed is \(\le\|H\|_{op}\) and the sum of their squared speeds is at most \(\mathrm{Tr}H^2\), by orthogonal block compression. Integration and Cauchy--Schwarz give lifts of the displacements \(e_{li}\) with
\[
 \max|e_{li}|=O(t^2),\qquad
 \left(N^{-1}\sum_{li}|e_{li}|^2\right)^{1/2}=O(t^2/\sqrt r).
\]
Only spectral multisets are compared; this makes no claim about individual eigenvectors.

Let \(x_{li}\) be the eigenvalues of \(\sqrt r Q\) in clock level \(l\), with multiplicity \(n_l=N/r+O(N^{1/3})\). For nonzero \(t\) write the matched actual angles modulo \(2\pi\) as \(2\pi l/r+(t/\sqrt r)y_{li}\). Then
\[
 \max|y_{li}-x_{li}|=O(|a_N|),\qquad
 \left(N^{-1}\sum |y_{li}-x_{li}|^2\right)^{1/2}=O(|t|).
\]
From the uniform all-fixed-moment convergence within **each** unperturbed level in the [crossover proof](pinned_abel_crossover.md), the empirical \(x\)-laws tend uniformly to \(\gamma=\mathcal N(0,\sigma^2)\). For bounded \(a_N\) the actual colored \(y\)-laws \(\mu_l\) have uniformly bounded fixed absolute moments. Their bounded-Lipschitz distances from \(\gamma\) tend to zero **in average over levels**: compare the paired \(x,y\) samples using Cauchy--Schwarz and \(rn_l/N=1+o(1)\). If \(a_N\to0\) this convergence is uniform in all levels by the maximum bound. The colors are bookkeeping from a matching; they need not be uniquely recoverable from a measured phase, and are not an assumed symmetry decomposition of \(U_N\). When \(t=0\), angle formulas with zero coefficient can simply use the \(x\)-labels.

### From cloud control to full Abel and local measures

For a fixed clock offset \(k\), average over all \(l\) the product laws \(\mu_{l+k}\otimes\mu_l\). They tend weakly to \(\gamma\otimes\gamma\) since both factors' bounded-Lipschitz errors tend to zero in average and the moments give tightness. Rank factors \(rn_l/N\) tend uniformly to one. The levels of two labels have centered angular separation
\[
  [\,(2\pi k+a_N(y'-y))/r\,].
\]
Here take the symmetric representatives \(|k|\le(r-1)/2\). On the event \(|a_N(y'-y)|\le\pi |k|\), the circular absolute separation is \(\ge\pi |k|/r\), even at the edge \(|k|\simeq r/2\). The complementary probability within each level pair is \(O_p((1+|k|)^{-p})\) for \(k\ne0\) and any fixed \(p\ge2\), uniformly in bounded \(a_N\). Thus distant levels can be summed: for Abel the normalized kernel \(P_q/(2N)\) is uniformly bounded, and on the first event it is \(O_K(r^2/(N^2 k^2))\). The sum over \(|k|>J\) is \(O_{p,K}(J^{1-p}+r^2/N^2)\); the pair normalization here is \((r/N^2)\sum_l n_l n_{l+k}=1+o(1)\) per offset. For compact clock-scale tests the same tail bound applies after bounding by the probability of the complementary event once \(\pi|k|\) is outside the support.

For the escape assertion pass to any subsequence with \(a_N\to a\). At fixed \(k\) restrict first to bounded \(y,y'\). If \(a\ne0\), outside a small neighborhood of \(y'-y=-2\pi k/a\) the normalized Poisson kernel tends uniformly to zero since \(N/r\to\infty\); that neighborhood has arbitrarily small limiting product mass since the Gaussian difference has no atom. If \(a=0,k\ne0\) there is no such center. For \(k=0\) and \(a=0\), the microscopic argument is \(\kappa_N(y'-y)\), so \(|\kappa_N|\to\infty\) gives vanishing off the same small neighborhood of zero. Uniform tightness restores the tails. The preceding offset bound and compactness in \(s\) prove 1.

For (C), condition on the anchor level \(l\) and its coordinate \(y\). For any finite list of offsets, all neighboring \(\mu_{l+k}\) approach \(\gamma\) in probability for a randomly sampled anchor level, while the anchor coordinate converges in law to \(X\sim\gamma\). Integrating a continuous compact test against level \(l+k\) therefore gives, jointly for finitely many offsets and tests, its integral at \(2\pi k+a(X'-X)\), with \(X'\sim\gamma\) integrated out. Uniformity for the compact set of translations follows from uniform continuity and tightness. The distant-level estimate controls the expected test tails, hence tails in probability; this proves vague convergence in distribution of the random measures. With finite \(\kappa\), \(a_N\to0\), and the actual phases lie in disjoint arcs of width \(O(|t|)=O(\sqrt r/N)\) about their matched levels (\(\|Q\|\le\|A\|\)). No other level enters a bounded mean-scale test about an anchor. Within its own level the coordinate difference is exactly \(\kappa_N(y'-y)\), and \(rn_l/N\to1\); the same argument gives (P). The limit has positive mass on every positive-length interval if \(\kappa\ne0\), and no mass on interval boundaries, proving the unscaled count assertion.

Finally, when \(a_N\to0\), keep bulk coordinates \(|y|\le J\). They lie in \(r\) arcs of total angular length at most \(2J|a_N|\). A uniform mean-scale window of bounded length meets these arcs with probability \(O(J|a_N|+r/N)\). The probability of meeting an outlier is at most the expected number of outlier labels in the random window, \(O(J^{-2})\) by the moment bound and rotation averaging. First let \(N\to\infty\), then \(J\to\infty\), proving 4's empty-process assertion. For ordered actual gaps \(g_i\) in radians and a window of length \(b/N\), its occupancy probability is exactly \((2\pi)^{-1}\sum_i\min(g_i,b/N)\), also with multiplicities. It bounds \(b/(2\pi)\) times the fraction with \(Ng_i\ge b\) from below. Thus each forward gap after a uniform label tends to zero on the mean scale; cyclic stationarity and a finite union bound give the joint assertion. All microscopic conclusions here concern varying coupling; the [exact finite gap plateau](pell_physical_gap_plateau.md) separately retains the prescribed positive coupling.

### A bounded ordinary microscopic test even when the broadening does not vanish

If \(a_N\to a\ne0\), and an interval has unfolded length \(L>0\), its void probability about an independent uniform origin obeys
\[
 \liminf \Pr\{\text{empty}\}\ \ge\ \int_{-\pi}^{\pi}(1-L\rho_a(x))_+\,\frac{dx}{2\pi},
 \qquad \rho_a(x)=2\pi\sum_{k\in\mathbb Z}
  \frac{e^{-(x-2\pi k)^2/(2a^2\sigma^2)}}{|a|\sigma\sqrt{2\pi}} .
\]
In particular for **all** \(|a|\le1\), including zero, a window of one mean spacing has limiting lower void bound **greater than 0.53**, whereas its Sine₂ void probability is at most \(1/2\). This is an explicit unweighted, bounded microscopic test in a varying-coupling regime. The broader exclusion of an ergodic Sine₂ limit from a nonvanishing sublinear-time trace is not claimed new.

Indeed, for the number \(C_N\) of eigenangles in \([\Theta,\Theta+2\pi L/N]\) and continuous \(0\le f\le1\) on the clock circle, rotating the origin gives
\[
 \mathbb E[f(r\Theta)C_N]
   =L N^{-1}\sum_j f(r\theta_j)+O(L\,\omega_f(2\pi Lr/N)).
\]
Use the same global scalar normalization as for the clock. The folded phase measure converges to the wrapped Gaussian of variance \(a^2\sigma^2\) by the existing [FM-002 full-symbol return theorem](fixed_model_pell_crossover.md). Since \(f1_{C_N=0}\ge f-f C_N\), passing to the limit and maximizing over \(f\) proves the stated inequality. There is no assumption of uniform integrability of the original counts.

For the explicit unit-window bound one may approximate the indicator \(6/5\le |x|\le\pi\), a continuity set at \(a\ne0\). For \(Z\sim\mathcal N(0,a^2\sigma^2)\) and \(b=6/5\) this gives \(1-b/\pi-\Pr(|Z|\ge b)\), because wrapping only decreases the absolute centered angle. If \(0<|a|\le1\), the elementary Gaussian tail bound obtained by one integration estimate is at most
\[
 \frac{2\sigma}{b\sqrt{2\pi}}e^{-b^2/(2\sigma^2)}
 < \frac{2(643/1000)}{(6/5)(5/2)}\frac9{50}.
\]
Here \(\pi>25/8\), \(\sigma^2<5/12\), \(\sigma<643/1000\), \(b^2/(2\sigma^2)>216/125\), and the degree-five positive Taylor polynomial for \(e^{216/125}\) exceeds \(50/9\). The resulting lower bound is \(1-48/125-(1286/3000)(9/50)>0.53\). At \(a=0\) void tends to one by 4. For Sine₂ the unit count has mean one and variance at most one by the determinantal two-point formula; Cauchy--Schwarz gives occupancy at least \(1/2\) and the displayed strict separation.
