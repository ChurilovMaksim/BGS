# A genuine simple-spectrum super-Planck rounding obstruction to the weighted overlap cap

**Companion to BGS-TRACE-1970.** Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Scope.** This strengthens the earlier nonnative Planck-rounding countermodel specifically at the eigenvector-intensity weighted overlap target. The construction retains all previously established robust affine/marked/raw and static repeated-sector gaps and the actual high-rank microscopic diffusion property, yet its positive weighted overlap cap diverges. It is not a counterexample to the literal fixed native unitary, whose exact generator kick-phase family is not preserved.

Keep the exact literal \(U_N\), its exact generator eigenbasis, all fixed coordinate labels and projectors, and the centered generator-diagonal projector \(P_N\), with its actual high-rank subprojection \(H_N\) of TRACE1447/1450. For every fixed radius C its actual centered adjoint \(Q_N=\operatorname{Ad}U_N|_{I^\perp}\) satisfies
\[
 \sup_{|\zeta|=1}\|H_N 1_{|\lambda-\zeta|\le C/N}(Q_N)\|\to0,
                      \qquad \operatorname{rank}(P_N-H_N)=o(N).
\]
Choose \(R_N\to\infty\), \(R_N\le\sqrt N\), slowly so that its uniform arc overlap \(\beta_N\) at radius \(R_N/N\) still tends to zero. Choose \(a_N=\min(R_N^{1/2},N^{1/4})\to\infty\). Then \(a_N/R_N\to0\), \(a_N/N=o(N^{-2/3})\). Set \(d_N=\lfloor N/a_N\rfloor\), so \(d_N\to\infty\) and \(N/d_N\sim a_N\).

Use the same orthonormal spectral basis \(U_N=S\operatorname{diag}(e^{i\theta_j})S^*\). Round each phase to a nearest \(d_N\)-th root \(e^{2\pi i h_j/d_N}\), and define
\[
 V_N=S\operatorname{diag}
                  (e^{2\pi i h_j/d_N+i t_N j/N^3})S^*,
                         \qquad t_N\in\{1,2\}.
\]
As in the reviewed simple-spectrum Planck decoration, distinct labels sharing a root acquire distinct phase shifts, and different roots remain separated by at least \(2\pi/d_N-2/N^2>0\). Thus \(V_N\) has simple spectrum. It commutes with \(U_N\), and
\[
                  \|V_N-U_N\|\le\pi/d_N+2/N^2=O(a_N/N)
                                           =o(N^{-2/3}).
\]
The two possible decorations differ by a non-scalar ratio, so select one whose ratio to U is non-scalar. The earlier exact generator-phase family rigidity (a commuting diagonal generator ratio must be scalar by the native stochastic singular gap) shows this model is outside the actual generator-diagonal phase family. All previous robust norm gap estimates, including marked affine designs and raw κ, the actual equal-offset \(P_-\) endpoint \(N^{-2/3}\) gap, and static same-label gap, survive: their perturbation estimates are O(\(\|V_N-U_N\|\)) with constants depending on fixed tape degrees, and the centered static interior retains its strict gap. The generator-basis one-step maximum entry retains a fixed polynomial upper bound, since the norm perturbation is O(N^-3/4).

The actual H_N microscopic overlap property also survives unchanged. Put \(\widetilde Q_N=\operatorname{Ad}V_N|_{I^\perp}\). For every fixed L and unit x in a \(\widetilde Q_N\) arc of radius L/N around \(\zeta\),
\[
 \|(Q_N-\zeta)x\|\le(L+C a_N)/N.
\]
Use the old arc of radius \(R_N/N\) and its spectral tail to get uniformly
\[
       \|H_Nx\|\le\beta_N+(L+C a_N)/R_N\to0 .
\]
This is exactly the same high-rank microscopic diffusion condition, with the same exceptional subspace. Thus the TRACE1450 unconditional static signed and positive Abel transfer and TRACE1451 fixed finite-memory comparison continue to hold by their same unitary, gap, weighted microscopic mass and polynomial maximum-entry hypotheses, as in the previous decorated rounding proof. Exact generator phase factorization is **not** asserted.

Now let \(n_h\) be the number of rounded phases with root index h. Let \(p_{ij}=|\langle e_i,\psi_j\rangle|^2\) in the unchanged spectral basis; the weighted overlap Gram \(C_{jk}=\sum_i p_{ij}p_{ik}\) is exactly unchanged, but their angular gaps are now different. All eigenangles in the same rounded root cluster have pair difference at most \(2/N^2\), inside a fixed microscopic chord arc \(1/N\) for large N. By nonnegativity and Cauchy--Schwarz,
\[
 \begin{split}
 \widetilde\mu_N\{|z-1|\le1/N\}
 &\ge\sum_h\sum_{j,k:\,h_j=h_k=h}C_{jk}\\
 &=\sum_h\sum_i\left(\sum_{j:\,h_j=h}p_{ij}\right)^2\\
 &\ge N^{-1}\sum_h n_h^2
       \ge N/d_N\sim a_N\longrightarrow\infty .                \tag{1}
 \end{split}
\]
Here \(\sum_i\sum_{j:\,h_j=h}p_{ij}=n_h\); the last Cauchy uses at most d_N occupied roots. This requires no eigenvector localization, stochastic independence, or assumed spectral crowding. Scalar subtraction costs just one. By the exact positive overlap Abel criterion, the central normalized weighted Abel trace also diverges, while the weaker native diffuse property \(o(N)\) still holds.

There is also a direct weak-law failure stronger than the fixed-spacing Planck lattice comparator. In unfolded units the rounded root centers lie on a lattice of spacing \(N/d_N\sim a_N\to\infty\), and every decorated cluster lies within \(1/(\pi N)\) of its root center. On the unfolded circle of length N, for a uniform common origin the probability that a fixed bounded interval J of length L contains any point is at most
\[
          \frac{d_N}{N}\left(L+\frac{2}{\pi N}\right)
                    =O((L+1)/a_N)\longrightarrow0 .
\]
Indeed for each root center the offending origins lie in the translate of J enlarged by the cluster's width; their union has length at most the sum, irrespective of how many labels occupy that cluster. For every fixed compact window the local point count is therefore zero with probability tending to one. The common-origin weak point-process law converges to the empty configuration, even though its exact intensity equals one for every N (the rare clusters carry the missing expectation). This follows by the same count-window coupling or by the bounded continuous compact-test topology, with no uniform integrability assumption. It is not a weak Sine₂ law.

There is even divergent full canonical resonance despite simple spectrum. For any positive multiple m of d_N in a fixed bounded Heisenberg band, all undecorated root phases disappear, and
\[
               \|V_N^m-I\|\le2m/N^2=O(1/N),
                          \qquad |\operatorname{Tr}V_N^m|/N\to1
\]
uniformly over those clocks. In a closed interval strictly inside the canonical weight's positive support, there are \(\Theta(N/d_N)=\Theta(a_N)\) such multiples, and the weight \(w(m/N)=16(1-4|m/N-3/2|)_+^2\) is bounded below by a positive constant there. All terms are nonnegative, so \(N^{-2}\sum_m w(m/N)|\operatorname{Tr}V_N^m|^2\to+\infty\). Its exact centered stationary multiplicity remains N−1 by simple spectrum; the robust TRACE1450 static transfer therefore also yields divergence of the full nonstationary static weighted trace after subtracting the finite limiting pedestal \(8/3\). All previously selected repeated static full-label masks are still deleted by the stable complex-square norm gap.

**Conclusion.** Even genuine unitary models arbitrarily close at the super-Planck scale \(a_N/N\) can preserve the entire set of robust fixed-order marked/static gaps, polynomial entry bounds, generator-diagonal high-rank microscopic diffusion, and exact static reduction, while their actual weighted two-eigenvector microscopic mass and canonical deterministic trace diverge. Thus these stable data alone cannot upgrade the weighted \(o(N)\) mass of TRACE1450 to the O(1) mass needed for the positive overlap Abel criterion. The model explicitly leaves the exact generator phase family; a successful stronger native estimate must exploit such additional structure or information not shared by this family of perturbations. No claim is made about the unresolved actual literal weighted return average or BGS limit.
