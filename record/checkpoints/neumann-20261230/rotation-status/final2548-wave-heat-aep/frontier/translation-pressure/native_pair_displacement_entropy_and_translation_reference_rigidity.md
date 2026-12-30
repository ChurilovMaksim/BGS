# The true W6 pair-displacement entropy, exponentially sharp covering, and rigidity of translation amplification

Use the unchanged fixed physical map, quantizer and coupling of TRACE651. Write
\(S=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right)\), \(\Gamma_m=\mathrm {Fix}\,S^m\) in the *bare structural torus*, \(H=\log(3+2\sqrt2)\), and let \(u\) be Haar probability on that torus. An orbit measure or Fourier coefficient below is in this structural coordinate, not physical phase space after nonlinear conjugacy. Let \(\phi\) be the actual log unstable expansion pulled back by the structural conjugacy, \(p(t)=P_S(-t\phi)\), \(\pi_t\) its unique equilibrium measure and \(\check\pi_t\) its image by negation. Write \(\sigma_t=\pi_t*\check\pi_t\). All entropies use natural logs.

Let the exact rooted stationary-sector coefficient be \(\beta_{N,m}(x)\); its complex sum is \(\mathrm {Tr}\,U_N^m\). For \(t=1/2,1\), independently give two genuine roots the probabilities
\(\pi^q_{m,t}(x)=|\beta_{N,m}(x)|^{2t}/\sum|\beta_{N,m}|^{2t}\). Their difference has law
\[
 q_{m,t}(d)=\sum_{y\in\Gamma_m}\pi^q_{m,t}(y)\pi^q_{m,t}(y-d). \tag{1}
\]
For \(t=1/2\) this is the normalized **actual absolute W6 pair mass**, for \(t=1\) its squared-amplitude analogue. There are no independent phases or stochastic substitutions in (1). Results also hold on conditioning the two roots to be primitive and on distinct cycles. Work uniformly on odd \(N\to\infty\), \(m\to\infty,\ m\le B N\) for each fixed \(B\), including the canonical band and arbitrary superlogarithmic clocks therein.

**Theorem.** For both temperatures,
\[
 h(\pi_t)<h(\sigma_t)<H,\qquad
 q_{m,t}\{| -m^{-1}\log q_{m,t}(d)-h(\sigma_t)|>\epsilon\}
       \le C_\epsilon e^{-c_\epsilon m}.                         \tag{2}
\]
Values of zero probability are ignored in self-information. Finite Shannon entropy divided by \(m\) tends to \(h(\sigma_t)\). Every displacement library of size at most \(\exp[(h(\sigma_t)-\epsilon)m]\), even selected after seeing the phases, captures at most \(C e^{-cm}\) of (1). A particular library of size at most \(\exp[(h(\sigma_t)+\epsilon)m]\) captures all but \(C e^{-cm}\). Hence an exponentially vanishing fraction of the full bare group can account for essentially the entire unsigned physical pair population. This is the exact threshold for arbitrary displacement lists, above TRACE1956's root-entropy lower bound, not a threshold for general approximate affine templates.

There is also a dynamical selector, not requiring a sort by small individual probabilities: for each \(t\), some fixed \(k_t\ne0\) and \(b_t>0\) give
\[
 A_{m,t}=\{d:\ m^{-1}\sum_{j=0}^{m-1}\cos(2\pi k_t\cdot S^j d)\ge b_t\},
 \qquad q_{m,t}(A_{m,t}^c)+|A_{m,t}|/|\Gamma_m|\le C e^{-cm}.          \tag{3}
\]
In fact every Cauchy translation estimator for this raw trace whose positive diagonal costs only \(\exp(o(m))\) puts exponentially little shift weight on \(A_{m,t}\), **regardless of its adapted positive reference**. With the actual TRACE651 reference proportional to \(|\beta|\), *no* constant, sparse, dense, or optimally reweighted library attains subexponential diagonal cost. This is proved in §§3–4. None of these unsigned statements estimates the remaining signed interference, proves a microscopic density for the eigenangles, or establishes fixed-coupling BGS.

## 1. Exponential equipartition survives a dynamical factor

Here is the underlying general result, including the point sometimes lost by using just entropy upper semicontinuity. Let \(T\) be an expansive homeomorphism of a compact metric space with finite period-\(m\) fixed sets. Let \(\psi\) have a unique equilibrium \(v\), and assume the periodic partition sums of \(e^{S_m\psi}\) satisfy \(m^{-1}\log Z_m\to P_T(\psi)\). Ordinary pressure uses the variational principle. Let \(F\) be a continuous factor map into a compact expansive homeomorphism \(V\). On the source periodic roots use canonical Gibbs weights \(\ell_m\propto e^{S_m\psi}\); their pushforward is \(q_m\), and \(\xi=F_*v\). One may replace the root laws by uniformly subexponentially tilted versions, i.e. their densities against \(\ell_m\) are bounded above by \(\exp(o(m))\), even allowing zeros. The following conclusion then concerns the *new* pushforward probabilities themselves. Under the finite positive \(\Gamma_m\) conclusions below it suffices to take the corridor limit.

**Conditioning lemma.** For any events carrying \(\exp(-o(m))\) probability under these root laws, condition on them and average the resulting measure under the \(m\) cyclic iterates. Call it \(\lambda_m\). Its relative entropy against \(\ell_m\) is \(o(m)\): the density upper bound after conditioning is \(\exp(o(m))\); this remains true after averaging since the classical Gibbs law is invariant. Thus
\[
 m^{-1}\mathrm {Ent}(\lambda_m)
   = m^{-1}\log Z_m-\int\psi\,d\lambda_m-o(1).                 \tag{4}
\]
Any weak limit \(\lambda\) is invariant. For a finite partition \(\mathcal P\) of diameter smaller than an expansivity constant, chosen with \(\lambda\)-null boundaries, a complete \(m\)-name distinguishes all the period-\(m\) roots: equal names imply closeness at every positive and negative integer time by periodic extension. Stationarity and the chain rule therefore give
\(\limsup m^{-1}\mathrm {Ent}(\lambda_m)\le k^{-1}H_\lambda(\mathcal P^k)\) for every fixed \(k\) (the remainder costs at most \(k\log|\mathcal P|\)). Such a partition generates in two-sided time, so the infimum is \(h(\lambda)\). By (4), the variational principle and uniqueness, \(\lambda=v\) and \(m^{-1}\mathrm {Ent}(\lambda_m)\to h(v)\).

Set \(X\sim\lambda_m,\ Y=F(X)\). Choose another sufficiently small finite partition \(\mathcal Q\) with \(\xi\)-null boundaries. As above, \(\limsup m^{-1}\mathrm {Ent}(Y)\le h(\xi)\). For the reverse inequality, \(X\) is identified by its complete \(\mathcal P\)-name and its conditioning \(Y\) specifies all \(\mathcal Q\)-names. Conditioning blockwise, using stationarity and discarding a last block, gives
\[
 \limsup m^{-1}H(X\mid Y)\le k^{-1}
 H_v(\mathcal P^k\mid F^{-1}\mathcal Q^k).
\]
As \(k\to\infty\) the right side tends to \(h(v)-h(\xi)\), by subtracting the finite entropy rates of the join partition and the target partition; the join generates since \(\mathcal P\) does. Subtraction from (4) proves \(m^{-1}\mathrm {Ent}(Y)\to h(\xi)\). Removing the cyclic averaging changes the entropy of the conditional target by at most \(\log m\): it is the average of \(m\) permuted copies, and revealing the mixing index costs at most \(\log m\). This proves the claimed output entropy for *every* subexponentially probable conditioning, including no conditioning.

If \(q_m\{-m^{-1}\log q_m < h(\xi)-\epsilon\}\) did not decay exponentially, pass to a subsequence on which it is \(\exp(-o(m))\). There are at most \(\exp[(h(\xi)-\epsilon)m]\) labels in that event, contrary to its conditional output entropy. The opposite tail works even when there are many tiny probabilities: after restriction to the event of subexponential mass, each conditional weight is at most \(\exp[-(h(\xi)+\epsilon-o(1))m]\), again impossible. This proves an exponential two-sided equipartition statement (existential rates) for the factor without assuming the factor law is Gibbs or labeling its fibers as independent. The cardinality consequences follow by taking the threshold \(h(\xi)\pm\epsilon/2\). The identical conditioning proof shows exponential concentration of a time average of a fixed continuous observable about its integral under \(\xi\): condition on a one-sided deviation of subexponential probability; its cyclic average contradicts \(\lambda_m\to v\).

## 2. Physical application and strict gain of dynamical entropy

Here the source is \(S\times S\), target \(S\) and \(F(x,y)=x-y\). The source potential is \(-t[\phi(x)+\phi(y)]\). Its equilibrium is the product \(\pi_t\otimes\pi_t\), by the product entropy formula, joining-entropy subadditivity, and uniqueness for a Hölder potential on the mixing Anosov product. All geometric fixed roots are included; the classical partition sums have the required pressure by the mixing periodic pressure theorem. TRACE651 (L6) and its cited per-orbit estimates give uniformly
\[
 |\beta_{N,m}(x)|=\exp[-S_m\phi(x)/2+O(m/N^2+e^{-cm})].        \tag{5}
\]
For the whole displayed clock corridor this follows from the per-date real error \(O(N^{-2})\), the period-zero formula for the log unstable multiplier, and uniformly exponentially small relative transverse trace in the source “Physical inputs and uniformity”, not from extrapolating the logarithmic signed conclusion (L1). Normalizing (5) gives the upper tilt required in §1. The probability of an imprimitive root is exponentially small: there are at most \(m e^{Hm/2}\) and \(\phi=H+O(10^{-59})\) in a suitable invariant frame, equivalently the period averages are uniformly that close. The exact pressures at \(t=1/2,1\) give \(\max_x\pi^q_{m,t}(x)\le e^{-(H-O(10^{-58})-o(1))m}\) using (5). This also removes the at most \(m\) same-cycle partners per root. Thus conditioning on primitive distinct cycles preserves the tilt condition. This proves (2) apart from the two strict inequalities.

We record the entropy mechanism carefully. If \(\pi\) is an invariant full-support *Bernoulli* probability for \(S\) and \(a\) is any invariant probability, let \(Y\sim\pi,D\sim a\) independently, \(Z=Y-D\), and let \(\eta=\pi*\check a\). The transformation \((Y,D)\mapsto(Y,Z)\) is a continuous invertible group-coordinate change commuting with \(S\times S\). Thus the joining \(J\) of \(Y,Z\) has entropy \(h(\pi)+h(a)\le h(\pi)+h(\eta)\). Equality holds **only for \(a=u\)**. Indeed a full-entropy joining of a Bernoulli automorphism and any finite-entropy invertible system is independent. For clarity, take an iid finite-entropy two-sided generator \(\mathcal R\) of the Bernoulli marginal, so \(H(\mathcal R)=h(\pi)\), and a finite small generator \(\mathcal Q\) of the other marginal. For fixed \(k,\ell\), blocking a long joint name and adjoining just \(2\ell\) extra \(\mathcal Q\) symbols gives
\[
 h(J)-h(\eta)\le k^{-1}H_J(\mathcal R_{[0,k)}\mid
                    \mathcal Q_{[-\ell,k+\ell)}).
\]
To see this, condition the entire \(\mathcal R\)-name on the extended \(\mathcal Q\)-name, upper bound by the sum of those \(k\)-block conditional entropies, and pay at most \(2\ell H(\mathcal Q)+k H(\mathcal R)\) at the ends. If \(h(\eta)=h(a)\), the bound is squeezed by \(H(\mathcal R_{[0,k)})/k=h(\pi)\). Every such pair of finite blocks is therefore independent; all shifts generate, giving independence of \(Y\) and \(Z\). But the conditional distribution of \(Z\) at \(Y=y\) is \(T_y\check a\), the translate by \(y\). It must equal \(\eta\) for \(\pi\)-almost every \(y\); weak continuity and full support make this true for *all* \(y\). Consequently \(a=\eta=u\). Conversely \(a=u\) gives equality.

Our actual \(\pi_t\) is full-support Bernoulli by the Hölder equilibrium theorem for the mixing toral system. It is not Haar for \(t\ne0\): Haar uniquely maximizes entropy at \(t=0\), and its affine pressure support line cannot agree with the strictly convex \(p(t)\) again; strict convexity follows from the true differing periodic expansion exponents in FM006/TRACE651. Applying the preceding entropy lemma to \(a=\pi_t\) gives \(h(\sigma_t)>h(\pi_t)\). Since \(\pi_t\ne u\), some nonzero torus character has \(\widehat\pi_t(k_t)\ne0\). Its coefficient for \(\sigma_t\) is \(|\widehat\pi_t(k_t)|^2>0\), so \(\sigma_t\ne u\) and \(h(\sigma_t)<H\). Taking \(b_t=|\widehat\pi_t(k_t)|^2/2\) proves (3) by the concentration at the end of §1, once for the true doubled input and once for the uniform periodic roots (potential zero), where the mean is zero. No effective size for \(b_t\) or an onset of the asymptotics is asserted.

On the canonical band this separates two genuine physical populations: TRACE1950(b)'s selected library of size \(\exp[(h(\pi_1)+\delta)m]\) carries all but \(O(m e^{-cm})\) of the nonzero same-primitive reroot diagonal. With any fixed \(\delta<h(\sigma_1)-h(\pi_1)\), that same library carries exponentially little of the normalized, independent **squared** distinct-orbit pair mass by (2). The diagonal is correlated, whereas (1) is a product of the exact moduli.

## 3. Exact finite diagonal and arbitrary references

Take any positive reference \(\rho\) on \(\Gamma_m\), of total mass one, and any translation weights \(a_d\ge0,\ \sum a_d=1\), repeated labels aggregated. Let \(v_d(z)=\beta(z+d)/\rho_z\), \(W=\sum|\beta|^2\), \(\pi^q=|\beta|^2/W\). Then \(E_\rho v_d=p_m\) and \(|p_m|^2\le E_\rho|\sum a_d v_d|^2\). The positive diagonal in the expanded upper bound is exactly
\[
 D(a,\rho)/W=\sum_y\pi^q(y)\sum_d {a_d^2\over \rho_{y-d}}
       =1+E_{\pi^q}\chi^2(a\|\rho_{y-\cdot}).                  \tag{6}
\]
In particular \(D\ge W\), equality uniquely at uniform \(a,\rho\) when the roots all have positive moduli, since all the translates must equal \(a\). Over \(a\) at fixed \(\rho\), the exact minimum is \(W/\sum_d b_d^{-1}\) and \(a_d=b_d^{-1}/\sum b^{-1}\), \(b_d=E_{\pi^q}(1/\rho_{y-d})\), by completing weighted squares. Any library with \(L\) distinct shifts has \(D\ge (\sum|\beta|)^2/L\), by one Cauchy inequality per column and \(\sum a_d^2\ge1/L\). Complex translation coefficients summing to one cannot lower these diagonal floors: normalize their absolute values to total one, then multiply the diagonal by the square of their original total variation, at least one. Repeated copies with the same shift are identical vectors; splitting labels and discarding their mutual positive cross terms would not be a correct absolute upper bound.

Even with freely chosen \(\rho\), low diagonal cost requires the shift weights to be *exponentially concentrated on Haar-typical orbits*. For every fixed weak neighborhood \(\mathcal O\) of \(u\), if \(\log(D/W)=o(m)\), then
\[
 a\{d:\ m^{-1}\textstyle\sum_{j<m}\delta_{S^j d}\notin\mathcal O\}
     \le e^{-c_{\mathcal O}m}\quad\text{for all sufficiently large }m. \tag{7}
\]
This holds along arbitrary sequences with \(N,m\) as above, including \(\rho,a\) depending on the exact amplitudes. Replacing \(\pi^q\) in (6) by the invariant classical root probability \(\pi_m\propto e^{-S_m\phi}\) changes the ratio by a multiplicative \(e^{o(m)}\), in fact \(1+o(1)\). Jointly symmetrizing \(a,\rho\) under cyclic iteration can only lower this classical (6), by convexity of \((x,r)\mapsto x^2/r\). For the symmetrized laws take \(Y\sim\pi_m,D_0\sim a\) independent and \(Z=Y-D_0\), with law \(\eta_m\). Jensen (relative order-two divergence dominates KL, then Jensen in \(Y\)) gives the finite information inequality
\[
 \log(D/W)\ \ge\ E_Y {\rm KL}(a\|\rho_{Y-\cdot})
  ={\rm Ent}(\eta_m)-{\rm Ent}(a)+{\rm KL}(\eta_m\|\rho)
  \ \ge\ I(Y;Z).                                                \tag{8}
\]
Here (8) uses the classical ratio after replacement; \(I(Y;Z)={\rm Ent}(\eta_m)-{\rm Ent}(a)\). Along a subsequence on which the symmetrized \(a\to a_*\), the joint \(Y,Z\) converges to the joining of §2 with \(\pi=\pi_1\) and \(a_*\). By §1, \({\rm Ent}(\pi_m)/m\to h(\pi_1)\). The same blockwise conditional entropy upper bound (now for \(Y\) given \(Z\) in a joint array) gives
\[
 \liminf I(Y;Z)/m\ge h(\pi_1)-[h(J)-h(\pi_1*\check a_*)]
                       =h(\pi_1*\check a_*)-h(a_*).              \tag{9}
\]
Thus a subexponential ratio forces \(a_*=u\), with no Gibbs hypothesis on \(\rho\). To get the exponential assertion, cover the compact closed set of invariant measures outside \(\mathcal O\) by finitely many closed half-spaces of the form \(\int f\,d\nu\ge b>\int f\,du\) for continuous \(f\) (choose an open cover by strict half-spaces and then close them). If (7) fails, restrict the original \(a\) to one such orbit event of mass \(\exp(-o(m))\) on a subsequence. Renormalization increases (6) by at most the inverse square of this mass; its cyclic average still lies in that closed half-space. This contradicts (9). In particular (7) and (3) imply exponentially small overlap in Hellinger affinity between any subexponentially efficient shift law and the true law (1): split \(\sum_d\sqrt{a_d q_{m,t}(d)}\) over \(A_{m,t}\) and its complement and use Cauchy on each. This is an assertion about pulse weights and positive sector pairs, not a lower bound for \(|p_m|\).

## 4. Strict pressure gap at the actual half reference, even for an optimized full library

For real \(s\) put \(\phi_\pi(d)=\int\phi(y-d)\,d\pi_1(y)\), \(c(s)=p(s)-P_S(-s\phi_\pi)\). Then \(c(s)>0\) for every \(s\ne0\). For invariant \(a\) let \(\eta=\pi_1*\check a\). The entropy lemma gives
\[
 h(a)-s\int\phi_\pi\,da \le h(\eta)-s\int\phi\,d\eta\le p(s).
\]
An optimizing \(a\) exists for the Hölder smoothed potential. Equality forces \(a=\eta=u\), but for \(s\ne0\), \(u\) is not the equilibrium of \(-s\phi\). At \(s=0\) the gap vanishes. This is a pressure of a *smoothed potential*, not the entropy of the distribution of a random field.

Take any shift weights and the Gibbs reference
\(\rho_{m,s}(z)=e^{-sS_m\phi(z)}/Z_{m,s}\), or any uniformly multiplicative \(e^{o(m)}\) perturbation of it. Then
\[
             \liminf_{N,m}m^{-1}\log[D(a,\rho_{m,s})/W]\ge c(s).
                                                                    \tag{10}
\]
Indeed replace the squared root law by \(\pi_m\) as above and use the exact finite minimum from §3. Since \(\pi_m\) is invariant, Jensen implies
\[
 E_{\pi_m}{1\over\rho_{m,s}(Y-d)}\ge
 Z_{m,s}\exp\{s S_m\phi_{\pi_m}(d)\}.
\]
Thus the minimum ratio is at least \(Z_{m,s}/\sum_{d\in\Gamma_m} e^{-s S_m\phi_{\pi_m}(d)}\). The smoothed functions converge uniformly to \(\phi_\pi\) because \(\pi_m\to\pi_1\) and all translates of the fixed continuous function form a compact family. The partition pressure on \(\Gamma_m\) yields (10); no unjustified substitution of an \(m\)-dependent Gibbs limit is needed. The reference actually used in TRACE651 is proportional to \(|\beta|\), which is the permitted perturbation at \(s=1/2\) by (5). Since \(m^{-1}\log W\to p(1)=0\), at \(m/\log N\to\infty\) the positive diagonal alone eventually exceeds \(N^2\) by an unbounded factor. An upper bound taking absolute values of different-shift cross-correlations term by term cannot prove a nontrivial superlog raw trace bound in this reference. This does not preclude signed cross-cancellation, a different observable, or a changing \(s\to0\). At the flat reference \(s=0\) a uniform full library attains precisely \(D=W\); that says nothing about its cross terms.

**Dependencies and credit.** Native coefficient/proper-root inputs: FM001, FM006, TRACE625, TRACE651 (L4),(L6), TRACE1950, TRACE1956 and their per-orbit source *physical_dense_guarded_core_20261202.md*, “Physical inputs and uniformity” (using *gaussian_cocycle_and_modulus.md*, (4.1),(5.4),(5.11),(8.6)–(8.7),(9.5)). The exact one-root and template estimates, and the independent half-density interpretation, are prior project results. Mixing periodic pressure for Hölder potentials: Parry–Pollicott, [*Zeta functions and the periodic orbit structure of hyperbolic dynamics*](https://smf.emath.fr/system/files/filepdf/AST_1990__187-188__1_0.pdf), Thms. 2.2, 3.5, 5.5(ii) proof, Appendix III, as audited in *weighted_periodic_equidistribution.md* §§2–6. Mixing Axiom A Hölder equilibrium uniqueness, full support and Bernoulli property: Bowen, [*Bernoulli equilibrium states for Axiom A diffeomorphisms*](https://doi.org/10.1007/BF01780576), Math. Systems Theory 8 (1974/75), 289–294; independently accessible [P. Walters, Theorem 6, printed p. 6/PDF p. 7](https://www.numdam.org/item/PSMIR_1975___S4_A26_0.pdf#page=7), already used in the project for edge-clock capacity. The Bernoulli **measure-system** property does not make the consecutive physical coordinates independent. No external novelty priority is claimed for abstract entropy technology.
