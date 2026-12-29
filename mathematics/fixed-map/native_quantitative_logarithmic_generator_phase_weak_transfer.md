# Explicit logarithmic actual generator-phase weak transfer by quantitative native spectral arcs

**Registry:** BGS-TRACE-1978. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Quantitative structural extension.** Retain the exact literal native \(N=41^n\), \(\tau=10^{-80}\), \(U_N=e^{iN\tau A_N}M_N\), and its exact generator eigenbasis. The earlier high-rank diffuse generator-phase theorem allows a slowly diverging super-Planck amplitude \(a_N/N\) using TRACE1447/1450 qualitative diffusion. We obtain an explicit logarithmic phase window by using the already proved quantitative short/all-start estimate of TRACE1380 together with a direct fixed-old-arc duality bound for the moving stationary commutant. For independent centered phases this avoids the high-rank exceptional-subspace loss completely. This is a new application of TRACE1380, not a new return or arc-escape bound. The scalar native parameter critical window is already known (TRACE1477/1571); the present new scope is arbitrary independent or covariance-controlled generator-diagonal phases in the same exact left phase family. All conclusions are weak local-law and bounded DLR residual transfer, not original canonical squared-trace or positive pair tightness.

Write \(Q_N=\operatorname{Ad} U_N|_{I^\perp}\), \(P_N\) for the orthogonal projection onto centered diagonal matrices in the exact generator basis, and \(\|X\|_{2,N}=N^{-1/2}\|X\|_{\rm HS}\). There are fixed positive constants c,C and \(L_N=\lfloor c\log N\rfloor\) such that, for the fixed positive operator
\[
  \Pi_N=1_{\{|\lambda-1|\le 1/L_N\}}(Q_N),\qquad
                   M_N^{\rm arc}=P_N\Pi_N P_N ,
\]
regarded on the centered diagonal, one has
\[
                       \operatorname{Tr} M_N^{\rm arc}
                                    \le C N/L_N.                \tag{1}
\]
The name \(M_N^{\rm arc}\) here is a compression, not the bare metaplectic matrix \(M_N\).

**Theorem.** For any real diagonal generator phase D (in radians) with \(\|D\|_{\rm op}\le\epsilon_N\), consider the actual phase-family unitary \(V_N=e^{iD}U_N\). Subtract \(\bar d=\operatorname{Tr}D/N\) and put \(D^0=D-\bar d I\). There is a simultaneous real lifted eigenangle matching (including all degeneracies) with centered RMS displacement \(\sigma_N\) satisfying deterministically
\[
       \boxed{\quad \sigma_N\le
          \|\Pi_ND^0\|_{2,N}
                +2\epsilon_N L_N\|D^0\|_{2,N}.\quad}             \tag{2}
\]
In particular, for random bounded diagonal phases, with centered Euclidean second-moment matrix \(\Sigma_N={\mathbb E}[d^0(d^0)^{\mathsf T}]\) on the real centered diagonal coordinates (not necessarily centered in distribution), 
\[
 {\mathbb E}N\sigma_N
       \le \sqrt{N\operatorname{Tr}(M_N^{\rm arc}\Sigma_N)}
                            + C N\epsilon_N^2L_N .              \tag{3}
\]
For independent real entries of common mean zero bounded in absolute value by \(\epsilon_N=b_N/N\), possibly with non-identical laws, their centered covariance obeys \(\Sigma_N\le\epsilon_N^2 I\), so
\[
 \boxed{\quad {\mathbb E}N\sigma_N
              \le C\big(b_N/\sqrt{L_N}+b_N^2 L_N/N\big).\quad}    \tag{4}
\]
Consequently any \(b_N=o(\sqrt{\log N})\), including a diverging sequence, gives \(N\sigma_N\to0\) in probability and mean. After common scalar rotation is absorbed into the uniform origin, the annealed perturbed weak local point-process law and the original literal one are asymptotically identical in bounded-Lipschitz distance for a compatible vague metric. Every fixed bounded full circular DLR residual of TRACE1571 also differs by \(o(1)\). On the critical scale \(b_N=\kappa\sqrt{L_N}\), the upper bounds for bounded local Lipschitz tests are \(O(\kappa)+o(1)\), and for each fixed TRACE1571 residual \(O(\sqrt\kappa)+o(1)\), for fixed bounded \(\kappa\). These statements allow a vanishing-window transfer from such a structured actual phase ensemble if its weak law or residual can be evaluated; none is evaluated here.

There is an explicit deterministic high-dimensional version. For fixed \(0<\alpha<1\), let \(H_N\le P_N\) be the spectral projection of \(M_N^{\rm arc}\) onto eigenvalues ≤\(L_N^{-\alpha}\). Then \(\operatorname{rank}(P_N-H_N)\le C N L_N^{\alpha-1}\), and every allowed \(D^0\in\operatorname{ran}H_N\) has centered RMS bound
\[
          N\sigma_N\le C\big(b_N L_N^{-\alpha/2}
                                      +b_N^2 L_N/N\big).
\]
Thus \(b_N=o(L_N^{\alpha/2})\) suffices for deterministic weak and bounded residual transfer. Its real admissible directions before imposing the amplitude bound have codimension at most \(1+2 C N L_N^{\alpha-1}=o(N)\) inside the real generator-diagonal space (the scalar condition costs one and each complex exceptional orthogonality costs at most two). No smooth symbol in this high-dimensional perturbation is assumed.

## 1. Exact quantitative old-arc mass from TRACE1380

For each generator basis vector \(e_i\), TRACE1380's actual quantitative all-clock energy-diagonal arc escape provides its spectral probability \(\nu_i\) of \(U_N\) and, for every fixed \(C_0>0\),
\[
     \sum_i \sup_{|J|\le C_0/L_N}\nu_i(J)\le C_{C_0}N/L_N .
\]
This theorem is on the literal native map and is uniform in the exact generator eigenbasis. It follows there from logarithmic-time positive energy-bin returns and Fejér, with no individual energy-state WKB hypothesis. In the actual eigenvector-overlap Abel bridge, the full generator-diagonal spectral mass of \(\operatorname{Ad} U_N\) is
\(\sum_i\int\int\mathbf1_{\{z\bar w\in J'\}}d\nu_i(z)d\nu_i(w)\),
without any assumptions on eigenvalue multiplicity. For the gap chord arc \(|z\bar w-1|\le 1/L_N\), at every outer angle the inner set has arc length at most \(C_0/L_N\), with a fixed C0 for large N. Integrating each outer probability therefore bounds this mass by the displayed sum, at most CN/L_N. The centered diagonal compression \(P_N\Pi_NP_N\) is a positive contraction on the centered diagonal space; its trace is bounded by the full diagonal spectral mass, with the scalar contribution removed. This proves (1). In particular no positive unweighted microscopic pair-count cap is used, and this is a mesoscopic old-arc trace estimate already contained in TRACE1380, not a new estimate of long-clock returns.

## 2. Direct moving-commutant duality, no exceptional-orbit assumption

On the exact phase path \(U(s)=e^{isD}U_N\), \(0\le s\le1\), let \(Q(s)=\operatorname{Ad} U(s)|_{I^\perp}\) and \(\mathcal C_s\) its centered stationary orthogonal projection. Because
\[
           \|Q(s)-Q_N\|\le2\|U(s)-U_N\|\le2\epsilon_N
\]
on normalized HS, any unit vector x in the centered commutant of U(s) satisfies \(\|(Q_N-I)x\|\le2\epsilon_N\). By the old unitary spectral theorem, \(\|(I-\Pi_N)x\|\le2\epsilon_N L_N\). Therefore the two projection product norms obey
\(\|\mathcal C_s(I-\Pi_N)\|=\|(I-\Pi_N)\mathcal C_s\|\le2\epsilon_N L_N\), uniformly in s and every allowed D. For **every** centered operator X this implies
\[
        \|\mathcal C_s X\|_{2,N}
           \le\|\Pi_N X\|_{2,N}+2\epsilon_NL_N\|X\|_{2,N}.       \tag{5}
\]
Unlike the high-rank threshold proof, (5) preserves the actual quadratic spectral mass of the particular direction under the old *fixed* spectral projection, before estimating any covariance. No statistical independence of the moving \(\mathcal C_s\) and D is needed.

The exact finite-dimensional velocity matching lemma TRACE1953 §2, valid at repeated eigenvalues by local Hermitian logarithms and first-order compression on each degenerate block, gives a single absolutely continuous lifted matching along this path. Its a.e. centered RMS angular velocity is exactly \(\|\mathcal C_s D^0\|_{2,N}\) with the full commutant block compression. The derivative generator is D itself, and the scalar part shifts every angle by the same \(\bar d\). Minkowski integration of (5) at \(X=D^0\), independent of s, proves (2). In particular this argument does not require the perturbed arithmetic spectra or paths to remain simple.

## 3. Random covariance and explicit deterministic rank tradeoff

In the unnormalized Euclidean diagonal coordinate identification \(X=\operatorname{diag}(x)\), the normalized Hilbert--Schmidt norm satisfies \(\|\Pi_N X\|_{2,N}^2=N^{-1}x^* M_N^{\rm arc}x\) on centered coordinates. Thus even allowing arbitrary correlations of the bounded real diagonal phases,
\[
          {\mathbb E}\|\Pi_N D^0\|_{2,N}^2
             = N^{-1}\operatorname{Tr}(M_N^{\rm arc}\Sigma_N).
\]
The compression may be complex Hermitian; for real vectors the same second-moment trace formula holds. Jensen and \(\|D^0\|_{2,N}\le2\epsilon_N\) in (2) prove (3). For independent mean-zero entries with bounded variance \(\epsilon_N^2\), their Euclidean covariance before centering is diagonal ≤\(\epsilon_N^2 I\); orthogonal projection off the scalar preserves that upper bound. Apply (1) with \(\Sigma_N\le\epsilon_N^2 I\) in (3) and \(\epsilon_N=b_N/N\) to prove (4). In particular no exceptional-rank term is paid for the uniform perturbation direction, since the averaging is against the fixed old arc. The same proof applies to other correlated phase ensembles if \(\operatorname{Tr}(M_N^{\rm arc}\Sigma_N)\) is controlled as in (3).

For the deterministic statement, spectral truncation of the positive matrix \(M_N^{\rm arc}\), using trace (1), bounds the rank of eigenvalues greater than \(L_N^{-\alpha}\) by \(C N L_N^{\alpha-1}\). If \(X\in \operatorname{ran} H_N\), then \(\|\Pi_N X\|^2_{2,N}\le L_N^{-\alpha}\|X\|^2_{2,N}\). Substitution into (2) gives the stated deterministic rank/velocity tradeoff. Real centered directions satisfying any complex orthogonality condition have codimension at most twice its complex rank; this proves the real dimension assertion without requiring H_N to preserve the Hermitian involution.

The weak common-origin transfer follows by the exact prior coupling: for each fixed compactly supported C^1 test f the expected absolute difference of its local linear statistic is at most \(\|f'\|_1 N\sigma_N/(2\pi)\), as the matched unfolded shifts are \(N\Delta_j/(2\pi)\) and the uniform scalar shift cancels. Average over the actual phase ensemble and use (4); countable smooth tests and the prior compatible vague metric give convergence in bounded-Lipschitz distance. Both endpoint processes have exact intensity one, requiring no pair-moment uniform integrability. The actual bounded circular DLR residual comparison TRACE1571 is uniform over arbitrary matched finite spectra, with bound \(C\min(1,d^{1/2})\) for mean unfolded matching distance d; here \(d\le N\sigma_N/(2\pi)\). Jensen gives the stated transfer and critical-scale estimates for the residual, without asserting a Gibbs identity for the phase ensemble. Normalized complex trace differences at clocks O(N) also obey the same O(Nσ) bound after common scalar shift; no canonical squared-trace inference follows.

## 4. Remaining quantitative limitation

The explicit logarithmic window is a true enlargement of the previously qualitative slowly super-Planck independent-generator-phase regime, not of the already known scalar critical corridor. It remains far below generator phase size \(N^{-1/2}\) needed to randomize generic isotropic dense path charges. For the independent centered bounded phase ensemble in (4), even at \(b_N\asymp\sqrt{\log N}\), the exact static charge multiplier of the companion to TRACE1953, §2, differs from one by at most \(C b_N^2 K_N/N=O(K_N\log N/N)\) when the maximum absolute net charge \(K_N\) is bounded by a fixed polylogarithmic power of \(N\), on fixed Heisenberg bands, so generic low-charge pathwise filtering still gives almost no change. Neither (1) nor (5) supplies the required positive weighted microscopic overlap cap O(1): (1) remains O(N/log N). Also the small-density score in weighted Dyson integration by parts is not controlled by merely showing \(N\sigma_N\to0\). To evaluate the now explicitly transferable independent phase ensemble one must still prove an actual bounded DLR residual or other weak-law characterization with the native phase structure. No such evaluation or fixed-pin BGS conclusion is asserted.
