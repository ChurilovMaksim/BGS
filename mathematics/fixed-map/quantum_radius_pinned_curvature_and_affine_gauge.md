# Literal quantum-radius pinned curvature and the affine gauge term

**Claim:** `BGS-TRACE-1091`.

Original fixed \(U=KM\) with \(K=\exp(iN\tau A)\), \(N=41^n\), \(\tau=10^{-80}\). All traces normalized. This calculation narrows, but does not close, the direct pinned \(q_m\) target. There is no comparison spectrum or introduced noisy observable.

## 1. Quantitative scalar readout in the second translated-pulse derivative

Fix a coordinate unit vector \(k\in\{(1,0),(0,1)\}\) and use the smooth continuous translated midpoint generator \(A_s=\operatorname{Op}_N(g(\cdot+sk/N))\). Let \(K_s=\exp(iN\tau A_s)\), \(B_s=K_sK^*\), and \(f(s,m)=\operatorname{tr}_N(B_s U^m)\). The relevant fixed-radius family \(s\) is bounded independently of N; at grid s integers this is the exact original one-defect trace with that translated relative kick at its chosen date.

Exact Duhamel gives
 \(\partial_s B_s=i R_s B_s\), where
 \[
 R_s=\tau\int_0^1\operatorname{Ad}(\exp(iuN\tau A_s))\,
          \operatorname{Op}_N(k\cdot\nabla g(\cdot+sk/N))\,du .
 \]
Here \(R_s\) is self-adjoint and \(\operatorname{tr}_N R_s=0\) exactly for N larger than the fixed generator frequency support. Fixed-time Egorov gives \(R_0=\operatorname{Op}_N(r_{k,\tau})+O_{k,\tau}(N^{-1})\), where \(r_{k,\tau}\) is the corresponding real averaged derivative transported by the time-u literal kick, including the factor \(\tau\). Its exact variance is \(\sigma_{k,\tau}^2=\int r_{k,\tau}^2\). The coordinate fundamental of \(\tau k\cdot\nabla g\), and the fixed short-kick derivative margin, give \(\sigma_{k,\tau}^2\ge c_k\tau^2>0\). Its area mean is zero by flow area preservation.

Moreover \(\|\partial_s R_s\|\ll_{k,\tau} N^{-1}\) on fixed compact s intervals. For detail differentiate the integrand: the symbol of the differentiated insertion has another factor \(1/N\), and differentiating the conjugating kick yields a commutator with its self-adjoint velocity \(\tau\int_0^u\operatorname{Ad}(\exp(ivN\tau A_s))\operatorname{Op}_N(k\cdot\nabla g_s)\,dv\). Both this velocity and the conjugated insertion have smooth principal symbols with uniform \(O(N^{-1})\) errors by fixed-time Egorov, so their commutator has norm \(O(N^{-1})\) by ordinary Weyl product calculus. This is not a Duhamel estimate of the long product at a new coupling.

At s=0 one now has the exact equations
 \[
 f'(0,m)=i\operatorname{tr}_N(R_0 U^m),\qquad
 f''(0,m)=\operatorname{tr}_N((iR'_0-R_0^2)U^m).
 \]
The actual fixed-observable centered projection onto the Floquet commutant has normalized HS norm \(O((\log N)^{-1/2})\), from the known ordinary logarithmic Egorov dephasing. Apply it separately to \(r_{k,\tau}\) and \(r_{k,\tau}^2-\sigma_{k,\tau}^2\), using \(R_0^2=\operatorname{Op}_N(r_{k,\tau}^2)+O(N^{-1})\). Uniformly over **all signed m**, this yields
 \[
 f'(0,m)=O_{k,\tau}((\log N)^{-1/2}),\qquad
 f''(0,m)=-\sigma_{k,\tau}^2 q_m+O_{k,\tau}((\log N)^{-1/2}+N^{-1}).
 \]
It holds in particular at either sign of every exact Pell return \(m=jT\). Thus the first nonzero scalar-sensitive derivative of a centered translated defect is quadratic, and any independent upper \(o(1)\) on that curvature at the actual rare clock would give \(q_{jT}\to0\). Linear Ward identities are blind to an order-one coherent scalar. Differentiating the near-id smooth insertion only, not the long return, is the point of this observation.

For the literal grid defect one may instead avoid derivatives: \(f(1,m)+f(-1,m)-2q_m=\big(2\Re\widehat p(k/N)-2\big)q_m+o(1)\), by the exact frame profile and fixed-observable dephasing. The real coefficient tends to \(-\sigma_{k,\tau}^2+O(\tau^4)\) by the smooth small-phase cosine expansion (the principal scalar response is \( \int e^{is r_{k,\tau}}\) for fixed s); it is strictly negative. It is not independently known that this actual centered difference tends to zero at a designated long clock.

## 2. Why affine translation gauge is not that independent estimate

For the grid Weyl \(D_k\), exact algebra in the stated cocycle gives
 \[
 D_k^* U D_k = e_N(-\sigma(k,Sk)/2)\ K_{k/N}\, D_{(S-I)k}\, M .
 \]
Thus the simultaneous gauge-translation Ward invariance is an identity for a translated kick **and a compensating affine Weyl insertion** \(D_{(S-I)k}\) at every physical step, not for the single \(B_s\) in §1. At a unit grid coordinate \(k\ne0\), \(S-I\) is invertible modulo \(41^n\), so this compensating Weyl grade is primitive and its eigenvalues run through the Nth roots up to a common phase. In particular its normalized HS distance from any scalar unitary is \(\sqrt2\); its small classical displacement \(O(1/N)\) is not a small quantum norm. This explains why one cannot drop the affine term in a fixed-radius translated Ward proof or identify the exact conjugacy endpoint with the isolated defect curvature. If all *interaction-frame* factors are translated by a common grid D at a Pell return, their trace is indeed unchanged, but their laboratory shifts are \(S^{-j}k/N\) and most are not at quantum radius. An invariant sum over all those first/second variations does not estimate the single radius response in §1.

Similarly, at \(m=jT\), \(M^m\) is scalar and an arithmetic one-shore defect expansion sees exactly the net-zero coherent kick coefficient. Bare metaplectic trace cancellation cannot estimate this line. Any proof via it must retain the actual long translated coefficient, or prove a nontrivial independent curvature estimate as in §1. No direct pinned \(q_m\) or positive two-hop \(P_m\) upper is established here.

## 3. Continuous two-translate extension of the commutant profile

The single-relative-kick projection argument is established in the [deterministic profile](literal_one_defect_profile_and_commutant_dephasing.md).

Write \(\Pi_U\) for the normalized-Hilbert–Schmidt orthogonal projection onto the full commutant. The same argument also gives, for actual translated midpoint kicks at any two **real** torus positions z,w,
\[
 \sup_{z,w}
 \|\Pi_U(K_zK_w^*-\operatorname{tr}_N(K_zK_w^*)I)\|_{2,N}=o(1).
\]
For \(d(z-w)\ge\eta\), classical translation conjugacy carries the relative canonical map to the previously analyzed \(R_{z-w}\), so it retains a fixed point and is nonidentity. This uses only classical translations, never a fractional Weyl unitary on the fixed Hilbert space. Its noncommutation with any power of native F follows by the classical centralizer argument of Section 1 of the deterministic profile linked above. With \(z=w+d\alpha\), parameter Duhamel gives the symbol \(b_{0,w,\alpha}\), which is the classical translate of \(b_{0,0,\alpha}\); its fundamental magnitudes and analytic norms are unchanged uniformly in w. The commutator first derivative \(b_{0,w,\alpha}\circ F^{-r}-b_{0,w,\alpha}\) is nonconstant by transitivity as before. Compactness in both w and α establishes the same high-conductor core estimate. On the bounded-radius residual \(N(z-w)\) lies in a fixed compact set of real directions; the small parameter symbol exponential is a compact smooth family uniformly in w. The ordinary fixed-symbol centered commutant dephasing extends by an arbitrary finite epsilon-net in this compact family, so the centered projection error remains uniform. This proves the asserted full pair-overlap extension, hence the analogous scalar readout against any commutant test with bounded normalized HS norm. This does not evaluate the scalar overlap, actual q, or a many-defect remainder.
