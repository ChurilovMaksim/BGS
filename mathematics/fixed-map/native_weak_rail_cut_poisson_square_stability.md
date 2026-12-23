# Native weak-rail cut stability in microscopic Poisson-square norm

**BGS-TRACE-1060.**

For the original fixed \(\tau=10^{-80}\), \(N=41^n\), \(\ U=KM\). This gives a genuinely controlled comparison for an unbounded square intensity, rather than only continuous bounded local tests. It transfers, but does not establish, the desired native high-band estimate. TRACE-545 was an earlier arbitrary coordinate-defect deduction with kick-exponent norm at most \(c\log N/N\); the quadratic rail estimate below permits a growing \(N^{1/6}\) aperture whose defect can exceed that threshold, and explicitly controls the Poisson-square metric.

## 1. Cut generator, trace-norm tangent, and localization

The actual ordinary-midpoint generator \(A_N\) is diagonal \(V(x/N)\) plus cyclic nearest-neighbor bonds of magnitude \(|a((x+1/2)/N)|/2\), where \(a(q)= (1+\cos(14\pi q))(1-\cos(2\pi q))/100\). Its eight distinct quadratic zeros are \(q=0,(2j+1)/14\), \(j=0,\ldots,6\). Fix \(R\ge1\) and let \(P_R\) be the coordinate projection on the union of centered tubes of \(R\) mesh units about these rails. Remove all bonds incident to those sites, write \(\Delta A=A-A_{\rm cut}\), and use \(A_s=A-s\Delta A\), \(U_s=e^{iN\tau A_s}M\), \(s\in[0,1]\). The support \(P\) of \(\Delta A\) is contained in the tubes enlarged by one mesh unit, has rank \(O(R)\), and on each incident edge
\[
  |\Delta A_{xy}|\le C R^2/N^2,\quad
  \|\Delta A\|_{\rm op}\le C R^2/N^2,\quad
  \|\Delta A\|_1\le C R^3/N^2.
\]
Use that a directed matrix unit has nuclear norm one for the last bound. All trace/Schatten norms here are **unnormalized** unless the normalized trace \(\operatorname{tr}_N\) is written. For all \(v\in[0,1]\) let \(K_{s,v}=e^{ivN\tau A_s}\), and \(Z_v=\mathrm{diag}(e^{ivN\tau V(x/N)})\). Duhamel on the whole coordinate support gives
\[
 \|(K_{s,v}-Z_v)P\|_{\rm op}\le C\tau R^2/N:
\]
in its integral, \((A_s-V)Z_uP\) is supported on the incident weak bonds of the enlarged tubes, whose operator norm is \(O(R^2/N^2)\). The same holds for each vector column without any \(\sqrt R\) loss.

Write the relative tangent \(U_s'=iH_s U_s\). Up to the immaterial sign of deletion, \(H_s=N\tau\int_0^1 K_{s,v}\Delta A K_{s,v}^*\,dv\). Define its supported comparator \(H_s^{\rm loc}\) by replacing \(K_{s,v}\) with \(Z_v\); it is Hermitian and supported on P. Exact Duhamel and Schatten triangle yield
\[
 \|H_s^{\rm loc}\|_1\le C\tau R^3/N,\quad
 \|H_s^{\rm loc}\|_{\rm op}\le C\tau R^2/N,\quad
 \|H_s-H_s^{\rm loc}\|_1\le C\tau^2 R^5/N^2,\quad
 \|H_s-H_s^{\rm loc}\|_{\rm op}\le C\tau^2 R^4/N^2.
\]
In particular \(\|U_s-U\|_{\rm op}\le C\tau R^2/N\) and \(\|U_s-U\|_1\le C\tau R^3/N\). At the final cut \(K_{\rm cut}\) is exactly diagonal on \(P_R\) and has no couplings to its complement. One may retain the actual diagonal \(e^{iN\tau V(x/N)}\) or replace it in the rail tubes by its affine Taylor carrier there; the corresponding extra supported tangent has the same \(O(\tau R^2/N)\) operator and \(O(\tau R^3/N)\) trace norm, with identical ensuing estimates.

## 2. Short-track marginal arc bound uniform along the path

Take \(1\le R\le N^{1/6}\). For every normalized \(v\in\operatorname{ran}P\), and each positive \(m\le H=\lfloor\log N/(12\log200)\rfloor\), the actual short-entry theorem and unitary telescoping imply
\[
 |\langle v,U_s^m v\rangle|
 \le C R\,200^m/\sqrt N+C m\tau R^2/N .
\]
Indeed \(\|v\|_{\ell^1}\le\sqrt{\operatorname{rank}P}\), and compare \(U_s^m\) with the actual \(U^m\) in operator norm only for the perturbative error. The sum over these m is o(1) uniformly in s and v. The positive spectral probability \(\mu_{s,v}\) thus assigns at most \(C/\log N\) to every arc of length \(c/\log N\) by integrating the Fejér peak. The same arc cap holds for the unweighted actual spectral probability of \(U_s\): compare its short traces by \(|\operatorname{tr}_N(U_s^m-U^m)|\le m\|U_s-U\|_1/N\), and use either the original short trace bound or average the native short position entries plus this negligible term. Constants are uniform along the path.

The positive difference measure of each of these probabilities has the same translated arc cap. For any \(J\ge N\), a degree-\(2J\) Fejér kernel bounds
\(\sum_{|m|\le J}|\widehat\mu_{s,v}(m)|^2\le C(J/\log N+(\log N)^2/J)\). Indeed its coefficients inside \([-J,J]\) are bounded below, its sup is \(O(J)\), and outside the central \(1/\log N\) arc its value is \(O((\log N)^2/J)\). Summing at successive \(J\) of size \(jN\) gives for every \(a>0\)
\[
 \sum_m (m/N)^2 e^{-2a|m|/N}
                      |\widehat\mu_{s,v}(m)|^2\ll_a N/\log N .
\]
A supported Hermitian matrix's trace spectral measure is a signed sum of these local probabilities when diagonalized on P. The triangle inequality in the weighted \(\ell^2\) norm therefore gives the same square-root cap times \(\|H_s^{\rm loc}\|_1\), without an additional rank factor.

## 3. Stability for physical high trace energy and square UI

Let \(q_m(s)=\operatorname{tr}_N U_s^m\) and \(\nu_{s,a}=P_{e^{-a/N}}*\mu(U_s)\). Exact cyclic differentiation gives \(\partial_s q_m(s)=i(m/N)\operatorname{Tr}(H_sU_s^m)\). Apply the local cap above to \(H_s^{\rm loc}\) and the uniform trivial trace estimate to the tangent remainder (the weighted sum of \((m/N)^2\) alone is \(O_a(N)\)). Integrating in s and using Parseval gives
\[
 \boxed{\quad
   \|\nu_{1,a}-\nu_{0,a}\|_2
   \ll_a \frac{\tau R^3}{\sqrt{N\log N}}
            +\frac{\tau^2 R^5}{N^{3/2}} .\quad}
\]
The same sum bounds the difference of the square roots of any nonnegative bounded support physical weighted trace energy, including the untouched band above \(1.505N\), by restricting its exponential Parseval sum and adjusting the fixed constants. Since each map has native log spectral energy cap, the absolute physical energy difference is at most \(C_a (\tau R^3/\log N+\tau^2 R^5/(N\sqrt{\log N}))\). In particular constant or slowly growing \(R=o((\log N)^{1/3})\) preserves the actual high-band energy to \(o(1)\). For \(R\le N^{1/6}\) the \(L^2\) intensity difference itself tends to zero, so **asymptotic uniform integrability of the squares** at every fixed microscopic radius is equivalent for the original and the cut map, even though no such integrability is asserted for either. This follows by the cutoff inequality \(\|f\,\mathbf1_{f>K}\|_2\le2\|f-g\|_2+\|g\,\mathbf1_{g>K/2}\|_2\) for nonnegative f,g and symmetry. If one side has bounded square energy, the L2 approximation also transfers the difference of actual high-band energies to o(1) by Hilbert triangle.

For completeness individual eigenphase transport is bounded by \(C(\tau R^2/(N\log N)+\tau^2 R^4/N^2)\). Indeed every eigenstate (or degenerate eigenstate vector) has \(\|P\psi\|^2\le C/\log N\), by applying the local probability bound to a unit vector in the direction of \(P\psi\); the localized tangent operator bound and its remainder then give the phase velocity estimate. Cyclic matching follows by continuous real path branches through finite degeneracies. At \(R=o(\sqrt{\log N})\) this also yields a microscopic \(o(1)\) max displacement, but the square-density stability above does not rely on that stronger restriction.

## 4. Exact cut aperture Schur channel and its fixed-order high tail

For the final cut unitary \(W=U_{\rm cut}\), put \(P=P_R,\ Q=I-P\), and write its blocks \(D=PWP,\ C=PWQ,\ B=QWP,\ A=QWQ\). Here \(D=K_P(PMP)\) with the exact rail diagonal \(K_P\); in particular \(\|D\|\ll R/\sqrt N\) by the exact flat cat kernel. Schur complementation gives
\[
 \det(I-zW)=\det(I_Q-zA)\det(I_P-\mathscr F(z)),\qquad
 \mathscr F(z)=zD+z^2C(I_Q-zA)^{-1}B .
\]
For \(|z|<1\), \(\|\mathscr F(z)\|\le |z|\): solve \(y=zBx+zAy\) and use \((\mathscr F(z)x,y)=zW(x,y)\) in norm. The return coefficients are \(F_1=D\), \(F_m=CA^{m-2}B\) for \(m\ge2\). The exact norm-loss telescope gives the useful dimension first-return moment \(\sum_{m\ge1}m\|F_m\|_{\rm HS}^2\le N\) (ordinary HS). Indeed with \(S_n=\|(QW)^nP\|_{\rm HS}^2\), \(S_0=\operatorname{rank}P\), norm-loss gives \(\|F_m\|_{\rm HS}^2=S_{m-1}-S_m\). For \(n\ge1\), unitarity \(BB^*=I_Q-AA^*\) gives \(S_n=\|A^{n-1}\|_{\rm HS}^2-\|A^n\|_{\rm HS}^2\); summing proves the claim without cyclicity assumptions.

At any fixed return count \(k\), for \(\zeta=e^{-a/N}\) and high clock \(m\ge cN\), this bounds \(\sum_{m\ge cN}\zeta^{2m}|[z^m]\operatorname{Tr}\mathscr F^k|^2\ll_{k,c}\operatorname{rank}P\). Indeed take a smooth Fourier cutoff to degrees below \(cN/(2k)\), equal to 1 below \(cN/(4k)\); it is bounded on \(H^\infty\) uniformly by the uniform \(L^1\) norm of its scaled convolution kernel. The removed part has \(L^2(\mathrm{HS})\) norm \(O_{k,c}(1)\) by the first moment. The low part raised to k has no high degree, and noncommutative telescoping using the uniform H-infinity bounds and one HS factor gives the claim, with the final trace costing \(\sqrt{\operatorname{rank}P}\). The trace-log coefficient converting this into a high normalized trace has factor \(m/(kN)\) on the fixed physical band. This bounds fixed restart count for constant-coordinate P but not a coherently summed/all-growing-count correction or the open exterior \(\det(I_Q-zA)\). Thus the weak-rail reduction gives a controlled native gateway, not an actual high-band limit.

One tempting perturbative averaging is explicitly empty here. Any diagonal unitary \(T\) that is scalar on each connected component of the cut Jacobi chain (arbitrary phases on isolated sites) commutes exactly with \(K_{\rm cut}\). Replacing \(M\) by \(T M T^*\) gives \(K_{\rm cut}TMT^*=T W T^*\), hence identical unmarked spectrum for every such phase. At weak uncut bonds, the same conjugation of the kick only changes the cut-size perturbation, so within the proven Poisson stability regime averaging these bare regional phases cannot generate genuine spectral averaging. A quantitative estimate on actual long aperture returns and/or the complementary open spectrum remains required.
