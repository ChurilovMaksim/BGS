# Actual high-rank logarithmic free escape gates near a nonpair fixed quadruple

**Registry:** BGS-TRACE-1264.

## Verified classical input and symplectic normalization

The original J. Moser article, *The analytic invariants of an area-preserving mapping near a hyperbolic fixed point*, CPAM 9 (1956), 673–692, DOI 10.1002/cpa.3160090404, has verified publisher metadata and first page p. 673 describing Theorem 1 and convergence. The exact hyperbolic analytic normal-form convergence is also given by Moser with Siegel, *Lectures on Celestial Mechanics* (Springer 1971, DOI 10.1007/978-3-642-87284-6), §23, pp. 155–173: normal form (15),(25) pp. 161–162, convergence pp. 166–170. The Moser-authored textbook's statement and convergence text were inspected; the full primary 1956 paper beyond its first page was not retrieved. One may require only an analytic conjugacy from the convergence theorem and then enforce symplectic coordinates directly. If its area density is \(\rho(x,\xi)\) invariant under \(W=(\nu(I)x,\nu(I)^{-1}\xi)\), group the analytic series into monomials of fixed exponent difference \(a-b\). For any nonzero difference \(k\), \(\nu(0)^k\ne1\); invariance forces its entire analytic coefficient to vanish. Thus \(\rho=\rho(I)\), \(I=x\xi\). Choose positive orientation. Set \(J=\int_0^I\rho(t)dt\) and \(\Psi(x,\xi)=(x,\xi J/I)\), with analytic continuation at \(I=0\). Its Jacobian is \(\rho(I)>0\) and it preserves the normal-form structure with \(I\) replaced through the invertible function \(J\). Composing the original chart with \(\Psi^{-1}\) gives the needed exact analytic symplectic chart. This local result applies at the four actual fixed points, where the map is analytic, area preserving and has two distinct positive reciprocal real eigenvalues.


## Part I: Actual high-rank logarithmic escape gate near a nonpair trapped fixed quadruple

**Theorem (selected actual two-end gate).** Let \(Q_N=(\operatorname{Ad}U_N)^{\otimes2}\) for the literal fixed map and \(P_{\rm G}\) be the actual centered total-residue aperture of fixed positive physical radius \(C_{\rm G}\tau\), as in the higher-tensor problem. Suppose this radius is small (as it is in the actual problem). At the explicit nonpermutation quadruple of fixed physical points \(p_1=(0,0),p_2=(0,1/2),p_3=(1/2,1/2),p_4=(1/2,0)\) in turn coordinates, the actual unstable multipliers \(\mu_i>1\) are distinct, with \(\mu_*:=\mu_1>\mu_i\) for i>1 (the exact fixed-point data of TRACE1095). For every fixed \(0<\delta<1/2\) and \(0<\vartheta<1\), there are exact orthogonal projectors \(E_N\le P_{\rm G}\) of rank at least \(c_\delta N^{4\delta}\), microlocalized at this quadruple, and integer clocks
\[
         t_N=\frac{\log(1/h)}{2\log\mu_*}+O(1),
         \qquad h=(2\pi N)^{-1},
\]
such that
\[
                      \|P_{\rm G} Q_N^{t_N}E_N\|\le\vartheta
                                                            \tag{1}
\]
for all sufficiently large N. We use the physical state-map orientation of the given Q_N; if the maintained Egorov convention uses the inverse map, use that map and its own unstable directions throughout. The two orientations have the same fixed-point multipliers. All constants can depend on the literal map, aperture, delta and theta. This is a genuine nonvanishing-rank (polynomially growing) quantum escape result at the logarithmic block scale on an actual classically trapped nonpair fixed quadruple. It does not show that every surviving state enters E_N, or that projections at arbitrary intermediate dates preserve the same gate effect. In particular (1) is a free block with a final aperture, not an iterated bound on the complete low-total transfer or the full canonical statistic.

We give a proof with fixed-size microlocal charts and fixed-time FIO calculus only. No growing-time Egorov or uniform-in-time linearized wavefunction approximation is assumed.

### 1. Exact local classical saddle normal form and its quantum dilation model

At each physical fixed point use Moser's convergent analytic saddle normal form for real-analytic area-preserving diffeomorphisms with distinct positive real hyperbolic eigenvalues (J. Moser, *The analytic invariants of an area-preserving mapping near a hyperbolic fixed point*, CPAM 9 (1956), 673–692, DOI [10.1002/cpa.3160090404](https://doi.org/10.1002/cpa.3160090404)). There is a real-analytic local symplectic coordinate chart \(\kappa_i(x,\xi)\) with \(\kappa_i(0,0)=p_i\), in which the exact classical map is
\[
          (x,\xi)\longmapsto
                         (\nu_i(x\xi)x,\ \nu_i(x\xi)^{-1}\xi),
            \qquad \nu_i(0)=\mu_i>1.                         \tag{2}
\]
Let \(H_i(t)=\int_0^t\log\nu_i(v)\,dv\) near 0. Extend it on the real line as \(a_i t+F_i(t)\), \(a_i=\log\mu_i\), with \(F_i\) real smooth compactly supported and \(|F_i(t)|\le C_i|t|^2\) globally. The local map (2) is its time-one Hamiltonian flow in the variables with Hamiltonian \(H_i(x\xi)\). For a conjugate Hilbert-space leg, reflect its ordinary canonical momentum when identifying the physical negative symplectic copy; equivalently complex-conjugate the local quantization and use the same real linear position dilation. This leaves all spread and multiplier formulas below unchanged.

On the plane let \(I_h=(x hD+hD x)/2=-ih(x\partial_x+1/2)\), the selfadjoint generator of unitary dilations, with \(D=-i\partial_x\). Define the exact unitary models
\[
 W_{i,h}=\exp[-iH_i(I_h)/h],\qquad
 D_i=\exp[-ia_i I_h/h],\qquad
 (D_i f)(x)=\mu_i^{-1/2}f(x/\mu_i).
\]
Use conjugate signs under the conjugate realization just described; equivalently these same formulas are in its ordinary canonical chart. By spectral calculus and the global quadratic bound,
\[
           \|(W_{i,h}-D_i)f\|
                          \le C_i h^{-1}\|I_h^2f\|           \tag{3}
\]
for every f in the domain of \(I_h^2\). This is the key estimate: it depends on the invariant action xξ, not a power of the growing position spread.

For clarity the exact model W is a fixed-time microlocal FIO quantizing (2), not merely a formal normal form. Indeed use \(F_i(I_h)\) by ordinary Fourier functional calculus of the selfadjoint I_h. The Weyl symbol of \(e^{is I_h}\) is exactly
\[
                  \operatorname{sech}(hs/2)
             \exp[2i x\xi\tanh(hs/2)/h].
\]
This follows by taking the Fourier transform in x−y of the dilation kernel \(e^{hs/2}\delta(y-e^{hs}x)\). Integrate against the Schwartz Fourier transform of F_i, with the inverse Fourier convention consistent with e^{isI_h}; on any compact phase chart this gives principal symbol \(F_i(x\xi)\) and a full smooth h-expansion (first error O(h²)). To justify the expansion with all fixed derivatives, split |s|≤h^{-1/2}, use the Taylor expansion of sech and tanh with polynomial s remainders, and bound the complementary integral by arbitrary powers of h using Schwartz decay, also after any fixed derivative. The operator outside separated compact charts is negligible as well: on |s|≤h^{-1/2} the dilation moves compact phase points by O(\sqrt h); disjoint fixed cutoffs therefore have O(h^M) composition by the elementary Weyl calculus, uniformly on those times. The large-|s| integral is O(h^M) even in global operator norm. The linear I_h part is differential and has exact symbolic localization. Thus the exact generator agrees microlocally with a compactly cut off semiclassical Hamiltonian having that full local symbol. Its actual fixed-time propagator agrees microlocally with the ordinary local Hamiltonian FIO: evolve an inner cutoff along the compact local orbit for 0≤t≤1, use the fixed-time Hamiltonian parametrix there, and compare by Duhamel with the actual unitary. A cutoff of the full symbol matching to any prescribed order on that flow tube leaves an arbitrarily small polynomial operator error there; the factor h^-1 in Duhamel is absorbed by taking one more order. This is ordinary fixed-time real semiclassical FIO composition/parametrix (see e.g. Nonnenmacher–Sjöstrand–Zworski, *From open quantum systems to open quantum maps*, [arXiv:1004.3361](https://arxiv.org/abs/1004.3361), §3). It uses no time bounds growing with h.

### 2. Actual finite-torus chart insertion and a uniform one-step comparison

Use a fixed compact microlocal chart quantization \(C_{i,h}:L^2(\mathbb R)\to L^2(\mathbb R)\) of \(\kappa_i\), with cutoff equal to one on a small normal-coordinate neighborhood of zero and supported in a slightly larger chart whose physical image lies in a plane box of q- and p-width <1/2. The latter box is a local lift of p_i, even when p_i lies on a torus boundary. The ordinary elliptic local FIO construction with its symbolic inverse square root gives \(C_{i,h}^*C_{i,h}=I+O(h^M)\) microlocally on the inner chart, for any fixed required M, and uniform global operator norm. (One may use a full symbolic asymptotic normalization; any sufficiently high fixed truncation suffices here.)

Define \(J_{i,h}=\mathcal S_N C_{i,h}\), where \(\mathcal S_N\) is the actual comb reduction of a plane Schwartz function to the fixed boundary fibre, with its N^{-1/2} sampling normalization and the prescribed unit deck phases. This insertion is bounded uniformly and microlocally isometric in the inner normal chart. Here is how the standard local plane-to-torus statements follow in this exact setting. For any fixed compact plane microlocal cutoff A inside the physical box, Poisson summation in the sampled position and all its deck translates expresses
\[
  (\mathcal S_N A)^*(\mathcal S_N A)
    = \sum_{\ell\in\mathbb Z^2} c_{\ell,N}\, A^*\mathcal T_\ell A,
                      \qquad |c_{\ell,N}|=1,                \tag{4}
\]
with zero-deck term \(A^*A\); \(\mathcal T_\ell\) are the plane Weyl translations by integral physical position/momentum displacements. The normalization is exactly from \(N^{-1}\sum_j\) in the squared comb values. Every nonzero deck translate of the support is disjoint; nonstationary phase with fixed cutoffs (integrate against the displacement in q or in the dual p chart) bounds the localized operator Norm by \(C_M h^M(1+|\ell|)^{-3}\) for arbitrary M, after additional integrations for decay in \(\ell\). Equivalently one first takes cutoffs supported with a positive separation from each translate and uses the plane Weyl symbolic remainder plus the Schwartz kernels for large deck distances. This proves (4) equals \(A^*A+O(h^M)\) in norm, and, using cutoff FIO composition, all the asserted local boundedness and isometry for J. The same localization argument and exact commutation of comb reduction with periodic Weyl quantization show that for any fixed smooth physical symbol b,
\[
 J_{i,h}^* \operatorname{Op}_N(b)J_{i,h}
          = \operatorname{Op}_h(a_b)+O_b(h)                 \tag{5}
\]
with a fixed compact smooth symbol a_b equal to \(b\circ\kappa_i\) in the inner chart. The analogous tensor identity holds for smooth symbols of the four physical copies by the same product calculation. Formula (4) is the ordinary exact sampling/periodization construction, as in Faure–Nonnenmacher–De Bièvre, *Scarred eigenstates for quantum cat maps of minimal periods*, [arXiv:nlin/0207060](https://arxiv.org/abs/nlin/0207060); the native plane-to-comb intertwining including boundary phases is already admitted in physical_dense_winding_mass_and_sign and fixed_power_plane_comb_flatness.

Choose a smaller normal source cutoff \(\chi\) equal to one near zero whose one-step (2) image is inside the above inner chart. The literal full plane kernel is the actual Hamiltonian-kick/metaplectic unitary FIO, with the classical graph exactly the fixed map (given also by its admitted analytic one-step amplitude). The actual finite map intertwines this plane unitary under the comb reduction. If the chosen physical lift of the fixed point returns to another integral deck copy, translate the output chart back by that fixed deck translation; the exact deck character in the physical fibre is a unit scalar. The conjugation to the normal chart, using C and its microlocal inverse, has the same canonical graph as W on this small source. Consequently their quotient is an elliptic order-zero pseudodifferential operator on the source, with smooth principal symbol of modulus one by microlocal unitarity. This is ordinary fixed-time graph FIO composition. The actions of their generating functions differ only by a constant on the connected overlap, so any h-dependent leading action factor is a scalar. Choose a unit scalar \(\omega_{i,h}\), including this action factor, the deck character and the principal quotient value at 0. After removing it the quotient minus identity has a smooth principal symbol vanishing at 0 and an O(h) bounded operator remainder. These assertions concern the actual finite map because the local plane compositions with all fixed chart cutoffs descend by (4); the off-chart nonstationary remainders remain O(h^M) after comb projection, using the same summable disjoint deck estimates. In particular, on the source cutoff this yields
\[
 (U_{N,i}J_{i,h}-\omega_{i,h}J_{i,h}W_{i,h})\chi^w
         = J_{i,h}W_{i,h} B_{i,h}\chi^w+O(h)_{L²\to\ell²},
\]
where the compact principal symbol of B vanishes at zero. Here \(U_{N,i}\) is the literal U_N or its complex conjugate in the corresponding tensor leg, with the normal chart adjusted as in §1. Inverse physical orientation is handled using the corresponding actual unitary throughout.

A fixed smooth compact symbol vanishing at zero factors as \(x b(x,\xi)+\xi c(x,\xi)\) with smooth bounded symbols and bounded derivatives. The same factorization with bounded derivatives holds for \(1-\chi\) globally (outside the chart divide by \(x²+\xi²\)). The exact Weyl composition with the linear coordinates x,hD gives a bounded O(h) commutator correction. By the ordinary uniform order-zero calculus,
\[
     \|B_{i,h}\chi^w f\|+\|(1-\chi^w)f\|
             \le C_i(\|xf\|+\|hDf\|+h\|f\|).
\]
The two global bounded operators \(U_{N,i}J_{i,h}\) and \(J_{i,h}W_{i,h}\) bound the term on \(1-\chi^w\). Together with (3) this proves the useful true **one-step operator estimate**, for any f with the displayed moments,
\[
 \|(U_{N,i}J_{i,h}-\omega_{i,h}J_{i,h}D_i)f\|
       \le C_i(\|xf\|+\|hDf\|+h\|f\|+h^{-1}\|I_h² f\|).  \tag{6}
\]
Every constant here is fixed for the literal local map and chosen chart. The right side weights only the position/momentum spreads and dilation invariant action. No comparison of the actual propagated state with a metaplectic state over a long time was assumed.

### 3. Polynomial-rank initial packet spaces and true logarithmic propagation

Let \(K=\lfloor h^{-\delta}\rfloor\). In any fixed real interval of length bounded above and below by positive constants, choose K disjoint smooth normalized bumps by taking scaled translates of one fixed nonzero C_c^∞ bump into K equal subintervals, leaving a small positive margin in each. Their span \(\mathcal E_i\) has dimension K and, uniformly over all vectors, for each fixed j,
\[
    \|\partial_x^j f\|\le C_j K^j\|f\|,
       \qquad \operatorname{supp}f\subset\text{the selected interval}.
\]
The norm inequality follows by disjoint supports even for derivatives. The intervals may depend on N while staying in a fixed bounded range and with uniformly positive lengths. On the full tensor space \(\mathcal E_h=\bigotimes_i\mathcal E_i\) the dimension is K^4 and all individual derivative/support bounds hold for arbitrary entangled f of norm 1 by orthogonality in the other factors. Dilate initially by \(D_{\sqrt h}^{\otimes4}\) (here \(D_r f(x)=r^{-1/2}f(x/r)\)). For j≥0 let
\[
    f_j=\bigotimes_i D_{\mu_i}^j D_{\sqrt h}\, f,
            \qquad r_{i,j}=\sqrt h\,\mu_i^j .
\]
Uniformly in f and j, the physical plane moments in each factor satisfy
\[
        \|x_i f_j\|\le C r_{i,j},\quad
        \|hD_{x_i}f_j\|\le C h K/r_{i,j},\quad
        \|I_{h,i}² f_j\|\le C h²K².                       \tag{7}
\]
The first two are exact scaling and the derivative estimate. The last follows from the dilation invariance of I_h and the fixed bounded support/second derivative of the original bumps.

Write \(J_h=\bigotimes_i J_{i,h}\) and \(\omega_h=\prod_i\omega_{i,h}\). Tensor telescoping at one step, using the bounded chart insertions and the unitary maps, applies (6) in each factor (also for entangled f). For a fixed small positive \(r_*\), set
\[
       L_N=\left\lfloor\frac{\log(r_*/\sqrt h)}{\log\mu_*}\right\rfloor,
       \quad r_{1,L_N}\in[r_*/\mu_*,r_*].
\]
The actual unitary telescope from j=0 to L_N, using (6),(7) on the explicit input f_j (not on the unknown actual propagated state), gives
\[
 \|Q_N^{L_N} J_h f_0-\omega_h^{L_N}J_h f_{L_N}\|
      \le C\sum_{j<L_N,i}(r_{i,j}+hK/r_{i,j}+h+h K²)
      \le C' r_*+o(1).                                    \tag{8}
\]
Indeed the first geometric sum is O(r_*), the second O(\sqrt h K)=o(1), and the last O(log(1/h)h K²)=o(1) since δ<1/2. All estimates are uniform over the full dimension K^4. At this time the other position spreads satisfy \(r_{i,L_N}\le r_*(\mu_i/\mu_*)^{L_N}\to0\) for i>1, while every momentum moment is at most C\sqrt h K=o(1). The inequality is asymptotic in N; the distinct multipliers may be extremely close at literal τ.

At j=0 both spreads tend to zero, so the initial J_h embedding is uniformly isometric up to o(1) and microlocalized at the fixed quadruple by (5) and the same first-moment factorization. Pick a smooth total-chord symbol q≥0,≤1, equal to one in a neighborhood of zero and supported strictly within the physical radius of P_G. Its exact quantum total-residue diagonal multiplier is ≤P_G (the Weyl character identity in the existing tensor notes). The quadruple has exact physical total zero; (5) and (7) give \(\langle J_h f_0,q_N J_h f_0\rangle=1-o(1)\) uniformly. Thus
\[
           \|(I-P_{\rm G})J_hf_0\|=o(1),
                \qquad \|J_h f_0\|=1+o(1).                \tag{9}
\]
The map from \(\mathcal E_h\) to the finite tensor given by \(f\mapsto P_{\rm G}J_h f_0\) has Gram operator I+o(1) in norm, by (9) for *all* unit vectors. It is injective. Its polar normalization is an exact isometric embedding \(T_h\) and differs from \(f\mapsto J_hf_0\) by o(1) in operator norm, since the positive Gram square root is I+o(1). Let E_N be the orthogonal projector onto the range of T_h. Then E_N≤P_G, rank K^4, and it has the claimed uniform microlocal localization by (5),(9). Applying (8) to T_h f instead of J_h f_0 changes its error by o(1).

### 4. Fixed extra physical propagation gives true escape, without a quantitative normal-form radius

The unknown chart radius in Moser's theorem need not be compared with the literal tiny τ. Let \(\gamma(t)=\kappa_1(t,0)\) for t near 0. Extend this unstable parameterization to arbitrary real t by
\(\gamma(t)=G^J\gamma(\mu_*^{-J}t)\) for any sufficiently large integer J, where G is the fixed physical state map. This definition is consistent by (2) on the unstable axis. Its image is the whole unstable leaf of p_1: any point on that leaf enters the local unstable chart under backward iteration. The positive or negative ray (indeed each) in this leaf is dense in the physical torus, since the structural conjugacy to the hyperbolic cat maps the local and global stable/unstable sets, and each corresponding irrational half-line is dense. Consequently choose a nonzero parameter t_0 on a compact interval I of positive length such that the physical total chord of \((\gamma(t),p_2,p_3,p_4)\) lies strictly outside the actual Green aperture on I. For example choose a point well outside that fixed small neighborhood by density and use continuity. Take a fixed smooth scalar total-chord loss b with 0≤b≤1, supported outside the actual aperture and identically 1 on an open neighborhood of those chords (shrink I to lie in that neighborhood). Its exact diagonal quantum multiplier satisfies \(0\le b_N\le I-P_{\rm G}\).

Now choose the extra fixed integer J as large as needed and put \(r_*=\mu_*^{-J}|t_0|\). This can be made arbitrarily small in the already chosen fixed normal charts. With \(L_N\) as in §3, select the first factor's normalized bump support interval inside
\[
                         (\mu_*^{J}r_{1,L_N})^{-1}I .
\]
Since \(\mu_*^J r_{1,L_N}\in[|t_0|/\mu_*,|t_0|]\), these intervals stay in a fixed bounded range and have lengths uniformly bounded below. Use a concentric interval of e.g. half that length to give a margin. The other three bump support intervals can be any fixed bounded intervals, for example [-1,1]. All the moment constants in §3 are thereby uniform also as J is increased, because these scaled first intervals remain in the same bounded range with lengths bounded below independently of J, and the four fixed local chart constants in (6) were chosen already. For sufficiently large J every final position support in §3 lies in the inner normal chart; all momenta tend to zero.

Evaluate \(b_N\) after the fixed extra J physical iterates, on the approximation \(J_h f_{L_N}\) of (8). Only fixed J Egorov is used:
\[
 J_h^*Q_N^{-J}b_N Q_N^J J_h
                =\operatorname{Op}_h(a_J)+O_J(h),
\]
by fixed-time torus Egorov and (5), where a_J is compact smooth and agrees in the inner normal chart with \(b(\Sigma G^{J,\times4}(\kappa_i(x_i,\xi_i)))\). Compare a_J to its value at ξ=0. The difference vanishes when all momenta vanish, and factors as \(\sum_i\xi_i c_i(x,\xi)\) with bounded fixed smooth coefficients (outside a compact region use a smooth extension of a_J(x,0) and divide by |ξ|² for |ξ|≥1). Exact Weyl multiplication by ξ_i and the uniform moment bounds (7) give
\[
 \langle f_{L_N},\operatorname{Op}_h(a_J)f_{L_N}\rangle
   = \int_{\mathbb R^4}a_J(x,0)|f_{L_N}(x)|²dx+o(1)
\]
uniformly on the full space; constants may depend on fixed J. On the support of this profile the first axis evolves exactly by the global parameter identity to \(\gamma(\mu_*^J x_1)\) with \(\mu_*^J x_1\in I\). The other three axes have positions tending uniformly to 0 by their smaller multipliers; their fixed J images thus converge uniformly to p_i. By the open margin chosen for b, for all sufficiently large N the integrand multiplier is identically one throughout the support. Therefore this expectation is \(1+o(1)\) uniformly.

The difference between the actual state \(Q_N^{L_N+J}T_hf\) and \(\omega_h^{L_N}Q_N^J J_h f_{L_N}\) has norm at most \(C' r_*+o(1)\) by true unitarity and (8),(9). The latter vector has norm ≤1+C'r_*+o(1), and since \(\|b_N\|\le1\), the difference of b expectations is at most \((2+C'r_*+o(1))(C'r_*+o(1))\). Choose fixed J so large that this is eventually <\(\vartheta²\) with some strict margin (r_* tends geometrically to 0 as J increases and C' is independent of J). Thus on every unit f in \(\mathcal E_h\),
\[
       \langle Q_N^{L_N+J}T_hf,b_NQ_N^{L_N+J}T_hf\rangle
                                                        >1-\vartheta² .
\]
Because \(b_N\le I-P_{\rm G}\) and T_h is an exact isometry, this proves (1) with \(t_N=L_N+J\). Here \(J, r_*\) are fixed in N, so the stated half-Ehrenfest asymptotic holds. Finally K^4\ge c_\delta N^{4\delta}\), for all sufficiently large N on the actual odd tower.

The gate can be inserted in a product as an exact orthogonal factor E_N followed by t_N **unrestricted** actual steps and a final P_G: that local operator norm is at most theta. Disjoint such prescribed factors multiply the norm bound by contractivity, but this does not justify a summed marked-event expansion or a product with additional unknown intermediate apertures. E_N has polynomial rank but is still a small selected part of the entire physical aperture; its construction does not assert capture of all approximate trapped modes. The theorem does not assert any N-uniform fourth moment or canonical Heisenberg limit.



### Clarification of the uniform comb reduction of microlocal remainders (independent review)

For completeness, because unrestricted point sampling is not bounded on plain L², all off-chart remainders used in §2 can be measured in semiclassical Schwartz seminorms. Directly for a Schwartz f, Cauchy–Schwarz on the sum over deck translates with weights (1+|a|)^{-2}, then the elementary Sobolev point estimate on each grid interval of length \(\Delta=1/N=2\pi h\), gives
\[
  \|\mathcal S_N f\|_{\ell²}²
          \le C\left(\|\langle x\rangle f\|_2²
                      +\|\langle x\rangle hD f\|_2²\right).
\]
Indeed \(\Delta|f(q_j)|²\le C\int_{q_j-\Delta/2}^{q_j+\Delta/2}(|f(x)|²+\Delta²|f'(x)|²)dx\); the lattice intervals are disjoint up to endpoints and the position weights are equivalent on each interval. The deck phases do not affect this bound. Thus remainders that are O(h^M) in these two weighted semiclassical norms remain O(h^M) under the normalized comb reduction. The fixed-time local FIO calculus with compact phase cutoffs gives these weighted norms of arbitrary-order nonstationary remainders by inserting x and hD before the integration by parts. To justify this also for the exact plane unitary, the literal kick generator is a fixed finite sum of Weyl shifts: its commutators with x and hD divided by h are uniformly bounded, and iterated commutators divided by the corresponding power of h are likewise uniformly bounded. Fixed-time Duhamel therefore propagates any fixed polynomial semiclassical Schwartz norm (sum of \(\|x^a(hD)^b f\|\) with bounded total degree) with constants independent of N, inductively commuting the coordinate powers across the unitary. The fixed bare metaplectic step intertwines the linear coordinates exactly, hence has the same property. Comparing a fixed compact local FIO parametrix with this exact unitary by Duhamel propagates its arbitrarily high-order weighted-cutoff residual in those norms, not merely in unweighted L². The fixed deck translation preserves the estimates. Consequently every localized quotient/comb remainder in (4)–(6) has the required summable deck and weighted sampling control. This makes explicit why no estimate is asserted for sampling an arbitrary L²-small error.

The exact distinct fixed-point ordering used here is that of native_tensor_trapped_parallelogram_noncommuting_approximants_criterion §2: the four actual Taylor quadratic coefficients of the generator at these fixed points are −19.606, −19.594, 24.306, 24.894; the Hessian entries are twice these coefficients if they multiply the square displacement. The trace of the actual linearized shear/cat is strictly decreasing in that coefficient, giving the stated unique largest unstable multiplier at (0,0), in both physical time directions. The source TRACE1095's effective-time normalization is understood accordingly.

## Part II: Appendix to the actual Moser escape gate: exact logarithmic normal-coordinate model

This strengthens the preceding part, without changing its fixed-chart FIO/comb arguments, its tiny fixed physical aperture, or its selected (not exhaustive) nature.

**Theorem.** For every fixed \(0<\delta<1\), \(0<\alpha<1-\delta\), and \(0<\vartheta<1\), the same literal tensor map and exact Green aperture have microlocalized orthogonal projectors \(E_N\le P_{\rm G}\) at the same nonpair four-fixed-point configuration with
\[
       \operatorname{rank} E_N\ge c_\delta N^{4\delta},
       \qquad t_N=\frac{\alpha \log(1/h)}{\log\mu_*}+O(1),
       \qquad \|P_{\rm G}Q_N^{t_N}E_N\|\le \vartheta .
\]
Here all limits are along the actual odd 41-power dimensions, and the actual four multipliers and coordinate conventions are as in the parent note. This is a short logarithmic free gate, not a stronger time lower bound at all states. Its rank exponent can approach the full tensor Hilbert dimension exponent 4, although its rank fraction need not stay positive; every selected state is localized at one fixed quadruple, not every state of the full aperture. The half-Ehrenfest rank theorem in the parent note follows also when α=1/2, δ<1/2.

### 1. Exact dilation model in logarithmic position coordinates

Keep each actual classical chart \(\kappa_i\), and the exact model \(W_{i,h}=e^{-iH_i(I_h)/h}\) of the parent note, \(H_i(t)=a_i t+F_i(t)\), \(a_i=\log\mu_i>0\), with \(F_i\in C_c^\infty(\mathbb R;\mathbb R)\), \(F_i(t)=O(t²)\) near zero. In the conjugate copy use its ordinary reflected canonical coordinate; the model Hamiltonian may equivalently be written \(-H_i(-t)\), which has the same linear derivative a_i and a smooth compact quadratic remainder. Thus the following exact estimates are identical for every leg.

Restrict to the positive x-axis half-space, a reducing subspace for the dilation generator I_h and hence its spectral functions. The unitary coordinate map
\[
      (\mathcal L f)(y)=e^{y/2}f(e^y),\qquad y\in\mathbb R
\]
sends \(L²(\mathbb R_+,dx)\) to \(L²(\mathbb R,dy)\) with exact \(\mathcal L I_h\mathcal L^{-1}=hD_y\), \(D_y=-i\partial_y\). In particular
\[
  \mathcal L W_{i,h}^{j}\mathcal L^{-1}
                  = e^{-i j a_i D_y} e^{-i j F_i(hD_y)/h}.  \tag{1}
\]
The first factor is translation by j a_i in y. The two factors commute. We will use this identity instead of comparing W to the linear dilation in norm.

For any fixed \(\chi\in C_c^\infty(\mathbb R)\), a real smooth F as above has \(|F'(p)|\le C|p|\) globally and bounded F''. By the Fourier convolution formula for the multiplication commutator, using any consistent Fourier transform normalized for D_y,
\[
  \widehat{[\chi,F(hD_y)]v}(\xi)
      =c\int\widehat\chi(\xi-\eta)
               [F(h\eta)-F(h\xi)]\widehat v(\eta)\,d\eta.
\]
Taylor's theorem gives \(|F(h\eta)-F(h\xi)|\le C h² |\xi-\eta|(|\eta|+|\xi-\eta|)\). Young's convolution inequality and the Schwartz Fourier moments of χ therefore yield the exact uniform norm bound
\[
    \|[\chi,F(hD_y)]v\|
                  \le C_\chi h²(\|D_yv\|+\|v\|).            \tag{2}
\]
Here the uniform constant only uses the fixed F derivatives and finitely many integrable Fourier moments. The formula holds on H¹ by density. For \(v_j=e^{-ij F(hD_y)/h}v\), all derivative norms of v_j equal those of v, and if χ=1 on the support of v then Duhamel in this unitary group gives
\[
       \|(1-\chi)v_j\|
           \le \int_0^j h^{-1}\|[\chi,F(hD_y)]v_s\|ds
           \le C_\chi j h(\|D_yv\|+\|v\|),\qquad j\ge0.   \tag{3}
\]
The derivative bounds also apply to χv_j by the ordinary product rule. This ensures that the *exact nonlinear normal-form* wave remains within a fixed log-coordinate tube up to small norm leakage. Importantly no assumption of exponential weighted moments in y for v_j is made; those may fail after applying the spectral multiplier. We only use truncated log-coordinate tubes and the explicit L² tail (3).

### 2. Polynomially large packet space, controlled model tube and true finite-map propagation

Choose \(K=\lfloor h^{-\delta}\rfloor\), \(r_0=h^\alpha\). All normalized packet profiles in the parent note's disjoint bump construction can be placed in fixed bounded **positive** x-intervals with positive lower endpoints, with first interval allowed to change within a compact positive range and with uniformly positive length. This ensures that after \(\mathcal L\) the initial profiles v belong to compact y intervals and satisfy \(\|\partial_y^k v\|\le C_k K^k\) for each fixed k: chain rule uses bounded x and its reciprocal on these intervals. Choose log cutoffs χ equal to one on the profile support, compactly supported in a slightly larger interval. The cutoff derivatives and Fourier moments are uniform for the allowed varying first interval, e.g. by a fixed smooth translated/rescaled plateau. All statements here hold in each leg for arbitrary entangled tensor vectors by acting as a one-leg estimate tensored with the identity (or by the vector-valued Young inequality in (2)). Retain the full K^4 dimensional tensor product.

Use the incoming scaling \(D_{r_0}\) in each leg and write \(f_j=\bigotimes_i W_{i,h}^j D_{r_0} f\) for the exact model tensor evolution of any unit profile f. Equivalently in log coordinates each position variable has moved by \(\log r_{i,j}:=\log r_0+j\log\mu_i\), with residual normalized wave \(v_j=e^{-ijF_i(hD_y)/h}v\) as (1). By (3), after pulling back to x on each leg, truncate the log-coordinate residual by χ; let g_j be the resulting tensor with all four cutoffs (their norms ≤1). Then
\[
       \|f_j-g_j\|\le C j hK,qquad
       \|x_i g_j\|\le C r_{i,j},\qquad
       \|hD_{x_i}g_j\|\le C hK/r_{i,j}.                    \tag{4}
\]
The first follows by telescoping the four cutoffs and (3) (the other legs' operations contract). The second follows from the compact log support, hence x_i in a fixed multiple of r_{i,j}. For the last use
\[
       f(x)=x^{-1/2}(\chi v_j)(\log(x/r_{i,j})),
       \qquad
       f'(x)=x^{-3/2}[(\chi v_j)'-\tfrac12\chi v_j](\log(x/r_{i,j})).
\]
The L² change of variables bounds the derivative by \(C r_{i,j}^{-1}K\), as the support stays between fixed positive multiples of r_{i,j}. This formula and inequality hold for the other tensor variables as L²-valued coordinates. The constants are independent of j and h.

Use the fixed-chart comparison of the parent note §2 **before** replacing W with D using its (3). Its proof yields, from the actual one-step graph quotient and its vanishing-at-origin principal symbol,
\[
 \|(U_{N,i}J_{i,h}-\omega_{i,h}J_{i,h}W_{i,h})u\|
          \le C_i(\|xu\|+\|hD_xu\|+h\|u\|).             \tag{5}
\]
This is a fixed-time estimate on arbitrary u with the two basic moments, independent of any dynamical cutoff. The same exact bounded operators on the left control \(f_j-g_j\) at cost O(jhK). Tensoring and telescoping as in the parent note, choose a fixed tiny r_*>0 and
\[
       L_N=\left\lfloor\frac{\log(r_*/r_0)}{\log\mu_*}\right\rfloor.
\]
Using (4),(5) at each step on the explicit exact normal model (not on the unknown actual evolution) then the true finite unitarity gives
\[
 \begin{split}
 \,\|Q_N^{L_N}J_h f_0-\omega_h^{L_N}J_h f_{L_N}\|
   &\le C\sum_{j<L_N}\left[\sum_i(r_{i,j}+hK/r_{i,j})+h+jhK\right]\\
   &\le C' r_*+C'(hK/r_0)+O(h\log N+hK\log² N)\\
   &= C' r_*+o(1).                                          \tag{6}
 \end{split}
\]
The geometric position sum is O(r_*), the momentum sum O(hK/r_0), and hK/r_0=O(h^{1-\delta-\alpha})→0 by hypothesis. The log-tube errors sum to o(1) because δ<1. This gives exact finite approximate propagation at L_N over the entire K^4 dimensional space, with no uncontrolled action phase. At time L_N, the truncated tensor g_{L_N} differs from f_{L_N} by o(1), its other three position spreads tend to 0 since \(r_{i,L_N}/r_{1,L_N}=(\mu_i/\mu_*)^{L_N}\to0\), and each momentum moment tends to zero by (4).

### 3. Exact initial projector and fixed extra physical escape

The initial moments are O(r_0+hK/r_0)=o(1), so the parent note's exact initial Gram and hard P_G projection argument remains valid uniformly over rank K^4, with polar isometric embedding \(T_h\) differing from \(J_h f_0\) by o(1). This gives E_N≤P_G of exact rank K^4 and microlocal localization at the quadruple, by the same fixed smooth cutoff tests. The initial bump derivatives are the only change in scale.

To choose the final escaping tube, use the parent note's global unstable parameter \(\gamma(t)\) and choose a **positive** compact interval I around some positive t_0 along that ray such that the total chord of \((\gamma(t),p_2,p_3,p_4)\) is outside the physical aperture with open margin (density of the positive irrational ray persists under the structural conjugacy). Pick b=1 on a neighborhood of those chords, as in that note, so \(0\le b_N\le I-P_G\). Choose fixed extra J large and put \(r_* = \mu_*^{-J}t_0\). For each N let the first profile support lie in an interior subinterval of \((\mu_*^J r_{1,L_N})^{-1}I\). Choose its log cutoff χ to have support in the **interior** of the log of the latter interval and to equal one on the log of the profile support. This is possible with uniform cutoff constants since \(\mu_*^Jr_{1,L_N}\in[t_0/\mu_*,t_0]\), giving only a bounded log interval translation, and I is fixed. Thus even the truncated exact normal-model residual fits in the desired physical escape interval; it is not being treated as a linear-evolved wave. All other log cutoffs can be fixed compact intervals around their positive profile supports. Our constants in (6) are independent of J by these uniform tube and profile bounds and fixed local charts.

Use the true finite Q_N extra J steps and fixed J Egorov, as in the parent note. On the truncated model g_{L_N} the fixed pulled-back loss symbol may be evaluated at ξ=0 with error o(1), because all momentum moments tend to zero and the same ξ-factorization works. On its support the first unstable coordinate after these J steps is \(\gamma(\mu_*^J x_1)\) with \(\mu_*^J x_1\in I\), and the other factors tend to p_i. The symbol is identically one on this support eventually, by the chosen open margin. The norm of g_{L_N} tends uniformly to one by (4) and exact model unitarity. Hence the expectation of b on \(Q_N^J J_h g_{L_N}\) is 1+o(1). Replacing g by f_{L_N} costs o(1) by the tail bound and bounded chart. Comparing that model with \(Q_N^{L_N+J}T_h f\) via (6) costs at most \((2+C'r_*+o(1))(C'r_*+o(1))\) in expectation. Choose J so large that this loss is eventually <\(\vartheta²\) with strict margin. The exact diagonal domination \(b_N\le I-P_G\) then gives the asserted norm inequality at \(t_N=L_N+J=\alpha\log(1/h)/\log\mu_*+O(1)\).

This proves the stated rank/time improvement for the selected nonpair gate. One can more generally choose any \(r_0\to0,K\to\infty\) with \(hK/r_0\to0\) and \(hK\log²(1/r_0)\to0\) (the same proof and telescope, taking \(L_N\asymp\log(1/r_0)\)); the polynomial exponents above give a clean particular case. No full lower bound on the number of escaping states of the entire coherent transfer, no persistent-access assertion, and no signed event summation is implied.
