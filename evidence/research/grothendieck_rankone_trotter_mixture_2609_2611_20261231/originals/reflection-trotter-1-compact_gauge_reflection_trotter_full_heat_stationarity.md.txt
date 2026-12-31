# Compact-gauge rank-one Trotter comparison uniformly at microscopic scale: full Dyson semigroup stationarity

**31 December 2026 candidate general theorem.** This closes the missing semigroup (not only infinitesimal-generator) implication in `small_reflection_stationarity_forces_dyson_positive_generator_and_sine_pair.md`, source SHA b066abe7d167eb88fe018185fb24530c83ddc21f072cb47f9568540c6ee81f48. It uses its uniform compact-gauge rank-one Taylor estimate (5), and the previous common-root reflection continuity packet SHA 0f62518ef678ee1a409099f3fd6e6d3061fe5970b62507444614fc5808676530. It also uses the exact finite positive-ratio probe dual (`heat_transfer_global_microscopic_positive_ratio_dual.md`, #700 blob 25ab291b3b133c57a511ecfe792bec0ffaad04b7), general common-root weak heat forward continuity (root-gauge source 74fa969c…), and unit-component density invariance (`native_wide_ratio_heat_and_ergodic_intensity_invariance.md`, #700 blob e2fdf7379514260b08725a54cdd0154b0cc301b3). The independently peer-audited root large-microscopic-time relaxation theorem is `groth-next/heat-relaxation-31/full_large_fixed_microscopic_heat_relaxation_unit_component_density.md`, SHA 06d4035ca2ca8160c7ddafbe61bfaf1f9bb5e2b658c84903efb0508fb3d1592c, with arbitrary-component-density companion `micro-heat-31/arbitrary_component_density_full_heat_relaxation.md`, SHA a4de9e7d9c00602a9dd30eeb9a7f2dba13c79d39c4970a360aa2c7d7e746c823. Its unit-density conclusion T_s P→Sine₂ as s→∞ supplies the final implication. A new conditional stochastic characterization and a uniform finite Trotter estimate are proved here. No actual literal-pin invariance has been established.

## 1. Statement

For dimension N let G_N be the unfolded circular Dyson generator, equivalently 2π²Δ/N² on U(N), Δ the unnormalized Hilbert–Schmidt Laplace–Beltrami. Let P_s^N=exp(sG_N). For a real angle φ, let T_φ^N be left multiplication by the independent Haar-vector rank-one reflection e^{iφ vv*}, and S_φ^N=(T_φ^N+T_{−φ}^N)/2. Neither reference distribution nor the physical fixed map is altered in defining these auxiliary transitions. Write \(c_{N,\varphi}=\varphi²N/[4\pi²(N+1)]\). For a fixed finite positive microscopic ratio product F_N(U,X) at one origin (including any fixed centers), and compact gauge cutoff χ_M(q_N(z₀)) as in the previous source, put \(\Phi_{N,M}=E_X F_N\chi_M(q_N(z₀))\). Then for fixed s≥0, m=\(\lfloor4\pi²s/\varphi²\rfloor\), and small nonzero φ,
\[
 \boxed{\ \sup_U |(S_\varphi^N)^m\Phi_{N,M}(U)-P_s^N\Phi_{N,M}(U)|\le C_{M,F}\big[(1+s)|\varphi|+(1+s)/N\big].\ }       \tag{1}
\]
All N≥3; constants may be enlarged for finitely many small dimensions. No density, count moment, simplicity, or uniform prelimit process regularity is needed for (1). The compact complex-gauge cutoff is part of the observable for this uniform claim; it is not assumed to be one with high probability globally over all finite spectra.

Let P be any weak common-root subsequential limit of finite unitary spectra, with component density one a.s. Suppose there exist positive angles \(\varphi_j\downarrow0\) with \(\mathscr R_{\varphi_j}P=P=\mathscr R_{-\varphi_j}P\) as in the preceding source. Then P is stationary for **every** fixed microscopic time of the limiting common-root Dyson weak-law semigroup T_s:
\[
                                  T_sP=P,\qquad s≥0.                 \tag{2}
\]
This is the full weak law of the unweighted point process, not just its pair measure or a stationarity equation for mixed probe variables. In fact it is enough that P be invariant under the *sign-symmetrized* limiting transition at those angles. The independently audited large-s unit-component-density heat convergence T_sP→Sine₂ (exact source above) together with (2) forces P=Sine₂. The native short bridge implements each fixed rank-one transition on the 41-power tower as in A/B/C, so actual native invariance of these symmetrized reflected local laws and unit component density would suffice for the full weak target on that tower. Neither actual hypothesis follows from design moments or the Trotter theorem; the original untreated J₂ transfer still needs separate pair UI. The statement says nothing about other invariant laws at a fixed single phase.

## 2. Exact closed finite probe differential algebra

The only new estimate needed beyond the preceding uniform first-reflection Taylor theorem is
\[
                      \|G_N²\Phi_{N,M}\|_\infty+\|G_N\Phi_{N,M}\|_\infty\le C_{M,F}.        \tag{3}
\]
We give the complete finite algebra ensuring it, rather than a heuristic differentiation of singular eigenvalue forces. Set c=π/N, k(t)=c cot(ct), and q(z)=Σ_i k(z−x_i) for any off-real z (both half-planes, lower field by conjugation). Work first at regular eigenvalues and pairwise distinct probes, then take removable limits. The finite generator is \(G_N=\frac12\sum_i\partial_i²+\sum_{i<j}k(x_i−x_j)(\partial_i−\partial_j)\), with \(\Gamma(f,g)=G(fg)-fGg-gGf=Σ_i\partial_i f\partial_i g\). All variables x_i count labels, including coincident ones by smooth extension. At a fixed off-real z, \(Gq(z)=-q(z)\partial_z q(z)\) was explicitly proved in (9) of the previous source. Probe differentiation commutes with the finite x-generator, so for every fixed derivative order r,
\[
       G(\partial_z^r q)=-\partial_z^r(q\partial_z q),               \tag{4}
\]
a polynomial in finitely many field derivatives.

For two off-real probe parameters z,w there is the **exact closed covariance field**
\[
 A_N(z,w):=\sum_i k(z-x_i)k(w-x_i)
        =k(w-z)[q(z)-q(w)]-Nc².                                     \tag{5}
\]
This is the elementary cot identity; use \(\cot(b-a)(\cot a-\cot b)=1+\cot a\cot b\) and multiply by the proper c powers. At z=w the right side is the removable \(-\partial_z q(z)-Nc²\), because k has residue one. Thus
\[
 \Gamma(q(z),q(w))=\partial_z\partial_w A_N(z,w),\qquad
 \Gamma(\partial_z^r q(z),\partial_w^s q(w))=\partial_z^{r+1}\partial_w^{s+1} A_N(z,w).         \tag{6}
\]
Signs are positive because both configuration derivatives incur a minus sign. Complex conjugates are covered by lower probe arguments, since the finite spectrum is real in x. Equations (5)–(6) express every covariance as finite linear combinations of q-derivatives with fixed divided-difference coefficients; at a coinciding probe limit it is still a fixed linear expression in higher q-derivatives. Those coefficients are uniformly bounded in N at fixed distinct off-real arguments for all large N (the other cot poles at z−w=mN eventually leave their fixed compact set); at coincidences use the Taylor expansion k(t)=1/t+analytic odd remainder with bounded coefficients. Small finitely many N can be treated separately in the original nonsingular sum (5), avoiding any artificial period-related probe coincidence. If two probes differ by exactly a real multiple of N, q(z) and its derivatives coincide and the same Taylor-removable formula applies. No inverse small spectral gap appears here.

For the finite balanced ratio object
\[
 B_N(w)=\prod_{i,a}\sin[c(x_i-w_a)]^{\sigma_a},\quad\sigma_a\in\{±1\},\quad\sum_a\sigma_a=0,
\]
the physical normalized positive F_N is exactly its specialization to suitable conjugate numerator/denominator probes (or finite product thereof). A constant scalar normalization, if any in another convention, does not depend on x and does not affect the equations below. We have
\[
     \partial_{w_a} B_N=\sigma_a q(w_a) B_N,\qquad
     \Gamma(B_N,q(z))=B_N\sum_a\sigma_a\partial_z A_N(w_a,z).         \tag{7}
\]
The first follows by differentiating log sin: −σ_a k(x_i-w_a)=σ_a k(w_a-x_i). The second follows using \(\partial_i B_N=-B_N\sum_a\sigma_a k(w_a-x_i)\), \(\partial_iq(z)=-k'(z-x_i)\). Covariances with q derivatives follow by differentiating in z. By the prior exact probe dual,
\[
 GB_N=D_{N,w}B_N,\quad D_{N,w}=-\tfrac12\sum_a\sigma_a\partial_{w_a}²
   +\sum_{a<b}k(w_a-w_b)(\sigma_a\partial_{w_b}-\sigma_b\partial_{w_a}).  \tag{8}
\]
Together with (7), this is exactly B_N times a polynomial of degree ≤2 in q(w_a), q'(w_a), with fixed coefficient cot probe factors; same-probe collisions are removable by the analogous divided difference, or choose pairwise distinct positive centers/heights and pass to coincidence by continuity where needed. Thus the product/chain rules (4)–(8) give a **closed finite expression algebra**: G applied to B_N times a polynomial in finitely many q^{(r)} at the original probes and the reference, times a fixed smooth function of q(z₀),\bar q(z₀), remains a finite sum of exactly this form, with only finitely many higher field derivatives, products, cot/divided-difference constants and derivatives of the smooth function. One can verify this inductively: G of a polynomial is determined by (4) and all covariances (6); G of the smooth function is determined by its derivatives of order at most two and the reference (4),(6); products contribute (6),(7). No derivative of the positive-ratio factor needs to be bounded by an absolute unscreened far-force sum.

Take the smooth reference function to be χ_M, supported on |q(z₀)|≤2M. All its derivatives vanish outside the same closed compact disk. At the physical probes 0≤B_N=F_N≤1; on this disk every q at the finitely many fixed probes is bounded by C_M via equation (2) of the preceding source, and every fixed derivative is bounded by C_{M,r} (positive Poisson comparison and analytic Cauchy estimates). Consequently each of the finitely many expressions after ONE or TWO applications of G is uniformly bounded in N and all spectra, pointwise in the common origin, including configurations of arbitrary multiplicity. Indeed every term still contains the original B_N and some derivative of χ_M, so outside the disk it is zero, and inside all polynomial factors are bounded. The positive ratio observable and field cutoff are smooth class functions at finite dimensions (resolvents and positive interior determinants), so an identity verified on regular spectra extends by continuity. Integrating over the compact uniform origin commutes with G and gives (3). This proof does not assume square-count boundedness or a moment of the uncut far real field. A cutoff depending only on the real part without controlling local density would not give these pointwise algebraic bounds.

## 3. Uniform full Trotter in the commuting central algebra

Equation (5) of the preceding source gives the operator-in-sup-norm estimate on our fixed test
\[
       \|(S_\varphi^N-I)\Phi_{N,M}-c_{N,\varphi}G_N\Phi_{N,M}\|_\infty
               \le C_{M,F}|\varphi|³.                              \tag{9}
\]
The coefficient is exactly as stated because the symmetric average is half the symmetric second quotient, and the common-root observable annihilates the global scalar generator. Dynkin's identity and (3), twice integrated for heat, give
\[
       \|(P_c^N-I)\Phi_{N,M}-cG_N\Phi_{N,M}\|_\infty≤\tfrac12 c² \|G_N²\Phi_{N,M}\|_\infty≤C_{M,F} c².              \tag{10}
\]
The unitary-group heat kernel for a bi-invariant metric is central. Each reflection law is also central by Haar vector invariance, and so is their symmetrization. In particular P_c^N and S_φ^N commute as convolution operators (alternatively the heat intertwines every left multiplication). Both contract the sup norm on all bounded functions. Thus the algebraic telescoping identity, evaluated on the single fixed test, gives
\[
 \|(S_\varphi^N)^m\Phi-(P_c^N)^m\Phi\|_\infty
  \le\sum_{j=0}^{m-1}\|(S_\varphi^N)^{m-1-j}(P_c^N)^j(S_\varphi^N-P_c^N)\Phi\|_\infty
  \le m C_{M,F}(|\varphi|³+c²),                                    \tag{11}
\]
with c=c_{N,φ}. This is the crucial usage of commutation: no derivative bound on heat-evolved functions or on increasingly long reflection words is needed. The estimate is for full bounded positive ratios, not irreducible characters or a signed coefficient truncation. For m=⌊4π²s/φ²⌋, the right side is O_{M,F}(s|φ|); \(|mc-s|≤C(s/N+φ²)\) by the exact value of c. Also \(\|P_{mc}^N\Phi-P_s^N\Phi\|∞≤|mc-s|\|G_N\Phi\|∞\) by the heat contraction and (3). This proves (1), including s=0. One could use much finer higher-order algebra for rates, but the uniform O(φ) is enough.

## 4. Passing the commuting comparison to weak laws

Fix any realizing subsequence U_N of P (random initial spectra admitted), and fix j. Then φ_j and m_j=⌊4π²s/φ_j²⌋ are fixed as N→∞, however large the integer m_j is. Apply the preceding rooted rank-one continuity theorem at each reflection step, with independent Haar vectors and one retained uniform origin. Interlacing changes interval counts by at most two, and preserves the component density; consequently the continuity hypothesis applies at every step. Induction uses the identity \(\mathscr S_{\varphi_j}P=P\), where \(\mathscr S\) is the symmetrized limiting reflection law (throw an independent equal sign). Hence the finite reflection chain at step m_j has rooted weak law tending to P. The same unit-density complex-field extension in the preceding source gives convergence in expectation for the bounded compact-gauge observable, including the reference q(z₀), to \(E_P F\chi_M(q)\). We may use Haar vectors in this comparison even if the actual fixed-phase invariance was obtained through a native fixed-degree design, since the one-step weak transition agrees exactly in the limit under density one.

For the heat side, the prior forward weak-law continuity theorem identifies the rooted law of P_s^N U_N with T_sP at every fixed s. The separate prior component-intensity-invariance theorem (#700 native_wide_ratio_heat_and_ergodic_intensity_invariance.md) ensures T_sP also has component density one a.s., since P does. Thus the same complex-field convergence applies to its compact-gauge observables, with limit \(E_{T_sP} F\chi_M(q)\). Taking N→∞ in (1), for each fixed j, yields
\[
       |E_P F\chi_M(q)-E_{T_sP}F\chi_M(q)|≤C_{M,F}(1+s)|\varphi_j|.    \tag{12}
\]
Now j→∞ with M,s fixed proves equality. Let M→∞ by bounded convergence on both limiting laws (the compensated q exists in probability as a finite complex variable under the density hypothesis). Therefore E_P F=E_{T_sP} F for the complete positive ratio hierarchy. It determines the full weak law: the paired-height/Poisson positive ratio probes generate a Laplace-determining class, using exact first intensity and integrable Cauchy tails, as already established in the project (alternatively take a small-a ratio to recover Laplace transform of finitely many Poisson-smoothed counts by products and positive integer powers, then approximate compact nonnegative smooth tests). This gives (2). For explicit approximation, for each fixed b>0, g_{a,b}/(2a)→c_b uniformly relative to c_b; choose a_j=t/(2k) and k integer powers with k→∞ to get each exp(-t Σ c_b(x−u)). Products give joint Laplace transforms of any finitely many positive Poisson convolutions. Approximate a compact smooth nonnegative test by positive weighted Riemann sums of its convolution with Cauchy kernels at height b→0; the L¹ error yields Laplace error by exact first intensity. The point-process Laplace functions determine its weak law. This makes the last step independent of any DPP or bead-chain uniqueness theorem.

Import the independently audited large-time Dyson theorem T_sP→Sine₂ as s→∞ for density-one laws at the linked exact SHA and its proved scope; (2) yields P=Sine₂ immediately. Importantly this route never invokes the open single-angle rank-one Gibbs uniqueness question, nor a martingale/ISDE core or circular-to-line path convergence. The two limits in (12) are in the correct order because (1) is uniform in N; no diagonal assumption about a finite-dimensional group mixing time is hidden. It also resolves the potential escaped-field obstruction for rank-one noise precisely through the density hypothesis and the compact observable cutoff, rather than substituting a stronger count moment. The actual native missing premise remains symmetrized small-reflection invariance, together with component-density rigidity of the unperturbed native limits. Pair UI is still a separate finite-array requirement for canonical J₂.
