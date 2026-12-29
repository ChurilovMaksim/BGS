# Sharp sample threshold for exact reproduction on independent native pulses, in every signed norm

Fix a nonzero, fixed-degree complete mixed, adjoint, higher balanced or finite conjugation-closed charge dictionary under the corresponding true short-pulse moment hypotheses. Use its real Haar-orthonormal evaluation feature \(F(Y)\in\mathbb R^L\), \(\|F(Y)\|^2=L\), and its actual pulse law \(\mu_N\). Here \(L=L_N\to\infty\), and the word choices are independent *only to draw one empirical dictionary*, not independent at different clocks of the original propagator. Fix \(1<p\le\infty\). For any predetermined target \(V=V_N\), including the physical short prefix, let \(C\) be the minimum \(\|w\|_{p,\mu}\) subject to \(\mathbb E_\mu wF=F(V)\). Define \(\widehat C\) from \(M\) iid true pulse samples by the equal-weight empirical analogue, with \(+\infty\) for infeasibility.

1. If \(M/L\to\infty\), then \(\widehat C/C\to1\) in probability.
2. On any sequence with \(M\to\infty\) and \(\sup M/L<\infty\), for **every** \(\epsilon_N\downarrow0\),
\[
             \mathbb P\{\widehat C\le(1+\epsilon_N)C\}\longrightarrow0.       \tag{1}
\]
Thus diverging oversampling is necessary and sufficient for asymptotically attaining the *sharp* norm even for **a single deterministic target**, not merely for simultaneously spanning all unitary evaluations. Its necessity here is for iid samples and is not a lower bound on deliberately designed deterministic quadrature. Each assertion covers arbitrary deterministic sequences of targets; for \(p\ne\infty\) no common high-probability event for every \(V\) simultaneously is implicit. For \(p=\infty\) the earlier universal result gives that stronger upper assertion.

## Exposing scalar and normalized profile

Write \(q=p/(p-1)\) with \(q=1\) at infinity. The previously proved pulse signature supplies a real coefficient test \(f(Y)\) with \(\|f\|_{q,\mu}=1,\ f(V)/C=1+o(1)\). It is the normalized fixed extremal polynomial of the appropriate actual trace: the radial exponential polynomial for balanced order, the real-Gaussian one for full mixed degree, and \(Q(\operatorname{Tr}(V^*Y),\overline{\operatorname{Tr}(V^*Y)})\) for the general fixed charge prescription. Its native limit is a nonzero Gaussian polynomial, or in the balanced case a nonzero polynomial of an exponential variable. In either case it has no mass at zero and bounded moments of each fixed order, uniformly in the chosen targets.

Let \(g=\operatorname{sgn}(f)|f|^{q-1}\); at \(q=1\) take the sign \(+1\) on zeros. Then \(\|g\|_{p,\mu}=1\), all its fixed moments are bounded, and \(\mathbb E g^2\) is bounded below. For \(x=F(V)/C\) the earlier exact signed construction and its vanishing relative bounded correction give \(\|\mathbb E gF-x\|=o(1)\). The known Haar heat/Casimir estimates and superpolynomial fixed moment transfer also give \(\|\langle a,F\rangle\|_{u,\mu}\le C_{u,h}\|a\|\) at every fixed finite \(u\). For clarity the heat contraction from 2 to any fixed exponent uses just a fixed time in units \(1/N\), and the generator eigenvalues are \(O_h(N)\); thus the fourth-moment estimate from the signed proof is not its final allowed exponent. Transfer for a sufficiently large even integer followed by monotonicity suffices. In particular \(\|\mathbb E FF^T\|=O(1)\), \(\|\mathbb E gF\|=O(1)\), \(\|x\|=O(1)\), and \(\operatorname{Cov}(gF)\preceq C_h I\) by Cauchy and fourth moments. These properties and the empirical \(L^1\) lower bound used below are the only native analytic inputs. The converse itself requires asymptotic dual exposure, not a random-matrix singular-value theorem.

## Necessity: the sample's own vector residual is the obstruction

Let \(P_M\) denote uniform average over the sample, let \(X_i=F(Y_i)\), \(g_i=g(Y_i)\), \(r=L/M\) and \(R=P_M(g_i X_i)-x\). Write \(Z_i=g_iX_i-b,\ b=\mathbb E gF\), and \(\Sigma=\mathbb E ZZ^T\). Then
\[
 \operatorname{tr}\Sigma=L\mathbb E g^2-\|b\|^2,\quad
 \|\Sigma\|\le C,\quad \mathbb E\|Z\|^4\le C L^2.
\]
Independence gives
\[
 \operatorname{Var}\|P_M Z_i\|^2
  \le {\mathbb E\|Z\|^4\over M^3}
       +{2\operatorname{tr}(\Sigma^2)\over M^2}
  \le C(L^2/M^3+L/M^2).
\]
Indeed expand the diagonal contributions and distinct unordered pairs; distinct centered pair terms are uncorrelated, including with the diagonal terms. The deterministic bias \(b-x=O(1)\) has fluctuation \(O_{\mathbb P}(M^{-1/2})\) in its scalar pairing with \(P_M Z_i\). Hence whenever \(r\ge c>0,\ M,L\to\infty\),
\[
                \|R\|^2\ge c' r \quad\text{with probability }1-o(1).        \tag{2}
\]
No lower bound on \(\|\widehat\Sigma-I\|\), or worst-direction choice after observing the target, is used.

For each fixed finite \(u\) needed below,
\[
     \left(P_M|\langle R,X_i\rangle|^u\right)^{1/u}=O_{\mathbb P}(1+r).     \tag{3}
\]
Remove the \(i\)-th summand in \(R\). Its own inner product contributes exactly \(r g_i\); the remaining vector \(R_{-i}\) is independent of \(X_i\), and its \(u\)-moment norm is at most \(C_u(1+\sqrt r)\). For \(u\le2\) this follows by variance. For \(u>2\), symmetrize the sum of centered Hilbert vectors by an independent copy and signs. At even order \(2j\ge u\), expansion and pairing of repeated sign indices bound its conditional signed \(2j\)-th moment by \(C_j(\sum\|Z_i-Z_i'\|^2)^j\). Hölder over the summands and the uniform scalar moments of \(g_i\) give the asserted bound. Apply the projection moment estimate conditionally, add the self term and use Markov on the average to prove (3). In particular no uniform upper bound on the entire empirical covariance matrix is assumed.

On the proposed event in (1), choose any exact normalized solution \(z_i=w_i/C\) with empirical norm at most \(1+\epsilon_N\). Its scalar pairing \(P_M f_i z_i=f(V)/C=1+o(1)\) nearly saturates Hölder, since \(\|f_i\|_{q,M}\to1\) in probability by iid scalar moments. If \(p<\infty\), the exact norming vector of this functional on the empirical unit \(L^p\) ball is \(g_i/\|f_i\|_{q,M}^{q-1}\). The midpoint of that unit vector and \(z/(1+\epsilon_N)\) has norm \(1-o_{\mathbb P}(1)\) on the event, by their pairing with \(f/\|f\|_{q,M}\). Uniform convexity of \(L^p\), independent of \(M\), then gives \(\|z-g\|_{p,M}=o_{\mathbb P}(1)\) there. At \(p=\infty\), put \(z'=z/(1+\epsilon_N)\). The nonnegative deficit \(P_M |f_i|(1-\operatorname{sgn}(f_i)z'_i)\) tends to zero there. Outside \(|f_i|\le a\) this bounds the \(L^1\) difference from the sign divided by \(a\); on the remaining set the empirical fraction is small as \(a\downarrow0\) by the atom-free limit and independence. Since \(z'\) and the sign are bounded, \(\|z-g\|_{2,M}=o_{\mathbb P}(1)\) on the event. All event-restricted statements mean that the probability of their failure intersected with this event tends to zero, regardless of how its solution is chosen.

By exact interpolation \(R=P_M(g_i-z_i)X_i\). Pair with \(R\) itself and use (3) at \(u=q\) for finite \(p\), or \(u=2\) at infinity. The right side in absolute value is \(o_{\mathbb P}(1)(1+r)\) on the proposed event. This contradicts (2) there except on an event of probability tending to zero. This proves (1), also for sublinear sample counts tending to infinity.

## Sufficiency for finite \(p\) without a uniform empirical \(L^q\) theorem

If \(L/M\to0\), the same variance first moment gives \(\|P_M g_iX_i-x\|=o_{\mathbb P}(1)\), using the small population bias. The universal-dictionary \(L^1\) estimate (source 790c59f7eb0a6e4dec06907b48dbaca8b1b758c1049f47f1437d318aa7b4ae50) makes every unit empirical first absolute moment at least \(c_h/2\) with probability tending to one. Finite-dimensional norm duality therefore corrects this vector residual *exactly* by a scalar list with supremum norm \(o_{\mathbb P}(1)\). The corrected list has \(p\)-norm at most \(1+o_{\mathbb P}(1)\) by the scalar law of large numbers for \(g\) (identical norm one at infinity). The normalized dual test \(f\) supplies the opposite bound \(1-o_{\mathbb P}(1)\). The argument preserves the one signed prefix for all permitted later clocks; neither a Heisenberg-clock evaluation nor a randomness assertion about their phases follows.
