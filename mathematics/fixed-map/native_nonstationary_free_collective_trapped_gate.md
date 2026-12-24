# Positive trapped-measure free quantum gates and a collective constant-loss logarithmic block

**Registry:** BGS-TRACE-1270.

**Theorem (actual free collective gate).** For the literal four-copy tensor \(Q_N=(\operatorname{Ad}U_N)^{\otimes2}\) and its actual hard Green total aperture \(P_G\) of small fixed physical radius \(C_G\tau\), the following conclusions hold. Use the conjugated parallelogram relation and its actual trapped equilibrium measure (Haar-induced or the symmetric half-unstable-pressure Gibbs state) of native_positive_trapped_measure_moving_monitored_gate_fclt §§1–5. On sets of centers of measure ≥1/4−ε for every fixed ε>0, one can choose exact central subspaces contained in P_G, microlocalized at the four physical centers, and two logarithmic *free* intervals ending at \(L_+,L_-\), with a fixed number \(J_0\) of further endpoint P_G observations, such that every unit vector in the central subspace has a sum of the two actual endpoint directional squared norm deficits bounded below by a fixed positive constant. There are no moving projectors across either free logarithmic interior. The local subspace rank can grow like \(\exp(c\sqrt{\log N})\).

Moreover, for the Haar-induced trapped measure, choose any Hölder exponent β>0 of the actual inverse conjugacy and any fixed 0<ζ<1/2. There are common integer clocks \(L_+,L_-\sim \log(1/h)/(2\bar f)\), an exact **collective orthogonal projection** \(E_N\le P_G\) of rank
\[
                       \operatorname{rank} E_N
                          \ \ge\ c\,N^{(3-6\zeta)\beta}/\log N ,
\]
and a fixed \(\vartheta<1\) for which
\[
                  \|B_+ E_N B_-^*\|\le\vartheta,             \tag{1}
\]
where \(B_\nu\) is the actual unrestricted \(Q_N^{\nu L_\nu}\) followed by the same fixed number of one-step observations by P_G at the successive endpoint dates, including its first endpoint. Thus the chronological block (1) has only its exact common central projector and these bounded endpoint observations. This **does** give a coherent collective *selected subspace* contraction, unlike a sum of different moving-projector histories. It is proved by positive spectral extraction from a common deficit operator, not by claiming all center projections commute or all their coherent combinations contract.

Finally the high-occurrence signed sector of the exact projection-word expansion built from this selected successful logarithmic block has norm \(O(e^{-c m/\log N})\) at \(m\asymp N\), as described in §5. These results still do not prove that arbitrary quantum histories enter the selected gates with positive enough frequency, or evaluate the full trace. No whole-aperture norm contraction or BGS asymptotic is asserted.

The new input is a uniform nonstationary analytic saddle chart construction used only to reduce each **fixed time step** to a mixed-action Hamiltonian with controlled quantum moment cost. It permits a true logarithmic free-state comparison even at varying centers. All fixed-chart plane-comb, FIO quotient and uniform sampling tools used below are in the independently audited native_high_rank_fixed_quadruple_logarithmic_moser_escape, including its weighted Schwartz remainder clarification. Here is a proof without any time-dependent unverified quantum Birkhoff normal form or growing-time Egorov.

## 1. Uniform analytic leaf linearizations and symplectic moving saddle axes

Use G in the physical state-map orientation, near the bare hyperbolic integer S (or its inverse consistently). The analytic map has uniformly bounded local holomorphic extensions and derivative estimates around every real torus point, by the fixed small analytic Hamiltonian kick. Orient its real invariant unit vectors \(e_u(x),e_s(x)\) near the two bare directions; their symplectic pairing \(d(x)=\omega(e_u,e_s)>0\) stays uniformly bounded below. Use the symplectic tangent frame \(v_u(x)=e_u(x),v_s(x)=e_s(x)/d(x)\). In these frames
\[
       DG(x)v_u(x)=a_x v_u(Gx),\quad
       DG(x)v_s(x)=a_x^{-1}v_s(Gx),\qquad 5<a_x<7 .
\]
The frames are continuous (indeed Hölder) in x. The near-bare cone estimates are the same admitted bounds as in the moving monitored theorem. Each centered map in its source/target tangent frames therefore has form
\((u,v)\mapsto(a_x u+f_x(u,v), a_x^{-1}v+g_x(u,v))\)
with the holomorphic remainders vanishing to second order and with all derivatives of fixed order bounded uniformly on one fixed complex polydisc. For torus lifts use centered real displacements; all such small charts represent the correct periodic map with the appropriate integral deck translation. In conjugate quantum legs the usual momentum reflection maps physical to standard symplectic coordinates; composing both source and target chart with the corresponding second sign reflection restores the same formulas.

For clarity uniform analytic unstable leaf charts here can be built directly. On a small fixed complex u-disc |u|≤r choose graphs \(v=\phi(u)\), \(\phi(0)=\phi'(0)=0,\ \sup|\phi'|\le C r\). Under the forward map solve \(u'=a_xu+f_x(u,\phi(u))\) for u when |u'|≤r, by the contraction \(u=a_x^{-1}[u'-f_x(u,\phi(u))]\). For sufficiently small r, the inverse maps into |u|≤r/3, with derivative ≤1/3, by the uniform Taylor bounds and a_x>5. The graph transform is \(a_x^{-1}\phi(u)+g_x(u,\phi(u))\). It preserves the normalized value and slope at 0; differentiation gives derivative bound \((a_x^{-1}Cr+O(r))/(a_x-O(r))\le Cr\) for suitably large fixed C. The difference of two inverses is ≤O(r) times the sup norm of the graph difference (use \(\partial_v f_x=O(r)\) and the preceding contraction); the new graph difference is then ≤\((1/5+O(r))\) times that old difference, as \(\partial_v g_x=O(r)\) and the graph slopes are O(r). Thus taking zero graphs at \(G^{-m}x\) and transforming to x converges uniformly geometrically to analytic graphs on the same disc; all fixed derivatives on smaller discs are uniform by Cauchy. Finite transforms depend continuously on x, so do their limits. They describe the actual local unstable leaf, since their inverse images contract geometrically in the graph coordinate and hence in physical distance. The stable leaves are obtained in the same manner for G^{-1} in the interchanged frames. This argument uses the analytic map and uniform hyperbolicity, not the globally transverse analyticity of a foliation.

Along the unstable leaf the graph parameters transform by \(p_x(t)=a_x t+O(t²)\), with uniform analytic remainders. They may be linearized *nonstationarily* on one uniform smaller disc. Let \(t_{-n}\) be its actual inverse leaf coordinate at \(G^{-n}x\) starting with t at x, and let \(A_n=\prod_{k=-n}^{-1} a_{G^kx}\). Each inverse coordinate map has derivative/in-disc Lipschitz bound ≤.3 after shrinking the disc (a_x≥5), so \(|t_{-n}|\le .3^n|t|\). It differs from its inverse linear term by \(O(|t|²)\) with uniform constants. Hence
\[
       |A_{n+1}t_{-n-1}-A_n t_{-n}|
                  \le C7^{n+1}(.3)^{2n}|t|².
\]
This is summable uniformly on the complex disc since \(7(.3)^2<1\). The limit \(\varphi_x(t)=\lim_n A_n t_{-n}\) is analytic with derivative one at 0, uniformly bounded analytic derivatives, and is continuous in x by uniform convergence. The same properties hold for its analytic inverse on a uniform smaller disc by the elementary holomorphic inverse theorem with uniform derivative margin. The index shift in the product gives the exact equality \(\varphi_{Gx}(p_x(t))=a_x\varphi_x(t)\) wherever both points lie in the small charts. The inverse leaf parametrization in this new coordinate will be denoted \(\gamma_{u,x}(t)\), with tangent \(v_u(x)\). Apply the identical inverse-product construction with the expanding dynamics G^{-1} on the stable leaves and their frame \(v_s\). It yields \(\gamma_{s,x}(t)\) with tangent \(v_s(x)\) and exact stable scaling by \(a_x^{-1}\) under G. These parameters extend along each global leaf by either iterating toward smaller parameters and then applying the actual finite map, as in the fixed saddle construction.

Extend the two normalized axis parametrizations to a genuinely symplectic local chart uniformly. In centered plane lifts set
\[
 C_x(u,v)=\gamma_{s,x}(v)+b_x(v)[\gamma_{u,x}(u)-x],
     \qquad b_x(v)=\det(\gamma'_{u,x}(0),\gamma'_{s,x}(v))^{-1}.
\]
The determinant is one at v=0; shrink uniform discs so it stays nonzero. This chart maps each axis pointwise to its desired parameterized leaf. Its area density \(\rho_x(u,v)=\det DC_x(u,v)\) obeys \(\rho_x(0,v)=1\) exactly, and is close to 1 near 0 uniformly, by the chosen symplectic tangents and analytic bounds. Hence the real analytic Darboux map
\[
       \Psi_x(u,v)=(u,\int_0^v \rho_x(u,t)\,dt)
\]
has determinant \(\rho_x\), fixes both axes pointwise, and has a uniform local analytic inverse. Thus \(\kappa_x=C_x\Psi_x^{-1}\) is a true symplectic moving chart taking the same normalized axes into the physical leaves. Its analytic seminorms and those of its inverse on fixed sufficiently small charts are uniform in x, and the family is continuous in x. The proof uses only ordinary inverse-function estimates with a uniform derivative margin.

Write \(D_a^{\rm cl}(u,v)=(a u,a^{-1}v)\) and
\(H_x=\kappa_{Gx}^{-1}G\kappa_x\).
The latter is symplectic, and its restriction to each axis is exactly \(D_{a_x}^{\rm cl}\). Therefore the real analytic near-identity symplectic map \(\widetilde H_x=(D_{a_x}^{\rm cl})^{-1}H_x\) fixes both axes, and if its coordinates are (U,V), then
\[
            U-u=u²v\,R_x(u,v),\qquad
            V-v=uv²\,S_x(u,v) .                               \tag{2}
\]
Indeed each difference is divisible by uv because it vanishes on both axes. The symplectic determinant condition on the stable axis (u=0) gives \(\partial_u U(0,v)=1\), since V(0,v)=v and U(0,v)=0; hence U−u has a second u factor. The condition on the unstable axis gives the second v factor for V−v. All these analytic coefficient divisions preserve uniform compact derivative bounds (Taylor integral/holomorphic Cauchy). This exact mixed-axis normal form does not assert that the full map preserves uv or any nonlinear homogeneous conjugacy.

## 2. Mixed-action local Hamiltonian and the actual quantum one-step estimate

On a uniform sufficiently small chart, the mixed map \(\widetilde H_x\) from (2) has a type-two generating function
\[
                       F_x(u,V)=uV+u²V² b_x^*(u,V).
\]
Indeed solve the second output V for v at fixed u (uniform inverse near identity); the exact symplectic one-form relation produces a generating function with \(\partial_u F=v\), \(\partial_V F=U\). The inverse relation from (2) gives \(v-V=uV²\widetilde S_x(u,V)\); integrate in u and use U(0,V)=0 to choose the additive constant so \(F_x-uV\) is divisible by \(u²V²\). The functions b_x^* have uniform analytic seminorm bounds on a fixed smaller chart. Interpolate \(F_{x,t}=uV+t u²V²b_x^*\), (0\le t\le1\). Their mixed Hessian remains invertible on the uniform small chart; the corresponding canonical maps interpolate the identity and \(\widetilde H_x\). In destination variables (U,V) the associated time-dependent real Hamiltonian is
\(K_{x,t}(U,V)=\partial_t F_{x,t}(u(U,V,t),V)\).
This identity follows by differentiating v=∂u F_t at fixed source u,v and U=∂V F_t; the Hamilton equations for K then give exactly the resulting \(\dot U,\dot V\). Since U/u is analytic and nonzero there, K has the form
\[
                         K_{x,t}(U,V)=(UV)^2 k_{x,t}(U,V).
\]
Use a fixed smooth compact cutoff to extend k by zero outside a slightly larger chart, retaining the exact local interpolation on an inner flow tube. Uniform derivative bounds in x,t are preserved (t derivatives here are smooth ordinary derivatives). Let \(\mathcal W_{x,h}\) be the corresponding real unitary time-dependent semiclassical propagator over 0≤t≤1 on the plane. Its standard fixed-time FIO graph on the inner chart is the exact nonlinear part \(\widetilde H_x\). The proof needs no microlocal approximation to this local Hamiltonian at a large propagation time.

With p=u v and \(I_h=p^w=(u hD+hD u)/2\), we have the uniform operator estimate
\[
       \|K_{x,t}^w f\|\le C(\|I_h² f\|+h\|I_h f\|+h²\|f\|).
                                                               \tag{3}
\]
To see it directly, \(p\#p=p²+h²/4\) in Weyl calculus. The composition of k^w with I_h² has symbol \(k\#(p²+h²/4)\); as the second symbol is polynomial, its expansion terminates at order four. The zeroth term is kp², the first derivative term is a fixed multiple of h\(\{k,p²\}=2h p\{k,p\}\), and all higher terms are h² times uniformly bounded order-zero symbols (derivatives of compact k multiplied by fixed low-degree polynomials on its support). The first derivative term itself can be expressed as h times a bounded-symbol operator multiplied by I_h, up to O(h²), by the same terminating Weyl product with p. The ordinary order-zero uniform norm bound proves (3) on Schwartz, hence on the displayed moment domains by closure/density as needed. This is exact at every h, not an assumption of small nonlinear wavefunction phase. The spectral inequality for selfadjoint I_h, \(h|t|\le(t²+h²)/2\), also bounds the middle term by the other two, in operator norm.

By Duhamel comparing the true unitary \(\mathcal W_{x,h}\) to the identity on the same input f, (3) gives
\[
                    \|(\mathcal W_{x,h}-I)f\|
                     \le C(h^{-1}\|I_h² f\|+h\|f\|).
                                                               \tag{4}
\]
The local model for H_x is then \(D_{a_x}\mathcal W_{x,h}\) where \(D_a f(u)=a^{-1/2}f(u/a)\). Its graph exactly equals the actual centered graph between the two normal charts.

Let J_{x,h} be the fixed-chart plane-to-torus insertion of \(\kappa_x\) constructed as in native_high_rank_fixed_quadruple_logarithmic_moser_escape §2, using a uniform smaller compact support in the chart domain. All local graph phases, amplitudes and microlocal unitarity corrections may be chosen with bounded fixed symbol seminorms over this family: the canonical maps and inverses have uniform analytic derivative bounds, coordinate frames stay near a fixed symplectic matrix, and one can use the same nondegenerate type of generating graph phase on the uniform small chart, with only its bounded real physical center translation varying. Choose physical lifts of x in a bounded fundamental set, so all one-step deck recenterings are bounded integer vectors and their comb effects are unit scalars. The fixed-time actual plane metaplectic and finite-symbol kick obey the uniform weighted semiclassical Schwartz estimates and exact comb intertwinement from that note; thus the local FIO quotient comparison, including negligible off-chart residuals after normalized sampling, is uniform in x. In particular the order-zero quotient comparing \(U_N J_{x,h}\) and \(J_{Gx,h}D_{a_x}\mathcal W_{x,h}\) on a fixed inner source cutoff has principal amplitude of modulus one. The additive action difference on this connected overlap and the quotient's value at the center are a scalar \(\omega_{x,h}\) of modulus one. Removing that scalar leaves a smooth leading symbol vanishing at the origin, whose operator norm on f is bounded by C(\|u f\|+\|hD f\|+h\|f\|), by the same linear coordinate factorization as in that note. The input outside the fixed source cutoff is controlled by the identical first-moment estimate. Therefore (4) gives the actual uniform one-step bound
\[
 \|(U_N J_{x,h}-\omega_{x,h} J_{Gx,h}D_{a_x})f\|
       \le C(\|u f\|+\|hDf\|+h\|f\|+h^{-1}\|I_h² f\|).   \tag{5}
\]
All constants are independent of x, h and clock. The reverse estimate with center Gx as input, dilation D_a^{-1} and scalar conjugate follows algebraically by applying U_N^{-1} and setting f=D_a^{-1}g in (5); the fixed bounded a scales the two first moments by bounded factors and leaves I_h invariant. Complex conjugate copies obey the reflected chart formulas and same estimate (linear dilation real, mixed action cost invariant under sign reflection). This is the crucial nonstationary **true** semiclassical propagator estimate used next, with exact free actual unitarity.

## 3. Good centers have a constant two-sided free uncertainty gate

The expansivity lemma of the two-sided fixed free uncertainty gate holds also for any **pair of physical orbits** of G, not just relative to a fixed point. Indeed G in real lifts is the integral bare map plus a fixed periodic f with Lipschitz O(τ); if two entire orbits have centered differences d_j of sup norm ≤1/100, then d_{j+1}=L d_j+e_j with \(|e_j|\le C\tau|d_j|\). No additional integer vector is possible by the small radius and bare norm ≤7. The two-sided geometric convolution in stable/unstable bare directions proves \(\sup|d_j|\le C'\tau\sup|d_j|\), hence d_j=0. The actual pin obeys C'τ<1. This is the uniform elementary expansivity used below.

Choose a fixed finite-dimensional Schwartz first-profile space, containing a fixed smooth compactly supported normalized profile g. Choose d=1/8 and M large, by exactly the two-projection position-momentum uncertainty argument of the independently audited native_two_sided_free_uncertainty_gate_fixed_quadruple §3. Thus for every entangled unit tensor profile with its designated first (winning) leg in this space,
\[
       \|1_{d\le|u_*|\le M}f\|²+
       \|1_{d\le|D_{u_*}|\le M}f\|²\ge .8.                \tag{6}
\]
The Fourier convention in this unscaled plane coordinate is phase e^{-iuζ}, so the two central band projections' product HS norm is \(\sqrt{4d²/(2\pi)}\); this proves the lower mass and the upper tails are uniform on the finite Schwartz span.

Choose a fixed s>0 sufficiently small for |t|≤7sM to be in both local leaf parametrizations at every center and for all their iterates in the contracting (opposite) direction to stay within 1/100 of the moving center, by uniform local scale contraction. For any center x and any \(sd\le|t|\le7sM\), the nonzero leaf point \(\gamma_{u,x}(t)\) must leave that 1/100 radius from the center orbit at some time in the expanding direction, by the two-sided expansivity just proved. The same holds for \(\gamma_{s,x}\) along backward time. By continuity of the leaf parametrizations in x,t and compactness of the torus and this real parameter shell, there is a **uniform finite integer J₀** by which this strict escape has happened at some intermediate date for each point. This J₀ and s are chosen now, before any additional finite observation-time parameter J. No quantitative radius of analyticity relative to τ is needed. If the other three physical endpoints are at their center orbit values, the total physical chord differs by just the escaping displacement of the winning leg (up to its sign). Each center quadruple belongs to \(\mathcal R_\chi\), so its total chord on every date is <104τ. Choose a fixed smooth total loss b≥0,≤1, supported outside the Green aperture and identically one beyond, say, adapted physical distance 1/200 from zero total. Then the sum of its actual future/negative snapshots j=0,...,J₀ is ≥1 on the respective one-axis shell with the other legs at their center orbits. Its exact diagonal multiplier b_N obeys 0≤b_N≤I−P_G.

Use the good-center FCLT of native_positive_trapped_measure_moving_monitored_gate_fclt, with stopping threshold now \(A_N=\log(s/\sqrt h)\). Use the true adapted logs in this moving symplectic frame, namely the forward sums of log a_x and the backwards past sums of log a_x (the backwards *unit* stable sums previously used differ by the bounded angle coboundary). All increments remain in [log5,log7] and the same FCLT proof applies exactly; changing the threshold by a fixed constant or the bounded derivative norm coboundary has no effect on it. Thus on a set of trapped Gibbs or Haar-induced centers of measure ≥1/4−ε, the same winning leg i_* has stopping lengths \(L_+,L_-\) with \(A_N\le a_{i_*}^\nu(L_\nu)\le A_N+\log7\) and gaps \(a_{i_*}^\nu(L_\nu)-a_i^\nu(L_\nu)\ge(b_0/2)\sqrt L\) for i≠i_*. Here \(L\sim\log(1/h)/(2\bar f)\), with fixed b₀>0. Both lengths are within O(√L) of L. We can retain fixed macro separation as in that theorem. Constants in the following quantum proof are uniform over this entire good set.

At the center in the winning leg use initial scaling \(\sqrt h\) of the fixed Schwartz profile space of (6). In each other leg use \(K=\lfloor\exp(b_0\sqrt L/16)\rfloor\) disjoint normalized smooth bumps on a fixed compact positive interval [1,2], with jth derivative norm ≤C_j K^j. In addition include the fixed normalized compact g scaled to width \(K^{-1/2}\) near 0, disjoint from [1,2] for all large K (choose g supported in a bounded neighborhood of 0). This gives K+1 dimensional spaces with the same derivative bounds and uniformly bounded position support, including that additional profile. Initially scale each nonwinner by \(\sqrt{hK}\). In each leg the exact model linear dilations along the true variable multipliers act by the product of those multipliers. Uniformly for arbitrary entangled unit profiles, in both time directions the winner's growing moment equals O(\sqrt h e^{a_*^\nu(j)}) and its contracting moment is O(\sqrt h e^{-a_*^\nu(j)}). Each nonwinner has both initial moments ≤C\sqrt{hK}, growing/contracting by its true products; all action invariants have \(\|I_h² f_{\nu j}\|\le C h²K²\) (winner K=1), by the exact dilation invariance and compact profile derivative bounds. Stop the model approximation J fixed dates *before* each actual winning threshold, at \(T_\nu=L_\nu-J\), positive for large N. The first growing spread there is ≤\(7s5^{-J}\). The other three growing spreads already vanish uniformly, even at L_ν, because
\[
          \sqrt{hK}e^{a_i^\nu(L_\nu)}
                       \le7s\sqrt K e^{-b_0\sqrt L/2}=o(1).
\]
Every contracting moment is bounded by its initial o(1) value. The normal-chart insertions in (5) are now taken at the four actual moving centers each date; multiply their scalar phases at every step. True unitary telescoping uses (5) on the explicit model profile at that date and geometric sums of its growing/contracting moments. It gives the actual free comparison, for both directions,
\[
 \|Q_N^{\nu T_\nu} J_{Z,h} f_0
                  -\omega_{\nu,Z,h}J_{Z_{\nu T_\nu},h}f_{\nu T_\nu}\|
                     \le C(7s5^{-J})+o(1).                 \tag{7}
\]
Here J_{Z,h} is the tensor of the four initial chart insertions; the phase is a unit scalar, the constant C is independent of J and all good centers, because charts and profiles were uniformly chosen. The action term is O(L hK²)=o(1). No growth of unitarity errors across variable charts is introduced: the telescope uses the actual unitary in the induction, not operator multiplication of chart norms at each step.

The initial moments are uniformly o(1), and the actual center total lies <104τ. The local chart Gram comparison and the exact smooth total aperture cutoff supported within P_G give the initial polar isometric embedding T_{Z,h} of the full scaled profile space into P_G, differing from \(J_{Z,h}f_0\) by o(1) in operator norm, exactly as in the earlier Moser proof. Constants are uniform over good centers and the rank is at least (K+1)^3 times the fixed first-profile dimension. Denote its orthogonal range E_{Z,N}. Use (7) with the initial polar-normalized state.

We compare b_N at the actual endpoint dates \(\nu(L_\nu+j)\), 0≤j≤J₀. Relative to the interior model (7), these are only J+j fixed additional steps of the actual physical map. Fixed-time Egorov in the current moving normal charts, uniformly over their compact family, expresses each expectation by the corresponding smooth classical loss pulled back to the local physical charts, with fixed-J error o(1) in op norm. The leading compact symbol is nonnegative (pulled-back nonnegative loss times squared chart cutoff). Restrict to the first expanding axis: other three legs' both moments tend to zero, and in the winning leg the contracting moment does too. Factoring the difference from its axis restriction into those vanishing coordinate components and using bounded-symbol Weyl composition gives o(1) expectation error uniformly on every profile (for the backward expanding momentum axis conjugate by the ordinary Fourier transform on that first plane coordinate). On the shell d≤|y|≤M for y the first unscaled position or momentum, all chart cutoffs are one for sufficiently large fixed J; the interior-axis position/momentum parameter equals \(\sqrt h e^{a_*^\nu(T_\nu)}y\), and the subsequent J actual steps take it **exactly** along that axis to parameter \(\sqrt h e^{a_*^\nu(L_\nu)}y\) at its new moving center. Its absolute value belongs to [sd,7sM], uniformly in the fluctuating threshold overshoot. The sum of its next J₀ actual losses is ≥1 by the uniform leaf-ray property above with other center coordinates. Outside the shell the axis loss symbols are nonnegative. Summing the two directions therefore gives ≥.8−o(1) on the models by (6). Comparing by (7) to the actual freely evolved states costs at most \(2(J₀+1)(2+C7s5^{-J}+o(1))(C7s5^{-J}+o(1))\). Choose fixed J sufficiently large after s,J₀ so this is <.2, with margin. Constants of subsequent fixed-J Egorov may depend on J but then tend to zero as N→∞. Since b_N≤I−P_G, for all large N and every unit \(\psi\in E_{Z,N}\) we have proved the actual free loss inequality
\[
      \sum_{\nu=\pm}\sum_{j=0}^{J_0}
                  \|(I-P_G)Q_N^{\nu(L_\nu+j)}\psi\|²\ge 1/2.       \tag{8}
\]
This statement is uniform over every good center and every entangled profile vector. The chronological endpoint-only monitoring converts it to
\[
       \|B_+\psi\|²+\|B_-\psi\|²\le2-c_0,\qquad c_0>0      \tag{9}
\]
uniformly on E_{Z,N}, where B_ν has no central projector in its definition: it is \(P_G Q_N^\nu P_G\cdots Q_N^\nu P_G Q_N^{\nu L_\nu}\), with (J_0) one-step factors after the first endpoint. The proof is the exact finite discard telescope over these fixed endpoint dates only: each free loss in (8) is at most \((1+\sqrt{J_0+1})²\Delta_\nu\), \(\Delta_\nu=1-\|B_\nu\psi\|²\). Sum as in the independently audited fixed two-sided free proof. For example \(c_0=1/[2(J_0+1)(1+\sqrt{J_0+1})²]\) works. This proves the first announced local, constant free-gate assertion. Its center rank ≥exp(c√logN) follows from our nonwinner profile count; its wavefunction comparison never inserted a moving projection.

## 4. Collective common-time rank extraction by a positive deficit trace

Now use the Haar-induced good-center measure for the rank estimate. There are at most O(L) pairs of possible positive/negative integer threshold lengths (each in an interval of width O(√L)), and four choices of winning index. Choose a bin with common pair \((L_+,L_-)\) and common winning index, whose center measure is ≥c/L. All their actual directional operators B_ν in (9) are **exactly identical**: the free duration is common and the endpoint projections are all the same P_G at the same extra dates, independent of center. This removes the moving-projector coherence obstruction.

Let \(d_N=h^{1/2-\zeta}\) and choose a maximal d_N-separated finite set of these good centers. The Hölder inverse ball estimate proved in the preceding FCLT theorem §4 gives its count M_N≥c \(d_N^{-6\beta}/L\); ambient packing bounds M_N above by a fixed polynomial in N. At every such center, one of the allowed vectors in E_{Z,N} is a true coherent-scale chart packet in all four inputs. In the winner use the single chosen fixed normalized compact g; in other legs use the additional shrinking profile of width K^{-1/2}, which after its \(\sqrt{hK}\) scaling equals precisely the same \(\sqrt h\)-scaled g. Let \(v_Z\) denote this tensor plane profile inserted by \(J_{Z,h}\) and then projected to P_G and normalized. It belongs to the range E_{Z,N} by its definition as the full projected profile range; no statement is needed about which unscaled profile the polar embedding maps to that exact vector.

We spell out why these actual local packet vectors at separated centers have negligible overlaps despite the nonlinear chart shapes. For any single physical coordinate write V for the exact Weyl character of that coordinate (position or momentum), and subtract its value at the center x: T_{V,x}=V−e(coord(x)). The following estimate holds uniformly for the unprojected coherent-scale chart packet \(v_Z^0=J_{Z,h}\bigotimes D_{\sqrt h}g\), for every fixed m:
\[
                             \|T_{V,x}^m v_Z^0\|=O_m(h^{m/2}).
                                                               \tag{10}
\]
Indeed conjugate the fixed symbol of T through the local FIO chart using ordinary fixed-time full symbol calculus on the inner chart. Its principal symbol vanishes at zero, and every coefficient has fixed compact smooth seminorm bounds uniformly as in §2. The m-fold Weyl product then has at order \(h^j\) a coefficient vanishing to order at least \(\max(m-2j,0)\) at zero: each derivative of a principal factor can lose at most one vanishing order, there are at most two derivatives per composition order, and each nonprincipal substituted factor loses at most one vanishing order while costing at least one power of h. This elementary counting can be proved directly by induction with the Weyl product expansion. After scaling by D_{√h}, its symbol at order j is bounded with any fixed required derivatives by \(C h^{j+\max(m-2j,0)/2}\langle u,\xi\rangle^{O(m)}\). This follows by Taylor's integral bound at zero and the compact uniform seminorms, including the outer rescaled chart cutoff. Quantization now has effective parameter 1 under this scaling; these polynomial-symbol estimates bound its action on the fixed Schwartz profile in L² (ordinary weighted pseudodifferential estimate, or repeated integration by parts of its kernel on the Schwartz input). Thus the output norm is O(h^{m/2}); take a sufficiently high fixed expansion order for the remainder. All microlocal cutoff errors on a fixed √h-scaled Schwartz packet are O(h^A) for all A, also in the weighted semiclassical norms used for actual comb sampling in the parent theorem. This verifies (10) directly in the actual finite space. The same argument applies to the two exact commuting **total** physical chord unitaries with their values subtracted at the center total (principal symbols vanish at the full center).

The center total has margin from the complement of P_G. For a fixed such complement at least one of its total physical coordinate phases differs from the center's value by a fixed positive amount depending on τ. Thus (10) with arbitrary m and the exact diagonal total character spectral projections show \(\|(I-P_G)v_Z^0\|=O_A(h^A)\) for every A. The chart norm is 1+O(h^A) at arbitrary A by its exact microlocal isometry. Consequently \(v_Z\) differs from normalized \(v_Z^0\) by an arbitrary-power-small error. At distinct separated centers at least one physical coordinate differs by ≥c d_N in circle distance. Insert its two disjoint spectral coordinate bands about those two centers, each of radius c d_N/4. On the complementary spectrum the absolute coordinate-unitary difference from its center is ≥c' d_N. Equation (10) bounds the norm outside each packet's own band by O_m((√h/d_N)^m)=O_m(h^{mζ}); hence their overlap is smaller than every inverse power, uniformly over this separated family. The polynomial upper count permits the row/column Schur bound
\[
                        \left\|\sum_Z |v_Z\rangle\langle v_Z|\right\|
                                                       \le1+o(1),
\]
and their Gram is I+o(1), in particular the span V_N has dimension exactly M_N and is contained in P_G. No orthogonality between the full center-dependent subspaces or their propagated ranges was assumed.

On the common finite tensor space the exact operator
\[
                          H=2I-B_+^*B_+-B_-^*B_-
\]
is positive and ≤2I, by contractivity. Equation (9) gives \(\langle v_Z,Hv_Z\rangle\ge c_0\) for every selected vector. Let Π_V be the orthogonal span projector. The Bessel bound just proved implies
\[
           \operatorname{Tr}(\Pi_V H\Pi_V)
                \ge (1+o(1))^{-1}\sum_Z\langle v_Z,Hv_Z\rangle
                \ge (c_0/2)M_N
\]
eventually. Since \(\Pi_V H\Pi_V\) on V_N is positive ≤2I, at least \(c_0 M_N/8\) of its eigenvalues are ≥c_0/4 (otherwise the trace bound is violated, or use the elementary bound \(\operatorname{Tr}\le2q+(c_0/4)(M_N-q)\)). Let E_N be the spectral subspace of those eigenvalues inside V_N; it is exact orthogonal, E_N≤P_G, with rank of the claimed size, and \(\langle\psi,H\psi\rangle\ge c_0/4\) for every unit \(\psi\in E_N\). Finally use the exact normalized intermediate-vector argument as in the two-sided free theorem: for unit g put a=\(\|E_N B_-^*g\|\), and if a>0 use \(\psi=E_N B_-^*g/a\). Then \(\|B_-\psi\|\ge a\) and \(\|B_+\psi\|²+\|B_-\psi\|²\le2-c_0/4\); if a² small the product contracts trivially, otherwise the latter bound yields \(\|B_+E_NB_-^*\|\le\sqrt{1-c_0/16}<1\). This proves (1) as a genuine coherent collective contraction of the extracted common central subspace. It derives from the positive deficit trace, not from a presumed superposition of moving monitored gates.

## 5. Exact signed high-occurrence collective block deletion

Let \(\ell=L_++L_-+2J_0\), the actual unrestricted evolution length from the first negative endpoint to the final positive endpoint of (1) (each endpoint observation commutes with none of the intermediate steps by assumption; the formula is just clock count). Put \(G_N=B_+ E_N B_-^*\). This is a genuine chronological word at that block with exact specified projectors. The difference \(Q_N^\ell-G_N\) is exactly the sum of all other histories obtained by inserting the binary identity decomposition \(E_N+(I-E_N)=I\) at the common central date and \(P_G+(I-P_G)=I\) at each of those fixed endpoint dates. Thus marking successful blocks is a well-defined signed coherent sector of one exact expansion, not a claim about some undefined classical path count.

Let \(F_N(z)=zG_N+(Q_N^\ell-G_N)\). From (1), for a fixed large radius \(\mathcal R>1\) on |z|=\mathcal R,
\[
       \|\mathcal R^{-1}F_N(z)\|
               \le\vartheta+(1+\vartheta)/\mathcal R=\theta_1<1 .
\]
For m∼N, use K=\lfloor m/\ell\rfloor disjoint aligned complete chronological blocks and a final unrestricted remainder. The coefficient of z^k in the exact polynomial \(F_N(z)^K\) is the coherent signed sum of histories with exactly k successful selected blocks (including all other binary choices in each failed block). By the operator Cauchy coefficient formula and the exact power bound \(\|F_N(z)^K\|\le\mathcal R^K\theta_1^K\), for any subset of counts \(k\ge(1-\delta)K\) the summed coefficient norm is at most
\[
              \frac{\mathcal R^{\delta K}\theta_1^K}{1-\mathcal R^{-1}}
                                    \le C e^{-c K}
]
when δ is any sufficiently small fixed positive constant. The unrestricted remainder is unitary, so the estimate persists for the complete chronological expansion at m. Since \(\ell\asymp\log N\), this is \(O(e^{-c' m/\log N})\). The true trace costs at most the tensor dimension N^4, negligible here. This is a genuine full-clock deletion of high incidence of the **same selected collective free gate**. It does not prove the remaining complete trace governed by Haar, nor that the symbolic good-center Gibbs frequency theorem ensures corresponding quantum block incidence. The exact collective gate addresses one important coherence difficulty; proving that the full residual is forced to hit it remains open.

## 6. Unconditional singular-value count for the **complete** Green compression

There is a further global quantitative consequence of the freely evolving packet losses in §3, even without selecting any particular center-dependent gate in the actual chronological transfer. Let \(D_N=P_G Q_N P_G\) acting on the full finite Green subspace \(\operatorname{ran}P_G\), and let \(n_N\) be one fixed sufficiently large multiple of \(\log N\), larger than both free endpoint lengths plus \(J_0\) of every good center in §3. Such a common bound exists since all those lengths are \(L+O(\sqrt L)\), L a fixed multiple of log N. Then for any \(0<\zeta<1/2\), and the inverse conjugacy Hölder exponent β from §4, the actual **full** matrix \(D_N^{n_N}\) has at least
\[
                  c\,N^{(3-6\zeta)\beta}/\log N
\]
singular values (on the full Green space, with multiplicities) at most \(\sqrt{1-c'/\log N}\). This is an unconditional singular spectral count for an actual complete monitored local Green block, not a singular-gap assertion on all its nonpermutation directions. It follows from positive loss and does not require coherent center selection or common stopping lengths.

Indeed use Haar-good centers of positive fixed measure without binning by their lengths. The same maximal separation and special coherent packet construction from §4 gives M_N≥c \(N^{(3-6\zeta)\beta}\) normalized vectors \(v_Z\in P_G\) with Gram I+o(1), each obeying the real free snapshot inequality (8) at its own lengths. Consider the fully monitored positive-direction trajectory \(D_N^j v_Z\), and the negative one \((D_N^*)^j v_Z\); the final total squared discarded mass in direction ν is exactly \(\Delta_+=1-\|D_N^{n_N}v_Z\|²\) or \(\Delta_-=1-\|(D_N^*)^{n_N}v_Z\|²\), respectively. For each of the actual free snapshot dates up to n_N in that direction, subtracting the corresponding monitored pre-projection vector costs at most the sum of the previous discarded-vector norms, bounded by \(\sqrt{n_N\Delta_\nu}\). The monitored current loss norm is at most \(\sqrt{\Delta_\nu}\). Therefore the squared free loss at any one of these dates is at most \((1+\sqrt{n_N})²\Delta_\nu\). There are only J₀+1 snapshot dates in each direction, not n_N such dates in (8). It follows from (8) that
\[
                   \Delta_+ + \Delta_- \ge c/n_N
\]
for every chosen packet. This argument is a true unitary versus hard-monitored difference telescope and does not use operator monotonicity of a product as projections are inserted.

On the full Green range put \(T=D_N^{n_N}\), \(X=I-T^*T\), \(Y=I-TT^*\). These are positive contractions and have identical eigenvalue multisets by singular value decomposition of the square finite T. With H=X+Y we have \(\langle v_Z,Hv_Z\rangle\ge c/n_N\) for all M_N packets. Let V be their M_N-dimensional span. The proven Gram Bessel bound and positivity imply
\[
                   \operatorname{Tr}(\Pi_V H\Pi_V)
                              \ge c M_N/n_N .
\]
In particular the full Green Hilbert-Schmidt deficit at this block is \(\operatorname{Tr}X=\tfrac12\operatorname{Tr}H\ge c M_N/n_N\). Also, as H≤2I, its compression to V has at least \(c_2 M_N/n_N\) eigenvalues ≥\(c_3/n_N\) for sufficiently small fixed c2,c3. Let E be the corresponding spectral subspace inside V, so \(\langle\psi,H\psi\rangle\ge c_3/n_N\) on all unit vectors in E. If each of X,Y had fewer than \(\dim E/2\) eigenvalues ≥\(c_3/(3n_N)\), then E would have a nonzero vector in the intersection of the orthogonal complements of their two high spectral subspaces, by adding their codimensions. On that unit vector the sum of the two expectations would be at most \(2c_3/(3n_N)<c_3/n_N\), a contradiction. Since X,Y have equal spectra, each therefore has at least \(\dim E/2\) eigenvalues ≥\(c_3/(3n_N)\), proving the asserted singular-value count. All this concerns the **complete actual Green compression**, not one selected chronological history. Its large complementary space can still contain many noncontracting modes; in particular this is not a global spectral-radius or canonical trace conclusion.

## 7. Explicit inverse-conjugacy Hölder exponent in the actual adapted norm

The preceding rank counts need not leave the exponent β unspecified. Use the fixed physical adapted norm \(\|(q,p)\|_*=\max(|q|/\sqrt2,|p|)\), the sum of the absolute coordinates in the two bare real eigendirections, as in the native low-total Green bound. Both bare L and L^-1 have operator norm exactly \(\lambda=3+2\sqrt2\) in this norm. The admitted literal near-bare C¹ estimates (physical_homoclinic_weights.md W5 and the fixed actual kick/cone proofs) imply \(\sup\|DG^{\pm1}\|_*\le\lambda+0.01\), a deliberately broad margin over the literal tiny derivative perturbations. The associated global torus distance is the minimum of this norm over integer lifts, so both physical iterates are Lipschitz with that same bound by integrating along a shortest lifted segment. The inverse conjugacy \(\chi^{-1}\) is near identity in sup adapted distance by the same bound as \(\chi\), namely <26τ.

For two physical points x,y at torus distance d>0 sufficiently small, choose
\[
         T=\left\lfloor\frac{\log(d_0/d)}{\log(\lambda+.01)}\right\rfloor,
                            \qquad d_0=1/100 .
\]
Their physical iterates for all |j|≤T stay within d₀ of each other. Thus the bare iterates of their inverse conjugacy images are at adapted distance ≤d₀+52τ<2d₀. Select their short bare difference vectors v_j of that norm. They satisfy the exact real linear recursion \(v_{j+1}=L v_j\) on this full time segment: any integer discrepancy would have norm ≤\((\lambda+1)2d_0<1/\sqrt2\), smaller than the shortest nonzero integer norm. Resolving into bare stable and unstable components and using the two endpoints ±T shows \(\|v_0\|_*\le C d_0\lambda^{-T}\). Therefore globally after increasing the constant for distances d outside this small neighborhood,
\[
        \operatorname{dist}_*(\chi^{-1}x,\chi^{-1}y)
                           \le C \operatorname{dist}_*(x,y)^{\beta_*},
               \qquad \beta_*=\frac{\log\lambda}{\log(\lambda+0.01)}>.999 .
\]
The strict numeric inequality follows e.g. from \(\lambda>5.82\), \(\log\lambda>1.76\), and \(\log(\lambda+.01)-\log\lambda\le .01/\lambda<.001719\). All equivalent fixed torus metrics have the same Hölder exponent. This supplies an unconditional explicit near-three exponent in all Haar-induced packing/rank bounds in §§4,6: for every fixed \(0<\zeta<1/2\), one may take \(\beta=\beta_*\). In particular the complete Green compression singular count is at least \(c N^{(3-6\zeta)\beta_*}/\log N\) with deficits of order 1/log N. Its fraction of the entire Green dimension still vanishes; the explicit exponent does not change the scope of the result.

## Independent direct mixed-generating FIO proof

**Theorem.** For the literal four-copy tensor map and true Green aperture of the audited positive trapped-measure FCLT moving monitored gate, the same-good-center conclusion can be strengthened to **constant two-sided norm loss with unobserved logarithmic interiors**. For every \(\varepsilon>0\), all sufficiently large odd 41-power N have a set of trapped centers of Haar-induced measure at least \(1/4-\varepsilon\), and independently of this statement a set of the same measure for the trapped half-pressure Gibbs equilibrium. At every such center there is an exact orthogonal central projector \(E_N\le P_G\), localized at that center, of rank at least \(\exp(c\sqrt{\log N})\), uniform in good centers, and two clocks \(L_+,L_-\asymp\log N\) equal to \(\log(1/h)/(2\bar f)+O(\sqrt{\log N})\). There is a fixed J_0 and a fixed \(c_0>0\), independent of N and centers, such that the exact chronological product from the negative end to the positive end, using E_N at the center, unrestricted actual evolution of lengths L_± to each end, and only J_0+1 consecutive actual P_G observations at each end, has norm ≤\((1-c_0)^{1/2}\). This is not a sum over center projectors and does not assert capture of arbitrary quantum trajectories.

The key general new input is a uniform nonstationary quantum comparison along any actual orbit segment, using exact linearized stable and unstable *axis* parameterizations in symplectic charts, rather than requiring a stationary analytic Moser saddle. The off-axis nonlinear generating function vanishes quadratically in each pair of conjugate variables. This gives the same action-square propagation bound as the stationary proof, with a direct elementary generating-function interpolation. We use the independently audited plane-comb local chart calculus and weighted-sampling remainder estimates from native_high_rank_fixed_quadruple_logarithmic_moser_escape §2, and the independently audited FCLT/Gibbs same-index winner events from native_positive_trapped_measure_moving_monitored_gate_fclt §§1,5.

### 1. Uniform nonstationary canonical stable and unstable axes

Write G for the actual physical state map (or its inverse throughout). Its C∞ stable and unstable local leaves are smooth individually with uniform fixed finite derivative bounds and continuous dependence in C⁰ on the center, by the ordinary stable manifold theorem for a smooth uniformly hyperbolic diffeomorphism on a compact manifold; these hypotheses hold for the literal analytic perturbation. In the narrow actual cones choose continuous oriented tangent vectors \(e_u(x),e_s(x)\), with determinant1, uniformly close to the fixed bare adapted eigenvectors. This may be done by normalizing the oriented unit vectors by the square root of their positive determinant. The resulting forward factors are \(\mu(x)>1\) and \(\mu(x)^{-1}\) exactly, because G preserves area. Both \(\mu(x)\) and its inverse-direction growing counterpart are between 5 and 7 by the established tiny C¹ cone margins. Changing to this determinant-one normalization from the unit vectors in the FCLT note changes the expansion logs only by uniformly bounded endpoint coboundaries.

We give the elementary uniform scalar linearization on those leaves. First take a local leaf coordinate at each center with derivative at 0 equal to this chosen tangent vector, using projection onto the appropriate fixed transverse direction in local lifts (rescaled by its nonzero tangent value). The contracting leaf map in its corresponding direction (forward stable, backward unstable) is represented by smooth maps \(F_j(t)=a_jt+O(t²)\), for \(a_j\in[1/7,1/5]\), with uniform derivative bounds of every needed fixed order, F_j(0)=0. The same construction works for every orbit, since the local leaf plaques have uniform bounds and the transverse direction stays uniformly nondegenerate. On a sufficiently small fixed interval choose uniformly \(\sup|F_j'|\le\theta_0<\theta=1/4\). Put
\[
       A_{j,n}=\prod_{k=0}^{n-1}a_{j+k},\qquad
       H_{j,n}=F_{j+n-1}\circ\cdots\circ F_j .
\]
For each fixed k, \(\|H_{j,n}\|_{C^k}\le C_k\theta^n\), uniformly in the entire itinerary. For k=0,1 this is contraction and the chain rule. For k>1, the k-th derivative of \(F_{j+n}\circ H_{j,n}\) has leading term bounded by \(\theta_0\|H_{j,n}^{(k)}\|\); every other chain-rule monomial contains at least two lower derivatives and is bounded by \(C_k\theta^{2n}\) inductively. Iterating the scalar recurrence gives the displayed bound. Since \(F_j(t)-a_jt=t²R_j(t)\) with uniform smooth derivatives, it follows for every fixed k that
\[
 \left\|\frac{H_{j,n+1}}{A_{j,n+1}}-
               \frac{H_{j,n}}{A_{j,n}}\right\|_{C^k}
        \le C_k\frac{\theta^{2n}}{(1/7)^{n+1}} .
\]
The ratio \(7\theta²=7/16<1\). Thus the normalized compositions converge uniformly in every fixed differentiability order to \(\ell_j\), with \(\ell_j(0)=0,\ell_j'(0)=1\), and satisfy \(\ell_{j+1}\circ F_j=a_j\ell_j\) by shifting the normalized composition. Their inverses near zero have common radius and uniform derivative bounds by the quantitative inverse theorem in one variable (shrink the interval using the uniform second derivative). Uniform convergence also shows continuity in the physical center in C⁰, using the continuous initial plaque parameterizations and finite iterations. Composing the old coordinates with these inverse maps yields stable and unstable axis parameterizations \(\gamma_{x,s},\gamma_{x,u}\) at every physical center, with the stated tangent derivatives and exact local equations
\[
    G\gamma_{x,u}(t)=\gamma_{Gx,u}(\mu(x)t),\qquad
    G\gamma_{x,s}(t)=\gamma_{Gx,s}(\mu(x)^{-1}t).
\]
When a growing input/output is outside the common chart interval, interpret these identities on their overlap; globally they also define the forward or backward continuation of the leaf rays by iteration. No derivative across different centers is used.

Construct first the smooth local chart \(\Omega_x(q,p)=\gamma_{x,u}(q)+\gamma_{x,s}(p)-x\) in real torus lifts. Its area density \(\rho_x(q,p)>0\) has \(\rho_x(0,0)=1\), uniform derivatives and positive lower bound on a fixed small chart. It may be symplectified **fixing both selected axes pointwise** by the following explicit Moser construction. Define
\[
 V_q(q,p)=q(\rho_x(0,p)-1),\qquad
 V_p(q,p)=\int_0^p[\rho_x(q,t)-\rho_x(0,t)]dt .
\]
Both components vanish on each axis, and \(\operatorname{div}V=\rho_x-1\). For \(0\le a\le1\) let \(\rho_a=1+a(\rho_x-1)\) and flow with vector field \(-V/\rho_a\). Its local flow \(C_a\) exists on a common smaller chart with uniform fixed derivatives, fixes both axes, and
\[
       \frac d{da}C_a^*(\rho_a\,dq\wedge dp)
           =C_a^*[\rho_x-1+\operatorname{div}(-V)]dq\wedge dp=0 .
\]
Hence \(\kappa_x=\Omega_x\circ C_1\) is a symplectic chart with the prescribed dynamically linearized leaf axes. All bounds are uniform and the charts depend continuously in C⁰ on the centers. The local map \(F_x=\kappa_{Gx}^{-1}G\kappa_x\) has these exact linear axes and is symplectic.

### 2. Direct uniform mixed-generating-function FIO comparison

Represent the local graph of F_x in mixed coordinates (incoming q, outgoing momentum P). Its smooth generating function S has \(p=\partial_q S,\ Q=\partial_P S\). This representation is valid on a common neighborhood by the uniform derivative bounds and the nonzero derivative of outgoing momentum with respect to incoming momentum at the origin; at 0 the derivative matrix is \(\operatorname{diag}(\mu,\mu^{-1})\) with \(5<\mu<7\). Normalize its irrelevant additive constant to zero. The linear axes give
\[
 S(q,0)=S(0,P)=0,\quad \partial_P S(q,0)=\mu q,\quad
                         \partial_q S(0,P)=\mu P .
\]
Consequently
\[
                S(q,P)=\mu qP+q²P² b_x(q,P),              \tag{5}
\]
where b_x is smooth with uniform fixed derivative bounds: subtract the linear term and apply the ordinary integral Taylor factorization first in P and then in q, using the two zero values and first derivatives. (The resulting quotient has uniform derivatives also at both axes.) On a smaller common chart every interpolated generating function \(S_t=\mu qP+t q²P² b_x\), 0≤t≤1, has \(\partial_q\partial_P S_t\ge\mu/2\) and \(\partial_q S_t=P B_t(q,P)\) with smooth uniformly nonzero \(B_t\).

Choose local FIO insertions \(J_{x,h}\) from the normal coordinate plane into the *actual finite torus fibre* as in the audited Moser fixed-chart theorem, with uniform fixed compact supports in these common charts. Its plane constructions (all fixed charts with uniform C^k bounds, cutoffs chosen on a common radius) and exact normalized comb/Poisson sampling and weighted remainder estimates apply uniformly over physical centers; deck phases of crossing lifts are unit scalars. The local FIO obtained by moving the literal U_N from this chart to the next has precisely graph F_x and (5). On a common source cutoff equal to one near the origin, it is represented, after taking the outgoing normalized semiclassical Fourier transform, by
\[
  (T_1 u)(P)=(2\pi h)^{-1/2}\int e^{-iS(q,P)/h}
                                   a_{1,h}(q,P)u(q)\,dq .
\]
The amplitude is compact with uniform fixed smooth symbol bounds; a unit scalar \(\omega_{x,h}\) removes the action constant and principal-value phase. After that removal its principal value at zero agrees with that of the positive linear dilation \(D_\mu u(q)=\mu^{-1/2}u(q/\mu)\), because both are microlocally unitary and have the same mixed Hessian μ there. This is fixed-time graph FIO calculus only. Precisely as in the Moser note, one may insert the common inner cutoff, construct the local representation to arbitrary fixed order, and the off-chart local remainders remain O(h^M) after comb reduction by the weighted semiclassical Schwartz estimates there. On arbitrary input, removing that inner cutoff costs \(O(\|q u\|+\|hD_q u\|+h\|u\|)\) by the first-order symbol factorization in the same note and global boundedness of the actual chart insertions.

Here is a direct operator proof of the nonlinear phase error, avoiding any long-time parametrix. Choose a compact mixed-coordinate representation of the cut-off linear dilation with phase \(S_0=\mu qP\) and amplitude \(a_{0,h}\) matching the origin principal value as just explained. Interpolate linearly between the two amplitudes and use phase S_t, defining T_t. Every mixed FIO with such a compact amplitude and uniformly nonvanishing mixed Hessian is uniformly L² bounded: the TT* kernel in P,P' is bounded by \(C h^{-1}(1+|P-P'|/h)^{-2}\), by two integrations in q using \(|\partial_q(S_t(q,P)-S_t(q,P'))|\ge c|P-P'|\); Schur integration gives the bound. This applies as well to every fixed derivative of the amplitudes that occurs below. On the overlap use a common support small enough for the mixed Hessian bound throughout; all cutoff tails are estimated by the first-moment error above.

The amplitude derivative \(a_{1,h}-a_{0,h}\) has principal part vanishing at (0,0), and a bounded O(h) symbol remainder. Factor its principal part into q times a bounded amplitude plus P times a bounded amplitude. The first is bounded by \(C\|q u\|\); the second is bounded by \(C(\|hD_q u\|+h\|u\|)\), using the identity \(P e^{-iS_t/h}=i h B_t^{-1}\partial_q(e^{-iS_t/h})\) and integrating once. The phase derivative is the same FIO with extra amplitude \(h^{-1}q²P² b_x\) (unit factor i is harmless). Replace \(P²=B_t^{-2}(\partial_q S_t)^2\) and use
\[
     (\partial_q S_t)^2 e^{-iS_t/h}
         =(hD_q)^2 e^{-iS_t/h}
                        -i h (\partial_q²S_t)e^{-iS_t/h}.
\]
Integrate the first term twice in q. By direct product differentiation of q² times the smooth compact amplitude and input, the norm is bounded by
\[
 C\left[h^{-1}\|q²(hD_q)^2 u\|+\|q hD_q u\|
                        +h\|u\|+\|q u\|\right].
\]
Indeed one derivative on q² yields q, bounded derivatives on the other factors leave at least a q in the first-derivative term (the support is compact), and two derivatives give bounded amplitudes times h. The extra term from \(\partial_q²S_t\) has bounded amplitude times q², hence ≤C\|q u\| on its compact support. All these are uniform by the preceding elementary TT* estimate. Write \(I_h=(q hD+hD q)/2\), the exact selfadjoint dilation generator. The elementary commutation \([hD,q]=-ih\) gives \(\|q²(hD)^2u\|\le\|I_h²u\|+C h\|I_hu\|+C h²\|u\|\), and \(\|q hD u\|\le\|I_hu\|+C h\|u\|\). Spectral calculus \(|t|\le t²/h+h\) bounds \(\|I_hu\|\le h^{-1}\|I_h²u\|+h\|u\|\). Integrating the differentiated interpolation over 0≤t≤1, and restoring the chart insertion, yields the true uniform one-step estimate
\[
  \|(U_NJ_{x,h}-\omega_{x,h}J_{Gx,h}D_{\mu(x)})u\|
      \le C(\|q u\|+\|hD_q u\|+h\|u\|
                                     +h^{-1}\|I_h²u\|).   \tag{6}
\]
This holds on the indicated moment domain, initially on Schwartz inputs and then by approximation. The same inverse orientation estimate follows by multiplying this forward identity by U_N^-1 and substituting D_μ^-1 u, only changing a uniform constant; conjugate copies use the reflected canonical momentum. Scalar phases may vary at each step but are irrelevant to norm telescopes. The chart insertions have uniformly bounded global norm, and local isometry/positive symbol pullback as in the independently audited exact comb proof. There is no uniform-in-long-time semiclassical error assumption.

The consequence of (6) is that a true finite propagated normal profile along *any moving orbit* is compared by the exact unitary telescope to a product of varying linear dilations, with error bounded by the sum of the instantaneous coordinate moments and the invariant action-square term of those explicit linear profiles. This is the needed nonstationary replacement of the fixed-point Moser mechanism.

### 3. FCLT winning legs, enlarged ranks, true free packet comparison

Use the audited FCLT same-index winner event, in the determinant-one tangent normalization just chosen. Its log changes from the previous norm are bounded endpoint terms, so all conclusions of that note are unchanged, with a harmless smaller margin b. In both Haar-induced and symmetric trapped half-pressure Gibbs laws, for all sufficiently large N there is a good set of measure ≥1/4−ε such that the same i_* has the largest forward and backward accumulated growing logs, exceeding each other leg by at least \(b\sqrt L\) after the two stopping dates. Let
\[
        A_N=\log(r_*/\sqrt h),\quad
        L=\lfloor A_N/\bar f\rfloor,
\]
where r_* is a fixed tiny positive constant chosen below, \(\bar f\) is the corresponding common mean, and L_ν is the first stopping time where the growing log of i_* reaches A_N. As in the audited stopping-modulus proof, its endpoint expansion times \(\sqrt h\) belongs to \([r_*,7r_*]\) and the other leg expansions are at most \(7r_* e^{-b\sqrt L}/\sqrt h\) in both directions. Both clocks are L+O(√L). The change of origin of A_N by the fixed logarithm of r_* changes neither the FCLT probabilities nor the stopping conclusions. Discard the same small neighborhoods of the pair loci if desired.

For the winning leg choose a fixed nonempty finite-dimensional Schwartz profile space as in the audited two-sided fixed-point uncertainty theorem, with initial scale \(\sqrt h\). For other legs choose \(r_{i,0}=\sqrt h\, e^{b\sqrt L/4}\) and spans of \(K_i=\lfloor e^{b\sqrt L/2}\rfloor\) disjoint normalized smooth bumps in a fixed compact interval, then scale their position profiles by r_{i,0}. Their position and momentum moments are O(r_{i,0}), since \(hK_i/r_{i,0}\le r_{i,0}\); the action-square norm is \(O(h²K_i²)\). On the winner it is O(h²). These are uniform one-factor bounds for arbitrary entangled vectors in the whole tensor profile space, of dimension at least \(\exp(c\sqrt{\log N})\).

In both directions apply (6) step by step, using the moving chart of each actual center at that date. The explicit linear profiles after j steps are products of positive dilations whose cumulative factors are the actual tangent growing products (inverse in the contracting coordinate); each action-square norm is exactly invariant. The growing moment sums are bounded by a geometric constant times the final growing moments because every growing increment lies in [5,7]; the contracting moment sums are bounded by a geometric constant times the initial moments. At the actual endpoint the winning growing moment is O(r_*), every other growing moment is \(O(r_*e^{-3b\sqrt L/4})=o(1)\), and every contracting moment is o(1), uniformly on good centers. The action term sum is \(O(Lh e^{b\sqrt L})=o(1)\). Therefore the exact true tensor evolutions over ±L_ν steps are within \(C r_*+o(1)\) of their corresponding final moving-chart linear profiles, with no monitoring in the interior. The constant is uniform over all good centers and independent of the choice of tiny r_*.

The initial profile chart insertions have uniformly vanishing coordinate moments. The actual center total chord is <104τ in the adapted norm, inside P_G of radius ≥240τ with fixed margin. The same smooth diagonal cutoff and initial polar-normalization argument as the audited previous moving gate gives a uniformly exact isometric embedding into P_G, with norm discrepancy o(1) from the profile chart map. Let E_N be its range projection; it has the stated rank and localizes at the chosen actual center. The true free packet comparisons remain \(C r_*+o(1)\) on this whole range.

### 4. Winning coordinate uncertainty, uniform finite endpoint escape and chronological constant contraction

Use the ordinary unscaled winning profile position and Fourier-momentum projections. As in the audited fixed-point free two-sided theorem choose numbers d=1/8 and M sufficiently large, independent of N or center, such that the sum of masses on the two shells d≤|q|≤M and d≤|D_q|≤M is at least .8 on every unit profile. This follows from the exact Hilbert-Schmidt bound on the product of the two small interval projections and the uniform first profile moments; tensoring with the identity preserves the inequality. The forward winning endpoint is the corresponding unstable axis coordinate with parameter t in \([r_*d,7r_*M]\) in magnitude on its shell; the backward winning endpoint is the corresponding stable parameter in the same range. All other midpoint coordinates and the winner contracting coordinate tend to zero in moments uniformly.

The small-radius actual expansivity proof of the fixed-point free gate applies to ANY two complete physical trajectories, not only one fixed point: their short lift differences obey \(d_{j+1}=L d_j+e_j\) with \(|e_j|\le C\tau|d_j|\) from the mean-value theorem and the same fixed small radius/no-integer-wrap argument. The bounded two-sided Green recurrence again forces zero. Choose a fixed parameter radius s>0 so that for every center, local stable and unstable rays of magnitude ≤7s and all their opposite-time iterates are within physical distance 1/100 of the center trajectory. This follows from the uniform continuous axis parameterizations near zero and exact contraction. For each center x and each ray parameter of magnitude in [s,7s], there is a date j≥0 in the expanding direction at which its displacement from the original center orbit exceeds 1/100, or two-sided expansivity would be violated. The axes are locally injective; dependence on center and parameter is continuous. Compactness of this shell and the entire physical torus therefore gives a uniform finite upper bound J_1 on a successful j, in both directions.

For a tiny r_* satisfying 7r_*M<s, the parameters on each winning shell grow by factors in [5,7] under exact moving-axis equations until first reaching s; the first overshoot belongs to [s,7s]. This takes at most \(1+\log(s/(r_*d))/\log5\) steps. The following J_1 dates supply actual displacement outside the stated expansivity ball. Thus a common endpoint horizon \(J_0=J_0(r_*)\le C+C\log(1/r_*)\) suffices for **all** centers and all shell parameters. This argument uses only the local axes until the first overshoot; the next finitely many dates are true physical propagation, no assumption of a large uniform chart radius.

Choose a fixed smooth nonnegative total physical chord loss b with values ≤1, supported outside P_G and equal to one where the distance from zero chord is ≥1/200 in physical turns (the fixed Green radius is far smaller). At the endpoint snapshots all nonwinning legs follow their actual center orbits, whose total center chord is <104τ in the adapted norm. A winning displacement outside 1/100 therefore gives b=1 with open uniform margin. For each ν, after the freely evolving model up to L_ν, fixed-time Egorov and the uniform moving-chart positive symbol pullback evaluate b at each next fixed j≤J_0 on the corresponding winning expansion axis, with error o(1) in expectation: factor the symbol difference into linear vanishing factors of the other coordinates, exactly as in the audited fixed-point free theorem. On the backward expanding momentum axis use ordinary Fourier transform in that coordinate. Leading compact symbols can be chosen nonnegative by the squared chart cutoff, and equal the true pulled-back loss on the inner chart. On the relevant parameter shell the chart cutoff is one for r_* sufficiently small. The total over these J_0+1 snapshots is at least the shell mass on each axis, uniformly in centers and in the stopping overshoot ratios, by the preceding compactness argument. Outside the shell no negative loss is introduced. Thus the sum of model snapshot expectations in both directions is ≥.8−o(1).

The true finite freely evolved vectors differ from their final-chart models by at most Cr_*+o(1) in norm; extra fixed-time propagation preserves this difference by unitarity. Summing the bounded-loss expectation differences over the two J_0+1 sets costs \(O(J_0 r_*)+o(1)\). Choose r_* sufficiently small and fixed so that this cost is <.2, possible because \(J_0(r_*)=O(1+\log(1/r_*))\) with uniform constants. The previous profile and one-step constants were independent of r_*. Fixed-time Egorov constants can grow with J_0 but contribute o(1) for this fixed choice. We obtain the uniform true **free snapshot inequality**
\[
    \sum_{\nu=\pm}\sum_{j=0}^{J_0}
       \|(I-P_G)Q_N^{\nu(L_\nu+j)}\psi\|²\ge1/2,
              \qquad \psi\in E_N,\quad\|\psi\|=1 .
\]
Finally convert to the exact chronological endpoint product by the same elementary projection telescope as the audited fixed-point two-sided free theorem: if \(B_\nu\) is the unrestricted signed L_ν block from E_N with P_G at each of the J_0+1 endpoint dates, cumulative discarded squared norm is \(\Delta_\nu=1-\|B_\nu\psi\|²\). Each free loss is at most \((1+\sqrt{J_0+1})²\Delta_\nu\) by summing the earlier discarded vectors. Thus \(\Delta_++\Delta_-\ge[2(J_0+1)(1+\sqrt{J_0+1})²]^{-1}\). The normalized central-vector test gives \(\|B_+B_-^*\|\le(1-c_0)^{1/2}\) with fixed positive c_0, for the exact forward-time chronology. Unequal L_± cause no change. The FCLT good-center measure holds for each of the two laws separately. As in the existing moving monitored result, a Hölder packing/Gaussian Bessel argument may bound the rank of a span of many center subspaces, but no contraction for their coherent sum, or access of the true full fourth moment to them, is claimed.
