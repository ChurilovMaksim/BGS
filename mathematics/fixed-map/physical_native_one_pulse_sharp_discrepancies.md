# One-impulse primitive pairs with few different sharp native symbols

## Scope and theorem
**Claim:** BGS-TRACE-801. **Date:** 16 December 2026.


Let
\[
 L=\begin{pmatrix}3&-4\\-2&3\end{pmatrix},\qquad \lambda=3+2\sqrt2,\qquad
 r=\lambda^{-1},\qquad \tau=10^{-80}.
\]
Use the original odd-dimensional zero-character matrix \(U_N=e^{iN\tau A_N}M_N\), its actual classical map \(F=\Phi_g^{-\tau/(2\pi)}\circ L\), and the near-identity structural conjugacy \(FH=HL\) of [FM-001](fixed_model_symmetry_theorem.md). There is no auxiliary even-dimensional trace in the argument. Let \(\mu=(H^{-1})_*dz\), with \(dz\) normalized physical area, and use the exact geometric root coefficients \(\beta_{N,m}(x)\), \(x\in G_m=\operatorname{Fix}(L^m)\), from the [exact odd orbit trace](../spectral_research/proofs/research_continuation_2026_10_20/odd_trace_and_algebraic_rigidity.md). For bare roots \(x,y\), compare the original sharp geometric position words of \(H(x)\) and \(H(y)\), with cells centered at \(k/7\), \(k\in\mathbb Z/7\). The proof also allows the \(O(N^{-1})\) cut shifts of the native chain arcs. This is a geometric word on true classical closed orbits, not a sharp quantum-path projection.

Set
\[
 e_2=(0,1),\qquad v_m=(I-L^m)^{-1}e_2\bmod\mathbb Z^2,\qquad
 v_{m,i}=L^{-i}v_m\ (i\bmod m),\qquad v_\infty=P_s e_2\bmod\mathbb Z^2 ,
\]
where \(P_s\) is the stable projection of \(L\). The \(m\) directed displacements \(v_{m,i}\) are distinct for all large \(m\). A synchronized pair has roots \(x\) and \(x+v_{m,i}\). Its independently re-rooted version has roots \(x\) and \(L^{-s}(x+v_{m,i})\), for any \(s\bmod m\); in that case compare the words **after** aligning by \(s\). In either version keep only distinct primitive geometric orbits whose cyclic words are different. The independently re-rooted event is a Boolean union: count every ordered rooted pair once, even if it has several eligible witnesses. No union with the reverse displacement family is made.

For an ordered set \(\mathcal Q_{N,m}\) of rooted pairs define its signed and absolute canonical masses by
\[
 \mathcal S_N(\mathcal Q)=N^{-2}\sum_m w(m/N)
      \sum_{(x,y)\in\mathcal Q_{N,m}}\overline{\beta_{N,m}(x)}\,\beta_{N,m}(y),
 \qquad
 \mathcal A_N(\mathcal Q)=N^{-2}\sum_m w(m/N)
      \sum_{(x,y)\in\mathcal Q_{N,m}}|\beta_{N,m}(x)\beta_{N,m}(y)| ,
\]
where \(w(t)=16(1-4|t-\tfrac32|)_+^2\), the canonical weight of [TRACE-672](physical_native_plateau_deficit_7power.md).

**Theorem.** There are constants \(0<C_{\tau,1}\le C_\tau<1\), defined intrinsically in (4) below, with the following properties.
1. For the synchronized family with exactly one differing symbol, \(\mathcal A_N\to4C_{\tau,1}\) and \(\mathcal S_N\to0\).
2. For the independently re-rooted Boolean family with exactly one differing symbol at a witnessing alignment, \(\mathcal A_N=(361/60)N C_{\tau,1}+o(N)\) and \(\mathcal S_N=o(N)\). This does **not** give \(\mathcal S_N=o(1)\).
3. For the single threshold \(K_N=\lceil (\log(2N))^2\rceil\), independent of \(D\), keep the independently re-rooted Boolean family with at most \(K_N\) differing symbols at a witnessing alignment. Its net signed mass is \(O_D(N^{-D})\) for every fixed \(D>0\). Partition it by the sign of the cosine of the exact **classical** level-\(N\) prequantum action difference. The positive and negative halfcircle selections have respective signed masses
\[
   +\frac{361}{60\pi}N C_\tau+o(N),
   \qquad
   -\frac{361}{60\pi}N C_\tau+o(N);
\]
their absolute masses are each \((361/120)N C_\tau+o(N)\). Action-zero boundary values may be assigned to either side without changing these limits. This selector is defined from the geometric action, not the value of the exact quantum coefficient or its trace.

The calculation does not determine the unmarked different-code residual: even in this family the two selected order-\(N\) pieces compensate. The literal canonical normalization is unchanged throughout.

## 1. Modulus law and exact re-rooting

The finite pulse has the representatives
\[
 L^t v_m\equiv \frac{r^tP_s e_2-r^{m-t}P_u e_2}{1-r^m}
 \pmod{\mathbb Z^2},\qquad 0\le t<m.                                             \tag{1}
\]
For \(t\le m/2\) use the stable representation of \(L^t v_\infty\); for \(t>m/2\) compare with \(L^{t-m}v_\infty\) using \(-P_u e_2\), congruent to \(P_s e_2\). The position at the pulse center tends in centered representatives to \(1/\sqrt2-1\); at other dates its centered modulus is at most \(0.122\) for large \(m\). Thus the pulse time can be recovered uniquely from the displacement word. Formula (1) also shows that only a bounded number of centered winding digits can be nonzero: outside a fixed-radius window both adjacent representatives have norm sufficiently small to give no lattice wrap. Those statements concern the actual rational periodic labels, not just the limiting homoclinic point. They are elementary specializations of the pulse Green construction in [uniform signed displacement decay, §4](physical_uniform_signed_winding_entropy_20261204.md#4-explicit-separated-impulses-with-sharper-signed-bounds).

Put \(\phi(x)=\log J^u_F(Hx)\); the forward and inverse product conventions have identical unstable multipliers on closed orbits. The exact coefficient formula in [primitive diagonal phase and modulus, §1 equations (1), (3), (4)](physical_primitive_diagonal_phase_modulus_joint_20261208.md#1-exact-sector-inputs-and-replication-in-integer-dimension), specialized to the original odd \(N\), is
\[
 \beta_{N,m}(x)
 =c_{N,m}e^{-S_m\phi(x)/2} e(NA_m(x))
       \exp\bigl(i h_N S_m b(x)\bigr)
       \bigl(1+O(m/N^2+e^{-cm})\bigr),\quad e(z)=e^{2\pi iz},\quad h_N=(2\pi N)^{-1}.
                                                                                  \tag{2}
\]
Here \(A_m\) includes the winding parity convention, \(b\) is the fixed real continuous subprincipal function, and \(c_{N,m}\) is a common unit scalar. In particular \(|\beta_{N,m}|^2\) is \(e^{-S_m\phi}\) times a uniform \(1+O(N^{-1})\). We also use **exact cyclic equality** \(\beta_{N,m}(Lx)=\beta_{N,m}(x)\), not just an asymptotic consequence of (2). In the [exact moving-fibre proof, opening of §1](physical_sharp_disjoint_half_lag_transfer_2026-12-08.md) the one-step map conjugates the return on the fibre at \(z\) to the return on the fibre at \(Lz\); their traces coincide. The symplectic full finite Fourier inversion gives this equality for the coefficients, including the transverse term. Equivalently, both the product scalar and the transverse cyclic trace are invariant in [the full exact sector formula](physical_micro_logdet_covariance_signed_protected_20261204.md). This exact identity is essential to the arbitrary-power signed bound after independently re-rooting.

Define the homoclinic difference and limiting sharp mismatch count by
\[
 \Delta(x)=\sum_{t\in\mathbb Z}
       [\phi(L^t(x+v_\infty))-\phi(L^t x)],\qquad
 D(x)=\#\{t\in\mathbb Z:\operatorname{label}H(L^t(x+v_\infty))
                        \ne \operatorname{label}H(L^t x)\}.                      \tag{3}
\]
The series is uniformly convergent and Hölder. Indeed, if \(\phi\) is \(\alpha\)-Hölder, the difference between its \(t\)-th summands at base points distance \(\delta\) is bounded by the minimum of \(C r^{\alpha |t|}\) and \(C\lambda^{\alpha |t|}\delta^\alpha\). Split at \(\log(1/\delta)/(2\log\lambda)\) and sum the two geometric series. The same comparison using (1) shows, uniformly on \(G_m\), that \(S_m\phi(x+v_m)-S_m\phi(x)=\Delta(x)+O(mr^{\alpha m/2})\). By (2) the absolute weight of a pair with displacement \(v_m\) is therefore \(e^{-S_m\phi(x)}e^{-\Delta(x)/2}(1+O(N^{-1}+mr^{\alpha m/2}))\). Put
\[
 C_{\tau,1}=\int \mathbf 1_{\{D=1\}} e^{-\Delta/2}\,d\mu,\qquad
 C_\tau=\int e^{-\Delta/2}\,d\mu.                                                 \tag{4}
\]
The density in this formula is the known homoclinic half-density. In particular the finite periodic permutation \(x\mapsto x+v_m\) and the limiting weight comparison give \(\int e^{-\Delta}d\mu=1\), and
\[
 1-C_\tau=\tfrac12\int(1-e^{-\Delta/2})^2\,d\mu .
\]
This is the mechanism of [the geometric half-density formula W9–W12](physical_homoclinic_weights.md#3-the-geometric-mean-is-a-half-density-not-one-gibbs-weight); compare [the homoclinic Radon–Nikodym translation proof](physical_native_all_frequency_uniform_first_response_and_peak_orbit_20261208.md#exact-homoclinic-translation-for-the-native-gibbs-law) and the same \(e_2\)-pulse weight in [one-impulse interblock balance](physical_one_impulse_interblock_balance_20261203.md). The latter Radon–Nikodym proof applies to \(v_\infty\) by using (1). Its Fourier-response conclusion gives \(\widehat\mu(7,0)\ne0\), while \(7/\sqrt2\notin\mathbb Z\); thus this translation does not preserve \(\mu\), proving \(C_\tau<1\). Positivity of \(C_{\tau,1}\) is established in §3. These half-density and normalizing inputs are prior. The new selector here is the original sharp word mark.

## 2. Transfer of sharp discrepancies

The conjugacy is Hölder with a fixed positive exponent; \(\eta=1/4\) suffices here. One can use the small-map estimates of [FM-001 §3.1](fixed_model_symmetry_theorem.md#31-hyperbolicity-and-a-quantitative-conjugacy) directly: nearby bare points stay inside a fixed small separation on a two-sided window of radius comparable to \(\log(1/\delta)/\log 6\). Their physical images stay within a fixed small separation there by the near-identity bound. In the adapted cones any large stable or unstable difference would expand by at least \(5\) toward one window endpoint, so the center separation is at most a constant times \(5^{-\text{radius}}\). This gives an exponent larger than \(1/4\), uniformly with \(\tau\) fixed. Decrease to \(1/4\). By (1), away from the pulse the two physical positions are within \(C r^{\eta\operatorname{dist}(t,m\mathbb Z)}\). A disagreement at date \(t\) then forces the **source** into a strip of that width around one of the cell cuts. This statement remains true for shifted cuts; their \(O(N^{-1})\) displacement need not be added to the width of the moving strip.

The [stability-weighted periodic equidistribution estimate (T)](weighted_periodic_equidistribution.md#1-exact-conclusion-and-dependency-boundary) bounds the source weight of such a strip by \(C(\mathrm{width}+e^{-c' m})\), uniformly in width, center, and date. To obtain the bound without a regularity assumption on the indicator, enlarge it by an exponentially thin smooth buffer: (T) has an exponentially small error for a Hölder norm, so use a fixed fractional part of that exponential gain to pay the buffer's norm. The determinant weight differs relatively exponentially from \(e^{-S_m\phi}\) by W10; its total mass is bounded, and cyclicity of \(S_m\phi\) moves the estimate to date \(t\). The same strip estimate multiplies the pair weight by at most a bounded constant because \(\Delta\) in (3) is uniformly bounded. Thus the absolute weight, per synchronized direction, of **any** mismatching date outside a radius-\(J\) window about the pulse is
\[
 O_\tau(r^{\eta J}+m e^{-c' m}).                                                  \tag{5}
\]
The physical-area analogue is \(O(r^{\eta J})\), so \(D(x)<\infty\) almost everywhere.

For fixed \(J\), the events of interest depend on only finitely many sharp observations. Their boundaries have zero physical area: source boundaries are pullbacks of position circles, and the partner's boundaries are pullbacks by the \(C^1\) homoclinic partner map W8 (or by the absolutely continuous positive translation law yielding (4)). In weighted mean one can approximate each finite-window indicator by a fixed smooth function, using small boundary strips. The approximation by \(v_\infty\) instead of \(v_m\), and the removal of any \(O(N^{-1})\) cut shift in that window, fail only in strips tending to zero; apply (T) after a fixed buffer. It follows by (2), (3), and (T), first for fixed \(J\) and then by (5), that the absolute weight with exactly one discrepancy tends uniformly to \(C_{\tau,1}\). If \(K_N\to\infty\), the absolute weight with at most \(K_N\) discrepancies tends to \(C_\tau\). More quantitatively, taking \(2J+1\le K_N\) makes the absolute cost of throwing out pairs with more than \(K_N\) discrepancies at most the right side of (5). These statements do not estimate individual terms after an arbitrary microscopic phase marking.

## 3. Strictly positive mass of exactly one discrepancy

Take the bare base point \(x_*=(1/8,1/2)\). It has period four, with even position \(1/8\) and odd position \(3/8\). The plus pulse \(v_\infty\) changes the central position to \(1/8+1/\sqrt 2\) modulo one, in a different cell. The two nearest tail positions are \(3/8+r/\sqrt2=0.496320\ldots<1/2\), still in the original cell; the remaining positive tails are at most \(r^2/\sqrt2<0.021\) and stay inside their cells. The inequalities, including a common margin \(>.0036\), follow, for instance, from \(0.70710<1/\sqrt2<0.70711\) by squaring and from \(r=3-4/\sqrt2<0.17160\). The near-identity displacement of \(H\) is much smaller than the margin, so these assertions hold for the two physical bilateral words.

The physical homoclinic partner map \(\Psi=H\circ(x\mapsto x+v_\infty)\circ H^{-1}\) is uniformly Lipschitz by [W8](physical_homoclinic_weights.md#2-the-physical-stationary-conjugacy-and-leaf-intersection-formula). In adapted eigencoordinates let \(U_J\) be a parallelogram of sidelength \(\ell=c\,6^{-J}\) around \(H(x_*)\), with \(c\) fixed sufficiently small. Since \(F^{\pm1}\) are 6-Lipschitz in the adapted norm, the two names have the desired single discrepancy for all \(|t|\le J\) throughout \(U_J\).

For \(t>J\), slice \(U_J\) by straight lines in the bare expanding basis direction; for \(t<-J\), use the bare contracting direction and \(F^{-1}\). The corresponding positive expanding cone is preserved, with expansion between \(5\) and \(6\) in the adapted norm, for this tiny perturbation of the cat; take a narrow cone such as ratio at most \(0.3\). Both basis vectors have nonzero position component, so the lifted image position is strictly monotone on every slice with derivative between \(c_1 5^{|t|}\) and \(C_1 6^{|t|}\). Its position interval crosses at most \(C(6^{|t|}\ell+1)\) periodic cut lines. A disagreement requires the source position to belong to a strip of width \(s_t\le C r^{|t|/4}\). Summing preimage intervals on each monotone slice and then integrating gives the conditional area bound
\[
 \frac{\operatorname{area}\{z\in U_J:\text{discrepancy at }t\}}
      {\operatorname{area}(U_J)}
 \le C s_t[(6/5)^{|t|}+5^{-|t|}/\ell].
\]
The sum for \(|t|>J\) is \(O((6/(5\lambda^{1/4}))^J)=o(1)\), independent of any periodic occupancy of \(U_J\). Thus for a fixed sufficiently large \(J\), a positive subset of this fixed parallelogram has exactly one discrepancy. The strictly positive density in (4) proves \(C_{\tau,1}>0\). The periodic weighted conclusion then follows from §2; the base point itself need not be \(m\)-periodic.

## 4. Phase law with the sharp mark

The geometric action phase for this pulse is given in [W7–W9](physical_homoclinic_weights.md#2-the-physical-stationary-conjugacy-and-leaf-intersection-formula), with the exact winding and parity phases as checked in [the guarded-core phase normalization](physical_dense_guarded_core_20261202.md). Specifically there is a fixed circle map \(B\) in physical coordinates, with lift \(B(q,p)=q+\text{periodic }C^1\text{ function}\) and \(\partial_qB\ge1/2\), such that
\[
 A_m(x+v_m)-A_m(x)
   =B(Hx)+c_m+O(mr^{c m})\pmod1
\]
for a fixed \(c>0\), with \(c_m\) independent of \(x\). The exponential approximation is the centered homoclinic replacement of the actual stationary orbit sum [H1–H4](exact_homoclinic_potential.md#2-exact-homoclinic-decomposition-and-compatibility), after the known bare action term; see also [the physical pulse phase comparison (F7)](physical_native_dense_phase_sharp_information_exponent.md). Multiplying by \(N\) preserves the vanishing error. The subprincipal difference in (2) is also \(o(1)\): for a fixed centered radius \(J\) its core is \(O(J/N)\), and outside the core it is bounded by \(O((m/N)\omega_b(Cr^{\eta J}))\), where \(\omega_b\) is the actual continuous modulus of \(b\). First let \(N\to\infty\), then \(J\to\infty\). The individual long-clock subprincipal factors are not replaced by one.

For fixed \(k\in\mathbb Z\setminus\{0\}\), test the action angle with \(e(kN[A_m(x+v_m)-A_m(x)])\) under the positive pair weight. At a fixed window \(J\), use the fixed smooth approximations to the marked indicator of §2. Equidistribution (T) then applies to their product with the fixed Hölder half-density and \(e(kN B)\): the norm cost is polynomial in \(N\), so the periodic error is exponentially small. In physical area the resulting integral tends to zero by the monotone change \(q\mapsto B(q,p)\) at each \(p\), Fubini, and Riemann–Lebesgue. Send the fixed approximation error to zero and then let \(J\to\infty\) using (5). The zero harmonic tends to \(C_{\tau,1}\) for the exact-one mask, and to \(C_\tau\) for a divergent discrepancy threshold, whose complement in the entire pulse graph has vanishing absolute weight by (5). Thus the marked weighted action angle has a Haar limit with the indicated mass. This is a weak angular limit and asserts **no** \(o(N^{-1})\) rate for the fixed sharp selector. It gives \(o(1)\) signed weight per direction by (2). The positive and negative halfcircles each have half the mass; in units of that total mass their signed integrals are \(\int_{-\pi/2}^{\pi/2}e^{i\theta}d\theta/(2\pi)=1/\pi\) and \(-1/\pi\). Angular boundaries are null, so the halfcircle statements follow from the weak limit. The orientation of the complex phase can be conjugated without changing these real limits.

## 5. Counting, normalization, and the logarithmic signed bound

The pairs excluded as imprimitive or rotations of the same orbit have exponentially small total absolute weight for this polynomial family. Per displacement this follows either from [the primitive and graph excision bounds](physical_uniform_signed_winding_entropy_20261204.md#3-absolute-mass-and-the-graph-complement) or by solving \((L^s-I)x=v\) for nontrivial \(s\); each solution set on \(G_m\) is empty or a coset of \(\operatorname{Fix}(L^{\gcd(s,m)})\), with \(O(\lambda^{m/2})\) points. The uniform pair modulus is \(O(5^{-m})\). Distinct-orbit pairs whose cyclic codes actually coincide can likewise be removed with exponential absolute cost by the exact same-cyclic-code geometric rigidity and positive affinity bound ([TRACE-799](physical_native_exact_seven_code_subtotal.md)). Equivalently for this family one may use the rigidity directly: a different alignment giving a coincident word must be a quarter-vertical displacement for primitive \(m>12\), hence imposes another such coset condition; same alignment is impossible because the pulse has nonzero horizontal coordinate.

For the synchronized family each ordered rooted pair has a unique displacement index \(i\). For the re-rooted one, if two witnesses \((i,s)\) and \((j,s')\) describe the same ordered pair, then
\[
 (L^{s'-s}-I)x=v_{m,j}-L^{s'-s}v_{m,i}.
\]
For \(s=s'\) distinctness of the directions forces \(i=j\). For \(s\ne s'\) the same coset counting just used bounds the duplicate witnesses by \(O(m^4\lambda^{m/2})\) at worst. Their total absolute contribution is exponentially small even after polynomial clock or rooting factors. Hence the Boolean count is asymptotically the witness count, and no multiplicity is assigned to the exact definition. By exact cyclic invariance of the coefficients and the winding-corrected action, each change of pulse date gives the same single-direction sum, and each eligible independent target rooting gives the same coefficient product. The main factors are \(m\) synchronized directions and another \(m\) choices of the target root in the saturated family. Consequently the synchronized normalization gives \(\int t w(t)\,dt=4\), and the independent one gives \(N\int t^2w(t)\,dt+o(N)=(361/60)N+o(N)\). This proves assertions 1 and 2, and the halfcircle constants of assertion 3.

For the **net** logarithmic-threshold assertion, do not infer a rate from the preceding weak angular limit. For each displacement the actual **unmasked** signed product sum is exponentially small by [the single-displacement winding blank theorem, §§4 and 7](physical_logarithmic_blank_winding_suppression_2026-12-04.md): the pulse has bounded winding support, so after the required trimming it retains a zero-winding spell of length \(m-O(\log N)\). For each fixed \(D\), choose \(J=C_D\log N+O(1)\) so large that (5) is \(O_D(N^{-D-2})\) per direction. The single threshold \(K_N=\lceil(\log(2N))^2\rceil\) eventually satisfies \(K_N\ge2J+1\) for every such choice. Then imposing the sharp at-most-\(K_N\) mask deletes only that much **absolute** weight from the unmasked sum. This is a subtraction argument, not an application of the winding theorem to a base-root-dependent mask. After the \(m^2\) possible witnesses, \(O(N)\) clock values, and \(N^{-2}\) normalization the error is \(O_D(N^{-D})\); increase the auxiliary window coefficient \(C_D\) if necessary. The previous exponential exclusions and exact cyclic equality remain valid. No such argument treats the net signed mass of the saturated **exactly-one** selector at order one.

**Finite replay and priority.** The pulse identities, uniqueness of the pulse date, rational checks for the period-four example, and the moments \(4\) and \(361/60\) are exact algebraic controls. The [exact replay](../../computations/verification/replay_native_near_code_and_pulse.py) checks these rational interfaces. The maintained winding-entropy replay already tests finite pulse arithmetic, not the sharp marking limit. The analytic ingredients here are the published fixed-map orbit expansion, homoclinic phase and half-density, the norm-uniform Gibbs periodic estimate, exact cyclic Fourier identity, and the old unmasked winding-blank bound. Neither a finite arithmetic check nor phase halfcircle selection establishes an unrestricted signed comparison. This result identifies compensation inside an explicit different-code family, leaving all other different-code pairs and the full form factor unresolved.
