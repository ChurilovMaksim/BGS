# Uniform stopped-word WKB and sharp Fourier microlocalization on the actual fixed map

This lemma supplies stopped-word WKB and sharp momentum confinement for the exact original odd map at \(\tau=10^{-80}\), with \(h=(2\pi N)^{-1}\), a fixed block length \(R\), and the [localized exact FIO](physical_native_fixed_tau_exact_local_sampling.md) of \(\Phi=F^R\). The Fourier exponent below is not the physical coupling. The [supported geometry](physical_native_fixed_tau_guarded_supported_FUP_geometry.md) specifies the compact trap. This lemma is used with the direct midpoint/cloud proof and does not by itself give a spectral gap.

Primary comparison is Vacossin, *Spectral gap for obstacle scattering in dimension 2*, [published text](https://msp.org/apde/2024/17-3/apde-v17-n3-p06-p.pdf), §§3E, 4C, 5B–5C. What follows proves the local stopped-word statement independently of the global-domain tail assumptions. In particular it repairs the horizontal offset estimate in the proof of the original cone lemma: the horizontal center error can be \(O(\epsilon)\), not \(O(\epsilon^2)\).

## 1. Statement, endpoint and scope

Take a sufficiently fine fixed macroscopic adapted partition near the compact coded trap \(\mathcal T\). Symbol \(A_j\) is a fixed smooth microlocal cutoff with compact microsupport within its open chart ball \(V_j\), and auxiliary fixed cutoffs can be strictly nested there. Write
\[
 W_{\mathbf j}=(M A_{j_{n-1}})\cdots(M A_{j_0}),\qquad
 V_{\mathbf j}^{+}=\bigcap_{i=0}^{n-1}\Phi^{n-i}(V_{j_i}),
\]
where \(M\) is the local physical FIO with smooth opening. It may be a finite matrix of local components, as in \(\widetilde B\). The start-at-\(i=0\) cut is pre-step; the terminal date is \(n\), *after* the last \(M\). Let \(B_\rho\) be the quantized strong output chart centered at a trapped cloud point \(\rho\), defined on a fixed enlargement containing \(\Phi(V_{j_{n-1}})\), and set \(\Gamma_{\mathbf j}=\eta\kappa_\rho(V_{\mathbf j}^{+})\).

Suppose \(n\le C_0\log(1/h)\) with any fixed \(C_0\); for the nonempty words in question \(\operatorname{diam}\Gamma_{\mathbf j}\le C h^a\), with fixed \(0<a<1\). Then for every \(P>0\),
\[
 \left\|\left(1-\mathbf 1_{\Gamma_{\mathbf j}(h^a)}(hD_y)\right)
                       B_\rho W_{\mathbf j}\right\|_{2\to2}
 \le C_P h^P.                                                     \tag{W1}
\]
The constants are uniform in words, \(n,h\), and moving cloud centers. Empty words give \(O(h^\infty)\), including those with no single empty adjacent pair. There is no requirement \(C_0\lambda_1<1/2\), no derivatives of the full \(\Phi^n\) entering a global exotic symbol, and no need to claim that \(W_{\mathbf j}\) is an ordinary FIO at this long clock. Summing (W1) over the polynomially many words in a cloud gives the required sharp Fourier cutoff for that cloud, with \(\Gamma_{\mathcal Q}=\bigcup_{\mathbf j\in\mathcal Q}\Gamma_{\mathbf j}\). The proof below supplies the diameter hypothesis in the actual stopped geometry \(J_{\mathbf j}^{+}\asymp h^{-a}\).

## 2. Actual local canonical graphs and corrected cone boxes

Use the actual local lifts of \(\Phi\) from the exact sampling lemma, with branch and scalar phase choices as there. Because \(R\) is fixed, the derivatives of a single step \(\Phi\) of every finite order are uniformly bounded. Use an oriented symplectic frame \((e^u,e^s)\) on the torus with \(\omega(e^u,e^s)=1\); normalize each center chart to send this frame to the two coordinate unit vectors. In this frame \(d\Phi\) on the invariant axes is \(\operatorname{diag}(\Lambda_q,\Lambda_q^{-1})\) with \(\Lambda_q\ge\Lambda_*>1\). This follows in the global adapted eigenbasis from the strictly positive eigenvalues of the cat, the fixed tiny \(C^1\) perturbation of the one-step map, and its invariant cones (apply the per-step bounds \(R\) times). The normalizing factors are uniformly bounded. Weak charts can flatten the central unstable leaf by \( (x,\xi)\mapsto(x,\xi-g_0(x))\) after the symplectic linear normalization. Stable/unstable leaves are smooth with uniform leafwise derivatives on small plaques. Strong charts have the same tangent normalization; their uniform smoothness with varying center is proved in §5 below.

Write the lifted actual map between source/target charts as \((Y,H)\). If adjacent radius-\(O(\epsilon)\) word balls admit a transition then their centers satisfy \(d(\Phi \rho_q,\rho_p)\le C_*\epsilon\), with fixed \(C_*\) depending on \(R\). The same is true for the final output charts in §5. On the double box of fixed halfwidth scale \(L\epsilon\), after making \(\epsilon\) small enough the transition is a unique lift, and
\[
 \begin{split}
 |Y(0,0)|+|H(0,0)|&\le C_*\epsilon,\\
 D(Y,H)&=\operatorname{diag}(\Lambda_q,\Lambda_q^{-1})+O_L(\epsilon).
 \end{split}                                                       \tag{W2}
\]
All higher derivatives are uniformly bounded; every needed enlarged box fits the common local chart radius by choosing \(\epsilon\) only *after* \(L\). Choose \(1<\Lambda_-<\Lambda_*\), \(\mu_*=\Lambda_*^{-1}<1\), then \(L\) large so both \((\Lambda_--1)L\) and \((1-\mu_*)L\) exceed \(4(C_*+1)\). Further enlarge \(L\) to place all actual input word balls and terminal support in the central half of their respective boxes. All these choices are fixed before \(h\). Now choose \(\epsilon\) small. For a graph \(\xi=G(x)\), \(|x|\le L\epsilon,\ |G|\le L\epsilon,\ |G'|\le A\epsilon\), the map \(\mathcal Y(x)=Y(x,G(x))\) is increasing with \(\mathcal Y'\ge\Lambda_->1\), and \(|\mathcal Y(0)|\le C_*\epsilon+C_L\epsilon L\epsilon\). Its image covers the whole target width \([-L\epsilon,L\epsilon]\) with fixed positive overrun on both sides. The inverse \(\phi\) takes that target interval strictly inside the source interval with uniform margin, and \(|\phi'|\le\nu:=\Lambda_-^{-1}<1\). The vertical image remains strictly inside \((-L\epsilon,L\epsilon)\) by the second choice of \(L\). The exact slope formula is \((H_x+H_\xi G')/\mathcal Y'\); choose \(A\) large to absorb the fixed \(O_L(\epsilon)\) coefficient and then shrink \(\epsilon\) to preserve the cone.

For derivative order \(r\ge2\) use the identity \(G_+(\mathcal Y(x))=H(x,G(x))\). Faà di Bruno or ordinary induction gives the coefficient of \(G^{(r)}\) in \(G_+^{(r)}(\mathcal Y(x))\) exactly as
\[
 \mathcal Y'(x)^{-r}\big(H_\xi-G_+'(\mathcal Y(x))Y_\xi\big).
\]
Its magnitude is at most \(\nu^r(\mu_*+C_L\epsilon(1+A\epsilon))\le\vartheta<1\). The remaining terms contain only lower-order graph derivatives, uniformly bounded by induction in \(r\). Consequently all graph ordinates \(G_i\) and all graph projection inverses \(\phi_i\) have uniform \(C^r\) bounds at each fixed order, independently of the number of transitions, starting from constant \(\theta\) in the incoming compact momentum interval. The same argument covers the last transition into the strong chart. This constructs *full extensions over fixed intervals* of the historical graph, not only separate components with unknown boundary behavior. In particular all backward chart projections contract by at least \(\nu\) per step. The \(O(\epsilon)\) affine shifts in (W2) were paid for explicitly in \(L\).

## 3. Arbitrary-order WKB with one polynomial loss for all orders

Cut each edge inside the above graph neighborhoods and insert microlocally inverse chart quantizations between steps. More explicitly, at each \(j\) choose \(\widetilde A_j\) equal to one on a neighborhood of \(A_j\)'s microsupport and with support strictly inside \(V_j\); insert \(\widetilde A_j\) on the input of \(M A_j\), then \(B_j'B_j\) between that factor and the previous step. The intermediate operator \(T_i=B_{j_i}\widetilde A_{j_i} M A_{j_{i-1}}B_{j_{i-1}}'\) has input microsupport inside the previous strict cutoff and output microsupport inside the next strict cutoff. Use the same with the final strong output cutoff for \(T_n=B_\rho M A_{j_{n-1}} B_{j_{n-1}}'\). The finite local partition, exact sampling, and symbol/FIO support calculus give this factorization modulo \(O(h^\infty)\) in operator norm, uniformly at \(n\le C_0\log(1/h)\) since the individual op norms are bounded by one fixed \(B\), and \(B^n\) is polynomial. Adjacent unusable chart edges die by the same fixed-step calculus. The terminal output cutoff can be taken compactly supported in the strong chart and equal one on a neighborhood of \(\Phi(\operatorname{MS}(A_{j_{n-1}}))\). There is a fixed momentum cutoff \(\chi\) (or one per finite initial chart) such that the first chart input of \(W_{\mathbf j}\) can be restricted to \(\chi(hD) B_{j_0}\) at \(O(h^\infty)\) cost. Incoming \(B_{j_0}'\) may also include an exact compact multiplication cutoff \(\zeta\) in that chart's position variable, equal one where its microsupport requires it. When evaluating a plane wave, use \(\zeta(x)e^{ix\theta/h}\); its \(L^2\) norm is uniformly bounded. Thus the operator-norm remainders above are never applied to a non-\(L^2\) input.

The mixed projection \((x,\xi)\mapsto(Y(x,\xi),\xi)\) is invertible on these boxes by (W2), with inverse and phase derivatives bounded to every order. In fixed cutoffs each \(T_i\) is, modulo arbitrary powers, the mixed FIO with phase \(S_i(y,\xi)-x\xi\) and compact amplitude \(c_i(y,\xi;h)\), normalized by \((2\pi h)^{-1}\). The derivatives of \(c_i\) of each order, and the op norms, are uniformly bounded, including the final moving chart. A phase depending on \(N\) only through a unit-modulus deck/metaplectic scalar can be kept outside the integral; it does not enter any estimate. One can also allow smooth \(h\)-dependent coefficients with uniformly bounded spatial derivatives through all orders in the stationary phase below. This is the actual physical phase germ, not a \(\tau=0\) replacement.

For input \(a(x)e^{i\psi_{i-1}(x)/h}\) with \(\psi_{i-1}'=G_{i-1}\), the critical point of \(S_i(y,\xi)-x\xi+\psi_{i-1}(x)\) is \(x=\phi_i(y),\,\xi=G_{i-1}(x)\). It is unique by monotonicity in §2. Its Hessian in \((x,\xi)\) is
\[
 \begin{pmatrix}G_{i-1}'(x)&-1\\-1&-Y_\xi/Y_x\end{pmatrix}.
\]
The determinant is \(-1+O_L(\epsilon^2)\), so uniform stationary phase is valid on the nested boxes to any finite order. The evaluated critical phase \(\psi_i\) satisfies \(\psi_i'=G_i\), by differentiating the critical value with respect to \(y\). This defines a primitive on the whole fixed graph interval, even if the support is disconnected. A coefficient of order \(r\) is a differential operator of order at most \(2r\) on the old amplitude, evaluated at the preimage \(\phi_i(y)\), with uniformly bounded smooth coefficients. Its support is contained in the classical source/target cutoffs. The remainder after \(K\) terms has \(L^2\) norm at most \(C_K h^K\|a\|_{C^{\ell(K)}}\) for some finite \(\ell(K)\), uniformly by the compact supports, nondegenerate Hessian, and the outer extension. This follows by ordinary stationary phase with parameters on the critical neighborhood and fixed-distance integration by parts away; critical points passing through the support boundary pose no issue because the amplitude is smoothly extended by zero within the larger graph rectangle. These are single-edge bounds only.

For clarity, the order/derivative recursion gives a common loss exponent, not an exponent worsening with derivative order. Expand \(a_i=\sum_{k<K}h^k a_{i,k}\), starting with \(a_{0,0}=\zeta\). The recurrence is
\[
 a_{i,k}(y)=\sum_{r=0}^k\sum_{s=0}^{2r}
                c_{i,r,s}(y)\,\partial_x^s a_{i-1,k-r}(\phi_i(y)).
\]
For any finite desired set of derivatives use the vector with descriptors \((k,\ell)\) satisfying a finite bound on \(k\) and on \(2k+\ell\), ordered lexicographically. Differentiating the recurrence expresses this vector as a triangular matrix applied to the previous vector at the **same** \(\phi_i(y)\) for every component. For unchanged \(k\), the diagonal is exactly \(c_{i,0,0}(y)(\phi_i')^\ell\); its absolute value is bounded by a fixed \(B\ge1\) independently of \(k,\ell\) and the chosen matrix size, since \(|\phi_i'|\le\nu\). All other coefficients in this finite vector are uniformly bounded; any strict transition decreases the lexicographic descriptor. A product of \(i\) such matrices therefore has at most \(\dim-1\) strict drops in any path, giving
\[
 \|a_{i,k}\|_{C^\ell}\le C_{k,\ell} B^i(1+i)^{d_{k,\ell}}.           \tag{W3}
\]
Use \(B\) also to bound each \(T_i\), enlarging it once independently of the derivative/order. The accumulated remainder after \(K\) terms is \(O(h^K B^n(1+n)^{d_K})\): propagate each one-step error by \(B^{n-i}\), and apply (W3) at the finite seminorm in that one-step error. Thus for any target \(P\) the remainder is \(O(h^P)\) by choosing \(K>P+C_0\log B+2\). For every fixed output seminorm of the retained amplitude \(b\), (W3) gives
\[
 \|\partial^\ell b\|_\infty\le C_{\ell,P}\,h^{-D},\qquad
                      D=C_0\log B+1,                              \tag{W4}
\]
with the **same** \(D\) for all \(\ell\) and \(K\). The factor \((1+n)^d\) costs at most \(C_d h^{-1}\) because \(n\) is logarithmic. Empty complete histories have all such coefficients zero; the remainder assertion still applies. This is the reason the long-word WKB does not stop at ordinary Ehrenfest time.

## 4. Uniform historical support margin and sharp Fourier localization

Choose fixed compact phase sets \(K_j\) containing all the actual and auxiliary supports at history date \(j\), with \(K_j\Subset W_j'\Subset V_j\) and a common positive distance to \(V_j^c\); take finitely many by the fixed atlas. The support of every stationary phase coefficient lies among output \(y\) whose backward graph visits \(\rho_i(y)\) belong to \(K_{j_i}\) for every \(0\le i<n\). This follows inductively because derivatives do not enlarge support and an output edge coefficient is supported at its input and output cutoffs. For \(y_0\) in the retained amplitude support use \(x_i(y)=\phi_{i+1}\cdots\phi_n(y)\). If \(|y-y_0|\le\delta\) then the previous graphs move by at most \(C\nu^{n-i}\delta\) in phase distance, including the final transition. Choose a single fixed \(\delta>0\) smaller than the final box margin and the minimum strict cutoff margin divided by \(2C\). Every such \(y\) still has \(\rho_i(y)\in V_{j_i}\) at every pre-step date. Hence
\[
 \psi_n'(y)\in\Gamma_{\mathbf j}\quad
      \text{on the fixed \(\delta\)-neighborhood of }\operatorname{supp} b.       \tag{W5}
\]
This proves a genuine length-independent support margin, not a putative margin after forward propagation of a fixed input distance. It also handles disconnected supports with no need to count their components.

Here is a direct one-dimensional Fourier estimate for (W5), avoiding any appeal to an exotic \(h^a\) pseudodifferential calculus when \(a>1/2\). Write \(g=\psi_n'\) and choose \(c\in\Gamma_{\mathbf j}\). On the \(\delta\)-neighborhood, \(|g-c|\le C h^a\). For any fixed integer \(L\) and \(1\le r<L\), the bounded \(C^L\) graph derivatives imply
\[
 |g^{(r)}(x)|\le C_{r,L}h^{a(1-r/L)}
\]
on the \(\delta/2\)-neighborhood of \(\operatorname{supp}b\). To see this, take \(L\) equally spaced Taylor samples there with step \(h^{a/L}\), use a fixed invertible Vandermonde matrix, and bound the Taylor remainder by \(C h^a\). All the nodes lie in the \(\delta\)-neighborhood for sufficiently small \(h\); no shape assumption on the original support is needed. If \(\eta\notin\Gamma_{\mathbf j}(h^a)\), put \(\sigma_\eta=h^a+|\eta-c|\). Then \(|g-\eta|\ge c_0\sigma_\eta\) in the same neighborhood, by the projection diameter bound, and for \(0\le r<L\),
\[
 |\partial_x^r (g-\eta)^{-1}|
            \le C_{r,L}\sigma_\eta^{-1} h^{-ar/L}.
\]
Indeed each differentiated denominator gains a factor \(h^a/\sigma_\eta\le1\) along with the shown derivative loss. Use \(k<L\) integrations by parts in the semiclassical Fourier transform of \(b e^{i\psi_n/h}\). The integration is supported on a bounded interval and differentiates only inside the known neighborhood, so there are no boundary terms and no charge for the number of support components. Equations (W4) and the last inequality give
\[
 \left|\mathcal F_h(b e^{i\psi_n/h})(\eta)\right|
      \le C_{k,L} h^{k-1/2-D-ak/L}\sigma_\eta^{-k}.
\]
Integrating the square outside the thickened set (or bounding by the integral of \(\sigma_\eta^{-2k}\) over \(\mathbb R\)) gives the \(L^2\) exponent
\[
             k(1-a-a/L)-D-(1-a)/2 .
\]
For any desired power first choose \(k\) large enough, then \(L>k\) with \(a/L<(1-a)/2\). This is possible for every fixed \(a<1\), no matter how far beyond the ordinary Ehrenfest frequency scale. For \(a=1\) this argument deliberately gives nothing.

Finally reconstruct the operator with the incoming semiclassical Fourier inversion \((2\pi h)^{-1/2}\int \chi(\theta)\widehat u_h(\theta)e^{ix\theta/h}\,d\theta\). Cauchy–Schwarz on the fixed \(\theta\) support costs only \(C h^{-1/2}\), absorbed in the arbitrary preceding power. Apply the same argument with the original incoming and final chart op-norm remainders, and use compact exact input cutoffs as in §3. This proves (W1), including the \(L^2\to L^2\) norm and the **sharp** Fourier projection. If \(\Gamma_{\mathcal Q}\) is the union of a cloud's projections, outside its thickening is contained in each word's outside set, so summing incurs only \(|\mathcal A|^{C_0\log(1/h)}\), a fixed polynomial.

## 5. Actual stopped geometry and smooth moving strong charts

The local Jacobian shadowing and distortion here use the *actual* map. Choose the word balls centered in \(\mathcal T\). Each realized finite trajectory determines a small pseudo-orbit of its chosen centers in \(\mathcal T\), extended at the ends by the exact orbits of those centers. Shadow by a trapped point \(p\), with \(C_R\epsilon\) time-uniform error. For explicit Lipschitz-scale shadowing one may subdivide the \(\Phi\) pseudo-orbit into \(R\) exact \(F\) steps with jumps only at block boundaries. In adapted torus coordinates the linear hyperbolic error recurrence has a bounded inverse on two-sided \(\ell^\infty\) (sum the stable and unstable geometric series); the displacement correction for the actual \(F\) is a contraction because its nonlinear derivative is fixed and tiny. Thus a real-lift correction of size at most a constant times the maximum pseudo-error exists uniformly. Use the exact same finite lift choices at small jumps. At block times the shadow stays in a fixed locally maximal neighborhood of the coded \(\mathcal T\), hence is in \(\mathcal T\). Distinct realizing trajectories of the same word remain \(O_R(\epsilon)\) close to this reference at all recorded dates. Include time \(n\) by one extra actual step.

For a terminal point \(x\in V_{\mathbf j}^+\), let \(u=W^u_{\rm loc}(p)\cap W^s_{\rm loc}(x)\) at the terminal date, where now \(p\) denotes the terminal trapped reference. Backward iterates of \(u\) contract toward those of \(p\) along the unstable plaque. Since \(x\) and \(p\) shadow at all dates, the stable arc joining \(u\) to \(x\) remains a single short plaque at all backwards recorded dates: inductively choose \(\epsilon\) sufficiently smaller than the chart radius divided by the one-block inverse Lipschitz bound; one backwards step of a short arc remains in the local plaque, and the endpoints' \(O_R(\epsilon)\) distance bounds the arclength there by \(C_R\epsilon\). Forward from the earliest date, any point of this stable arc stays within \(C_R\epsilon(\nu_1^k+\nu_1^{n-k})\) of the reference at the \(k\)-th date, by stable contraction on the arc and backward unstable contraction on \(u\)'s leaf, for fixed \(\nu_1<1\). The sum of Hölder powers of these distances is bounded independently of \(n\), so the full stable Jacobian on the arc is at most a fixed constant times that of the reference. Hence
\[
 d(V_{\mathbf j}^+,W^u_{\rm loc}(p))\le C/J^+_{\mathbf j}
\]
for the stable expansion \(J^+_{\mathbf j}\) backwards along that trapped reference. The same argument in opposite time gives the analogous input distortion. At the stopped \(J^+_{\mathbf j}\asymp h^{-a}\), the width is \(Ch^a\). This is a local geometric-bundle estimate, not an estimate from counting the box dimension of the trap.

For completeness, the smoothness of the moving-center strong chart can be pinned by a direct slope equation, also independently supplied by the auditor. The actual near-linear invariant cone transform in a fixed symplectic eigenbasis has derivative in slope \(\lambda^{-2}+O(\tau)\) and argument pullback bounded by \(\lambda+O(\tau)\). Thus for any fixed small \(\beta>0\) (e.g. \(1/4\)), \((\lambda^{-2}+O(\tau))(\lambda+O(\tau))^{1+\beta}<1\). Differentiate the iterated slope transform: the leading \(C^1\) and Hölder-derivative coefficients are bounded by these products with exponent \(1\) and \(1+\beta\); lower terms are bounded using smoothness of the fixed map, compactness, and the already bounded easier norms. Uniform convergence of the cone transform and these estimates give the actual \(C^{1+\beta}\) bundles (apply the inverse map for the other bundle). The smooth leafwise flattening and its uniform bounds can equivalently be constructed by the full-interval graph transform in §2 along exact central orbits, whose \(C^r\) contractions there are uniform.

Along an exact central orbit choose those normalized smooth weak charts. The transition has \(Y(x,0)=A(x)\), \(H(x,0)=0\), \(H_\xi(x,0)=1/A'(x)\) by symplecticity. Let \(s\) be the invariant unstable slope in a weak chart and \(q(x)=\partial_\xi s(x,0)\). Differentiate
\[
 s_+(Y,H)=(H_x+H_\xi s)/(Y_x+Y_\xi s)
\]
at \(\xi=0\); since \(s(x,0)=s_x(x,0)=0\), this gives
\[
 q_+(A(x))=H_{x\xi}(x,0)+q(x)/A'(x).
\]
The inverse \(A^{-1}\) contracts on each chart interval to a strict subinterval of the previous one by §2. Iterating this affine simple transport backward from zero yields smooth approximants; at derivative order \(r\) the diagonal contraction is \(\le\nu^{r+1}\), with bounded lower-order jets. The same finite triangular product estimate as above, now with base \(\nu<1\), makes the approximants Cauchy in each \(C^r\). The unique bounded solution is the actual \(q\) by contraction in \(C^0\). This proves its uniform leafwise \(C^\infty\) estimates over all centers.

The unstable holonomy in weak charts solves \(d\xi/dx=s(x,\xi)\), and is \(C^{1+\beta}\) with uniform constants. If \(g_0(x,\zeta)\) is its graph with \(g_0(0,\zeta)=\zeta\), then \(d(x):=\partial_\zeta g_0(x,0)\) solves \(d'=q\,d,\ d(0)=1\); it is smooth positive with all derivatives uniform. The canonical cotangent change \(x\mapsto\int_0^x d(s)ds,\ \xi\mapsto\xi/d(x)\) gives the strong chart with
\[
  g(y,0)=0,\qquad g(0,\zeta)=\zeta,\qquad
  \partial_\zeta g(y,0)=1,\qquad
  g(y,\zeta)=\zeta+O(|\zeta|^{1+\beta}),
\]
and all chart derivatives uniformly bounded. Its center differential is the same normalized one. Quantized cutoffs on their common fixed neighborhoods can be taken uniformly of each fixed symbol order (local graph phase in finitely many canonical projection types, with uniform inverse-function and stationary phase constants). The resulting \(B_\rho\) is uniformly admissible even when \(\rho\) depends on \(h\).

Take a cloud with reference \(\rho\) as in the local stable-transversal construction, with every output point at distance \(Ch^{b}\) of \(W^u_{\rm loc}(\rho)\), \(b=1/(1+\beta)\), and take the fixed stopped scale \(a>b\). Its chosen reference can be taken within \(C_R\epsilon\) of the final word-ball image center: both come from trapped shadows of words with the same last letter, and the transversal may be based on one such shadow so that local product lies in the same \(O_R(\epsilon)\) neighborhood. If desired enlarge the single fixed strong-chart radius before shrinking \(\epsilon\). This proves the final (W2) for those moving charts. In it, let \(\zeta_p\) be the constant unstable label of the word-shadow leaf. By a point of \(V_{\mathbf j}^+\), Lipschitz holonomy, and the two distance bounds, \(|\zeta_p|\le C(h^b+h^a)\). On the whole leaf projection the displayed strong-chart expansion gives momentum \(\zeta_p+O(h^{b(1+\beta)})=\zeta_p+O(h)\). The additional width \(Ch^a\) of the stopped word puts its entire actual projection inside \(\zeta_p+[-C'h^a,C'h^a]\). This proves the diameter hypothesis of (W1), with no global dimension-to-porosity argument.

## 6. Boundary of this result

The proven local bridge is exactly the uniform stopped-word claim of §§5B–5C: historical WKB at arbitrary fixed logarithmic clock, followed by sharp Fourier microlocalization on the actual width \(h^a\) and summed over clouds. Its construction uses only the already-localized physical FIO, the true graph \(\Phi\), and supported small-chart transitions. It is not an invocation of Vacossin's full open-map theorem or its literal closed tails. It does not prove a new claim for \(n\) superlogarithmic, alter \(\tau\), or yet settle the remaining adapted cloud/Cotlar/FUP estimates for the complete block gap. Those must be checked separately before combining this lemma with the multi-block exponential Fresnel bridge.

Independent audit (packaged): W1–W5 PASS. Pin the incoming momentum support explicitly: choose \(\chi=1\) on the momentum projection of the first small cutoff (with a fixed margin), and \(\operatorname{supp}\chi\subset(-L\epsilon,L\epsilon)\), so an incoming \(\theta\) indeed defines the full horizontal initial graph in the cone box. The terminal cloud/Cotlar assembly remains separate.
