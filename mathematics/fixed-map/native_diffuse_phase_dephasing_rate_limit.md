# Quantitative limits of the present microscopic-diffusion proof for diffuse phase dephasing

**Registry:** BGS-TRACE-1959. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Scope.** This is a rate analysis of the available rigorous proof mechanism and a synthetic isotropic-charge obstruction. It is not a universal impossibility theorem for the literal coherent path law or for spectral stability at larger noise. The native high-rank phase-family theorem works with an arbitrarily slowly diverging \(a_N/N\); the exact static charge filter identifies why stronger noise can matter. We now state what substantially stronger diffusion/covariance information would be required to reach generic dense-charge dephasing of order \(N^{-1/2}\) in generator phases.

## 1. The underlying native theorem is qualitative, and the single-cut proof has a structural rate ceiling

The precise input is TRACE1447, [native collective compactness and regular-energy transitions](https://github.com/ChurilovMaksim/BGS/blob/main/mathematics/fixed-map/native_collective_compactness_regular_energy_transitions.md), specifically its fixed-iterate regular-slab compactness and final essential spectral testing sections, used by TRACE1450. For every fixed finite list of Fourier iterate frequencies d it deletes a finite exceptional energy list, works on fixed regular slabs, and supplies collective finite-rank approximants at any *fixed* precision. The simultaneous regular subspace and its microscopic spectral subprojection are obtained by choosing the frequency cutoff and then the precision **sufficiently slowly**; no rate in the iterate number, slab width, compactness rank, or N is proved. In particular it does not supply polynomial lower bounds on the usable arc radii or polynomial upper bounds on overlap errors and exceptional ranks. The earlier theorem's qualitative conclusion is enough for the slow sequence in the diffuse-phase rigidity theorem but not the power scales below.

Keep the exact native centered diagonal \(P_N\), its high-rank subprojection H_N with \(r_N=\operatorname{rank}(P_N-H_N)=o(N)\), and let
\[
  \beta_N=\sup_{|\zeta|=1}\|H_N 1_{\{|\lambda-\zeta|\le R_N/N\}}(Q_N)\|,
               \qquad 0<R_N/N\le2 .
\]
For diagonal phase amplitude \(\epsilon_N=b_N/N\), the single-old-arc residual proof gives uniform centered stationary overlap at most \(\beta_N+2C b_N/R_N\) under actual unitary perturbations \(e^{iD_N}U_N\) with \(\|D_N\|\le C b_N/N\). The integrated eigenangle and covariance estimates of the diffuse-phase theorem give, up to constants, the sufficient budget
\[
              b_N\beta_N+b_N^2/R_N+
                           b_N\sqrt{r_N/N}\ \longrightarrow0 . \tag{1}
\]
The rank term is for independent centered bounded diagonal phases (or their norm-controlled exceptional component); when the centered phase generator lies entirely in \(\operatorname{ran}H_N\), it is absent. This is an upper-bound criterion from that proof, not a necessary stability condition for all maps and phase experiments.

There is an unavoidable lower bound on **this uniform-in-center** arc overlap. For any unit vector x in the nonzero range of H_N and Haar \(\zeta\) on the circle, the unitary spectral theorem gives
\[
 \int\|1_{\{|\lambda-\zeta|\le R_N/N\}}(Q_N)x\|^2\,d\zeta
      =\frac2\pi\arcsin(R_N/(2N)).
\]
Indeed each eigenvalue's arc incidence under the uniform center has exactly this circular measure, independently of the eigenvalue. The left integrand is at most \(\beta_N^2\), since \(H_Nx=x\) and the two projections' product norms agree with their adjoints. Hence
\[
                         \beta_N^2\ge R_N/(\pi N).              \tag{2}
\]
Whenever the first two terms of (1) tend to zero, (2) forces
\[
 b_N^2R_N/N\to0,\qquad b_N^2/R_N\to0,
                  \qquad\text{and therefore}\qquad
           b_N^4/N\to0 .
\]
Thus the single-cut proof budget with uniform arc overlap cannot reach even phase amplitude of order \(N^{-3/4}\) (it needs \(\epsilon_N=o(N^{-3/4})\)), let alone \(N^{-1/2}\). At the latter amplitude \(b_N\asymp\sqrt N\), the exceptional-rank criterion in (1) also requires \(r_N=o(1)\), i.e. eventually zero, and its tail criterion would require \(R_N\gg N\), contradicting its nontrivial arc range. This is a limitation of the **proof estimate**, not a lower bound on the actual eigenangle motion. In particular (2) is not a lower bound on the overlap with the stationary commutant at a *single* center.

## 2. A hypothetical ideal multiscale diffusion bound still gives only an \(o(N^{-2/3})\) sufficient phase scale

For comparison suppose one had a far stronger, not currently proved, native estimate at center 1:
\[
 \|H_N1_{\{|\lambda-1|\le r\}}(Q_N)\|\le C\sqrt r
        \quad\text{uniformly for }\epsilon_N\le r\le2,          \tag{3}
\]
with C fixed. For any unit vector x fixed by a perturbed adjoint satisfying \(\|Q'_N-Q_N\|\le K\epsilon_N\), we have \(\|(Q_N-I)x\|\le K\epsilon_N\). The low arc of radius \(\epsilon_N\) contributes at most \(C\sqrt{\epsilon_N}\) to \(\|H_Nx\|\). On the dyadic ring \(2^j\epsilon_N<|\lambda-1|\le 2^{j+1}\epsilon_N\), the spectral theorem bounds its component of x by \(K2^{-j}\), while its projection onto H_N has norm at most \(C\sqrt{2^{j+1}\epsilon_N}\) by (3). Truncating the final ring at radius 2 has the same bound after a fixed adjustment of C. Summing the convergent geometric series over j gives
\[
                     \|H_N x\|\le C_K'\sqrt{\epsilon_N}.
\]
Thus even this idealized multiscale estimate substituted into the same actual velocity integration yields centered RMS displacement \(O(\epsilon_N^{3/2})\) when the centered phase generator lies entirely in \(\operatorname{ran}H_N\). It proves \(o(1/N)\) average angular motion when \(\epsilon_N=o(N^{-2/3})\). This estimate is an improved *sufficient* scale, not a statement that phase stability at larger amplitudes is impossible. In particular it does not reach generic-charge dephasing at phase amplitude \(N^{-1/2}\). TRACE1447 does not currently establish (3).

## 3. Covariance criterion for critical random generator phases

At the literal parameter let \(\mathcal C_N\) be the centered stationary orthogonal commutant projection in normalized HS, and \(P_N\) the centered generator diagonal. In Euclidean diagonal coordinates, independent real phase entries of common mean zero and variance \(\epsilon_N^2\) give the exact *initial* centered RMS velocity second moment
\[
     \mathbb E\|\mathcal C_N D^0\|_{2,N}^2
       =\frac{\epsilon_N^2}{N}
                      \operatorname{Tr}(P_N\mathcal C_N P_N).  \tag{4}
\]
Here D^0 is the scalar-centered diagonal matrix, and the trace on the right is the ordinary finite-dimensional operator trace on the centered generator diagonal; the complex orthogonal projection has the same covariance trace against real independent coordinates. This follows by the same covariance identity as the diffuse-phase theorem, with \(P_N\mathcal C_N P_N\) in place of its exceptional projection. At \(\epsilon_N\asymp N^{-1/2}\), this particular \(N^2\)-rescaled mean-square velocity quantity tends to zero only if \(\operatorname{Tr}(P_N\mathcal C_N P_N)=o(1)\). The existing weighted microscopic mass bound from TRACE1450 is merely \(o(N)\), not this much stronger estimate. The normalized HS projection bound does not alone give a comparable estimate at nonzero path times because the commutant then depends on the random phase perturbation. First-order velocity information is also not a necessary condition on integrated displacement; cancellations of velocities or different local-statistics mechanisms are not excluded.

If instead one constructs correlated diagonal noise supported in H_N, denote its centered Euclidean second-moment matrix by \(\Sigma=\mathbb E[d^0(d^0)^{\mathsf T}]\). A direct uniform stationary overlap estimate \(\eta_N\) throughout the actual phase path would give by Minkowski and Jensen
\[
   \mathbb E\,N\sigma_N\le N\eta_N
                         \sqrt{\operatorname{Tr}\Sigma/N}
                       =\eta_N\sqrt{N\operatorname{Tr}\Sigma}.
                                                               \tag{5}
\]
So with a nonvanishing total centered covariance budget \(\operatorname{Tr}\Sigma\gtrsim1\), weak local law transfer by this sufficient criterion requires \(\eta_N=o(N^{-1/2})\) (and more if the covariance grows). This calls for direct control of the stationary projection/actual spectral velocities, not merely uniform shrinking-arc overlap.

## 4. A synthetic isotropic-charge test shows why arbitrary correlations do not by themselves replace adequate variance

For comparison with the exact native charge filter, consider a **synthetic test law** on charge vectors, not asserted to be the native signed or positive path law. Take \(m\) independent uniformly chosen ordered distinct pairs \((i_t,j_t)\) in \(\{1,\dots,N\}\), and put \(b=\sum_t(e_{i_t}-e_{j_t})\in\mathbb Z^N\). Then \( \mathbb E b=0\) and exactly
\[
 \operatorname{Cov}(b)=\frac{2m}{N-1}\left(I-\frac{\boldsymbol1\boldsymbol1^T}{N}\right).
                                                               \tag{6}
\]
For one pair the diagonal second moment is \(2/N\) and the off-diagonal entries are \(-2/[N(N-1)]\), giving the formula; independence multiplies it by m. For any real random diagonal phase d, with arbitrary correlations among its coordinates but independent of this synthetic charge b, let \(\varphi(b)=\mathbb E_d e^{ib\cdot d}\). Its scalar component cancels exactly, and
\[
 \begin{split}
 \mathbb E_b |1-\varphi(b)|
 &\le \mathbb E_{b,d}|1-e^{ib\cdot d^0}|\\
 &\le \left(\frac{2m}{N-1}\mathbb E_d\|d^0\|_2^2\right)^{1/2}.
 \end{split}                                                     \tag{7}
\]
If also \(\mathbb E d^0=0\), the zero linear term and \(|e^{ix}-1-ix|\le x^2/2\) give the stronger upper bound \(m\,\mathbb E_d\|d^0\|_2^2/(N-1)\) for the left side. These are exact finite identities/inequalities; no central-limit approximation is needed.

At \(m\asymp N\), if \(\mathbb E\|d^0\|_2^2=o(1)\) then the average characteristic multiplier tends to one in mean absolute difference and in probability under this synthetic charge law, irrespective of correlations among phases. In particular \(\|d\|_\infty\le\epsilon_N=o(N^{-1/2})\) is insufficient to dephase almost all such isotropic test charges. Conversely this sufficient obstruction no longer applies when the centered covariance/second-moment budget is of order one or larger; it does not itself prove dephasing then. A correlated phase direction can certainly filter particular charges much more strongly if they have a large projection onto that direction. Whether the actual coherent native remainder concentrates on such directions is open and cannot be inferred from this synthetic isotropic test.

**Conclusion.** The current rigorous high-rank diffusion proof is purely qualitative, and the single-cut rate budget has a mathematical ceiling even under optimistic uniform center overlap. The ideal dyadic comparison improves the sufficient exponent but still falls short of dense-charge dephasing. Critical noise would require substantially finer actual stationary covariance/velocity information or a new weak-law stability mechanism. No universal barrier to larger structured perturbations is asserted, and no claim about the actual charge distribution is made from the isotropic negative test.
