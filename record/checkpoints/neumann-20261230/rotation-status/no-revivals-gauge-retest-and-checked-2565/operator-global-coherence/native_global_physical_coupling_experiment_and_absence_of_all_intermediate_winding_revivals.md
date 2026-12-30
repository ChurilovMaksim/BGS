# The full physical coupling interval is one warped coherent Gaussian mode: deterministic dephasing with no intermediate winding revivals

Use the genuine unheated winding output of the physical one-step map \(U_t=e^{iNtA}M\), on **all** bare roots \(G_m=\operatorname{Fix}(S^m)\); \(N=41^n\), \(5N/4\le m\le7N/4\), \(I=[-2\cdot10^{-80},2\cdot10^{-80}]\). Write \(b_t=\beta_t/\|\beta_t\|\), \(C_N(t,s)=\langle b_t,b_s\rangle\) with the actual common lift and phase convention of 2956bdc0. In particular \(t=10^{-80}\) is the original physical strength at every level. Define
\[
 k=N|s-t|,\qquad \Theta_N(t)=N\sqrt m\int_0^t\sqrt{g_{N,a}(0)}\,da,\qquad
 v_u=e^{-u^2/2}\bigoplus_{j\ge0}(iu)^j e_j/\sqrt{j!},
\]
where \(g\) is the genuine common-kick regular-cover covariance in 2956bdc0 (5),(6), not a bare-map replacement.

**Theorem.** Uniformly on the entire *fixed* parameter square \(I^2\),
\[
 \left|C_N(t,s)-e^{-(\Theta_N(t)-\Theta_N(s))^2/2}\right|=O(m^{-1/2}).       \tag{1}
\]
For every fixed \(\epsilon>0\), uniformly whenever \(k\ge\epsilon\),
\[
                 |C_N(t,s)|\le C_\epsilon e^{-c_\epsilon m^{1/4}}.            \tag{2}
\]
Consequently the modulus tends to zero **if and only if** \(mN^2(s-t)^2\to\infty\), and tends to one **if and only if** \(mN^2(s-t)^2\to0\), for arbitrary moving strength pairs. There is no exceptional intermediate resonant subsequence. The assertions concern the actual two-strength complex winding output, without any average over the two maps, over a time window or over a boundary twist chosen post hoc.

Moreover the two **entire** experiments \(\{b_t:t\in I\}\) and \(\{v_{\Theta_N(t)}:t\in I\}\) simulate one another by common, parameter-independent channels with uniform trace distance \(O(m^{-1/6})\). The warped Gaussian interval has length comparable to \(N\sqrt m\,|I|\), diverging, not a local fixed-width alternative around a known centre. This is about what can be learned by arbitrary quantum measurements of the genuine full winding data, not a construction inside a fixed-twist eigenspectrum, an efficient physical implementation, a mean over different couplings in a single map, or the unmarked BGS pin.

## 1. Near-diagonal graph and far positive-measurement bounds

The common physical conjugation estimate 2956bdc0 (3) is a convergent rising-factorial bound also for complex \(a\) in a fixed disk containing \(I\) in its interior. Vacuum annihilation on each side persists by the same commutator series there, and its nuclear bound \(10^{10}|a|\) proves a uniform strict contraction on the complementary block throughout a slightly smaller fixed disk. Thus (6) there converges holomorphically with bounded norm there and Cauchy gives \(\sup_{a\in I}|\partial_a g_{N,a}(0)|\le C\) independently of \(N\). On the real interval \(.410<g_{N,a}(0)<.416\). In the time-independent two-shore graph (4),(5) of that paper the same date factor appears \(m\) times, its first derivative at zero vanishes, and its second derivative is exactly \(-g_{N,t}(0)\) in the difference strength. Its Taylor remainder is bounded by \(Ck^3\) for \(k\) in a fixed small disk, by the uniform holomorphic bounds there. Dividing by the two actual root-vector norms only changes the complementary exponential remainder. In particular in the original **complex** gauge, with either ordering of the two states,
\[
 C_N(t,s)=\exp\{-m g_{N,t}(0)k^2/2+m O(k^3)+O(e^{-cm})\}.
\]
Shrink \(k_*>0\) so the cubic is bounded by \(.1 k^2\). For \(k\le k_*\), writing \(d=|\Theta_N(t)-\Theta_N(s)|\asymp\sqrt m\, k\), the fundamental theorem of calculus and the derivative bound give \(d^2=m k^2(g_{N,t}(0)+O(|t-s|))\). Comparing exponents by integration along their segment, whose real part stays \(\le-cmk^2+O(e^{-cm})\), yields
\[
 |C_N(t,s)-e^{-d^2/2}|\le C m^{-1/2}(1+d^3)e^{-c d^2}+C e^{-cm}.          \tag{3}
\]
There is no loss from replacing \(m k^3\) alone by an order-one bound in an extensive exponent.

At the other extreme the modulus is bounded by the affinity of the two actual root probabilities. By b62c4526 (1),(2) this is \(\le C\exp[-c m(s-t)^2]\). Since \(N\asymp m\), this proves (2) when \(k\ge m^{5/8}\). The missing range is \(\epsilon\le k\le m^{5/8}\), where neither this positive bound nor the local analytic Taylor disk suffices.

## 2. A uniformly regular, nonconstant *divided* stationary action at common physical root labels

Put \(S=((3,4),(2,3))\), \(\Lambda=3+2\sqrt2\), \(H=\log\Lambda\). For the changing coupling \(a\in I\) use the ordinary plane symbol of 2956bdc0, including the half-period shift of its hopping term. Let \(R_a(x,y)=S_0(a,x,y)-S_0(0,x,y)\) be the actual generating-edge correction, \(Y(z)=(q,3q+4p)\). With the bounded stationary correction \(u_a\) write \(w_a(z)=(u_a(z),u_a(Sz))\). The exact finite action at every \(z\in G_m\) is \(Q_m(z)+S_m V_a(z)\), with \(Q_m\) and its odd-lattice deck sign independent of \(a\), and \(S_m f(z)=\sum_{j=0}^{m-1}f(S^jz)\). Specifically, *exact_homoclinic_potential.md* (H1),(H2) is the critical value of
\[
 \sum_j R_a(Y(S^jz)+(w_j,w_{j+1}))
       -\tfrac12\langle w,(6I-P-P^*)w/4\rangle
\]
at the periodic vector \(w_j=u_a(S^jz)\). \(P\) is the cyclic shift. Even at \(m=1,2\) it retains the repeated neighbors. Each true finite critical point is differentiable in \(a\): the unperturbed negative Hessian is \(\ge I\) and the edge Hessian deviation is \(O(|a|\,10^{10}+10^{50}a^2)\), bounded in operator norm uniformly in \(m\) by its common banded row sums. The branch is the unique small stationary solution. Its derivative terms disappear by stationarity at that coupling, including the actual deck contributions already in \(Q_m\). Integration in the *physical* parameter gives the exact closed-orbit identity
\[
 S_m(V_t-V_s)(z)=(t-s)\,S_m W_{t,s}(z),\qquad
 W_{t,s}(z)=\int_0^1 (\partial_a R_a)(Y(z)+w_a(z))\,du,\quad a=s+u(t-s).
                                                                            \tag{4}
\]
This need **not** identify \(W_{t,s}\) pointwise with the divided difference of a chosen conjugacy potential. There is no \(C^1\) differentiation of a varying spatial conjugacy. The same integer gluing as (H1) makes the integrand a genuine real torus function.

Here is why its high spatial regularity and its two genuine periodic witnesses are uniform at arbitrarily close strengths, including unequal signs. The sufficient bounds in H1,H6,H7 are bounds on the **absolute** source norms of the real edge and its spatial derivatives. Section 4 of *four_branch_parametrix.md* proves \(\|\partial_a^2 S_0(a)\|_{C^2}<10^{50}\) for the whole interval \(|a|\le10^{-20}\), not only the integrated remainder at one endpoint. Therefore
\[
 \| \partial_a R_a-f\|_{C^2}\le10^{50}|a|,\qquad
 f(x,y)=g(x,(y-3x)/4)/(2\pi)
\]
with \(\|f\|_{C^2}<10^{10}\). The weighted stationary resolvent preceding H7 uses \(\eta\le2\cdot10^{10}|a|\), \(\|w_a\|_\infty\le4\cdot10^{10}|a|\) and \([w_a]_{C^\alpha}\le2\cdot10^{20}|a|\), \(\alpha=\log(5.8)/\log\Lambda>.98\). Its proof sums the inverse cyclic/line Hessian majorants with the fixed weight \(5.8<\Lambda\); halving, doubling or changing the sign of the physical time in this interval merely changes the input absolute \(\eta\), nowhere invalidating the strict margin. More explicitly the spatial comparison is the same geometric Green convolution with decay faster than \(5.8^{-|\ell|}\) applied to a capped source difference \(\eta\min(1,C\Lambda^{|\ell|}|z-z'|)\); the small Hessian correction is absorbed in its weighted resolvent. Taking a slightly lower exponent .98 makes the sum \(\sum 5.8^{-|\ell|}\Lambda^{.98|\ell|}\) finite. Parameter continuity in the sup norm follows by the same uniform contraction at changing source. These arguments apply also to the bounded line solution whose restriction is the cyclic one by uniqueness.

Thus the \(W_{t,s}\)'s are uniformly bounded in \(C^{.98}\), and \(\|W_{t,s}-g/(2\pi)\|_\infty<.001\) by the displayed derivative and displacement bounds. The two fixed points \(z_0=(0,0)\), \(z_1=(1/2,0)\) of the bare \(S\) have ordinary \(g\)-values \(0.9,-1.1\) (both hopping amplitudes vanish there). Their \(W\)-values are separated by \(>.30\). The family has compact closure in \(C^{.95}\) and **every member of its closure** has this periodic noncoboundary witness. No lower bound is inferred from \(O(t^2+s^2)/|s-t|\), which would be invalid.

## 3. The actual relative Gibbs phase, with the subprincipal roof kept inside it

The per-root formula under Physical inputs in *physical_dense_guarded_core_20261202.md* identifies the actual odd sector, not a classical substitute:
\[
 \beta_a(z)=\zeta_{N,m,a}\, e\big(N[Q_m(z)+S_mV_a(z)]\big)
           \exp\big(S_mp_{h,a}(z)/2+iS_m\theta_{h,a}(z)\big)(1+O(e^{-cm})),
 \quad h=(2\pi N)^{-1},\quad e(x)=e^{2\pi i x}.
\]
Here \(\zeta\) is independent of \(z\) and of modulus one. The cited proof checks the actual sector-specific odd sign (its bare \(Q_m\)), reverse traversal and stationary-action gluing, not just periodic phase differences. The tiny fixed compact \(a\)-range is legitimate by the uniform exact-amplitude/odd-sector/Gaussian graph bounds quantified in b62c4526 §1. The source's straight-contour base derivative and \(.172\sqrt6<1\) graph Hölder estimate remain uniform there. Bare pullback preserves a fixed positive exponent: the position correction above is \(C^{.98}\) and the momentum of the true edge is a smooth generating-edge derivative of the neighboring corrected positions, with uniform gluing. Consequently \(p_{h,a},\theta_{h,a}\) have uniformly bounded norm in a common \(C^\beta,\ \beta>0\). In their genuine graph gauge \(\|\theta_{h,a}\|_\infty=O(1/N)\), \(\|p_{h,a}-p_{0,a}\|_\infty=O(N^{-2})\); \(S_m p_{0,a}=-S_m\phi_a\) on the same closed orbit, where \(\|\phi_a-H\|_\infty\le3\cdot10^{10}|a|\) in the separate adapted unstable eigenvector gauge. There is no need to identify the two gauges term by term.

Set \(\varphi=(p_{h,t}+p_{h,s})/2\), \(\psi=\theta_{h,t}-\theta_{h,s}\), and \(\sigma=\operatorname{sign}(t-s)\). The positive mixed periodic probability \(\nu_{\varphi,m}\) on \(G_m\) is proportional to \(e^{S_m\varphi}\). Multiplying the *genuine* two root formulas at the same \(z\), then using (4), gives
\[
 |C_N(t,s)|\le(1+Ce^{-cm})\,
  \big(\,|\nu_{\varphi,m} [\exp(iS_m(2\pi\sigma kW_{t,s}+\psi))]|+Ce^{-cm}\,\big).  \tag{5}
\]
Indeed the positive approximate normalization ratio equals the exact two-law affinity times \(1+O(e^{-cm})\), with the latter affinity \(\le1\). This removes the common scalar phases for this **modulus estimate only**. Dropping \(p_{h,a}-p_{0,a}\) or the phase \(\psi\) before the cancellation would introduce an uncontrolled polynomial error relative to (2).

## 4. A deterministic polynomial-frequency trace bound for all the moving divided roofs

We give the adaptation because the native single-map phase-pressure/shifted-harmonic result (including TRACE1962) does not on its own apply to the simultaneous genuine sectors of two different maps. Everything in this step acts over the *bare linear torus* \(S\); \(k\) is real and need not be an integer. The two angle connections cancel at the common root before (4), leaving one globally real roof.

For each \(W\) in the preceding compact closure let the stable holonomy from \(x\) to \(y\) be \(\sum_{j\ge0}(W(S^j x)-W(S^j y))\) and its unstable holonomy \(\sum_{j<0}(W(S^j y)-W(S^j x))\). Both are continuous, including in \(W\), on bounded plaques by uniform geometric convergence. Their oriented sum \(\Delta_W\) around an interior axis rectangle in stable/unstable coordinates cannot vanish on **all** such rectangles inside the fixed straight Markov partition. Otherwise subdivide any plane rectangle along all intersecting lifted partition lines (locally finite) and sum; continuity and opposite-side cancellation imply zero holonomy on every plane rectangle. Integration along the two coordinate directions gives a primitive \(h\) with \(h(Sx)-h(x)=W(x)+c\), by the shift identity of the two leg sums. Each deck drift \(h(x+n)-h(x)\) is a constant additive functional of \(n\), invariant under \(S\). Since \(S-I\) is invertible, it vanishes. The primitive would descend and the two fixed-point values of \(W\) would agree, contrary to §2. This is the rectangle argument of *native_true_w6_polynomial_radial_resolution.md* §1, here with a uniform moving-roof witness. By compactness finitely many strictly interior such rectangles suffice with at least one absolute loop value bounded below by \(c_*>0\) for each roof. Keep the two pasts \(A,B\) and one future \(y\) in small open neighborhoods of their selected values. Varying the remaining future \(x\) along the unstable arc from \(y\) to an endpoint in the same Markov state continuously ranges from zero to a value of modulus at least \(c_*/2\). This persists on those neighborhoods and for the selected family neighborhoods of \(W\), by continuity. Coding endpoints do not remove the corresponding real interval: compatible codes in that central rectangle can be spliced by the Markov bracket property.

For this varying physical future coordinate, the loop obeys a uniform \(.47\)-Hölder bound. Indeed for forward time \(j\) each difference of two stable partners is \(O(\Lambda^{-.95j})\), and varying the unstable coordinate a distance \(r\) changes that difference by \(O((\Lambda^j r)^{.95})\) since all plaques here are straight. Summing the minimum, splitting at \(\Lambda^j\asymp r^{-1/2}\), gives \(O(r^{.95/2})\); negative-time varying unstable legs sum to \(O(r^{.95})\). For the actual additional unscaled roof \(\psi\), its loop has absolute value \(O((1+\log N)/N)=o(1)\), by summing \(C\min(N^{-1},\Lambda^{-\beta |j|})\) on each leg. This uniform bound on the **loop** does not discard an \(O(m/N)\) periodic phase from (5).

Here are the real Gibbs mass and finite history details. Use the fixed mixing rectangular code for \(S\), its normalized one-sided Gibbs transfer \(T_0\) for \(\varphi\), and stationary future law \(\mu\), with pressure subtracted. One-sided cohomology decreases a fixed Hölder exponent by a fixed factor only. The real potentials have uniform Hölder norm and precompactness in a weaker positive exponent. There the Perron normalization, positive branch lower bound, real spectral gap and bounded distortion are uniform, by the finite-code Perron estimates and compactness (as in the physical dense guarded and Planck radial sources). For an admissible \(n\)-future cylinder \(E\) the Gibbs cylinder formula gives
\[
             \mu(E)\ge C^{-1}\exp[-n(\omega+C/N^2)]\,\mu_{\rm Haar}(E), \qquad
             \omega\le 12\cdot10^{10}\max(|t|,|s|).                        \tag{6}
\]
To see this in the actual graph gauge, compare the two pressures by periodic sums: \(\varphi\) and \(-(\phi_t+\phi_s)/2\) differ on every closed \(n\)-orbit by \(O(n/N^2)\), and the latter is uniformly \(\omega/2\)-close to \(-H\). To compare the \(n\)-prefix exponents, close any \(n\)-word by a bounded bridge, apply the same cyclic comparison, then delete the bounded bridge and change the point within the cylinder by bounded distortion. The costs outside \(n(\omega+C/N^2)\) are bounded independent of \(n,N\). This proves (6) without choosing a differentiable parameter coboundary. The last measure is the code of genuine area for the bare linear system (uniform comparable smooth plaque densities). In a fixed selected plaque the normalized \(\mu\)-mass of an interval of radius \(r\) is at least \(c r^{1.01}\) for \(r\) bounded below by any prescribed inverse power of \(N\). Choose \(n=\lceil\log(C/r)/\log\Lambda\rceil\) so each future cylinder has unstable length at most \(r/4\); fully included cylinders cover at least the middle half, with area mass \(\gtrsim r\). Sum (6), using \(\omega/\log\Lambda<.01\) with room to spare. Inward one-sided intervals at outer endpoints work equally well.

For sufficiently large \(k\), on the image interval of a chosen rectangle there are \(\gtrsim k\) levels at which \(2\pi\sigma k\Delta_W\) equals \(\pi\bmod 2\pi\), separated by \(1/k\) in the real \(\Delta_W\)-coordinate. Around one preimage of each take an unstable interval of radius \(c k^{-1/.47}\). The intervals lie in disjoint narrow *real* phase strips by the uniform Hölder bound, and their phases are near \(-1\) even after including \(\Delta_\psi\). For \(\epsilon\le k\le k_0\), use instead an interval of fixed positive length in physical input, with \(|e^{2\pi i\sigma k\Delta_W}-1|>\delta_{\epsilon,k_0}>0\): the image contains an interval with one endpoint zero and length \(c_*/2\), and the maximum distance from one on it is bounded below uniformly in that compact nonzero frequency range. The uniform modulus then thickens a chosen point. The additional \(\psi\) loop is \(o(1)\) there too. Sample \(A,B\) from independent reference pasts based at one future in the common state and \(x,y\) from independent \(\mu\)-futures of that state. The original three finite-depth open neighborhoods have uniformly positive Gibbs mass. By (6), integrating the fourth conditional interval union shows a probability of four-phase conflict at least
\[
                 c_\epsilon(1+k)^{1-1.01/.47}.                              \tag{7}
\]
No iid hypothesis about dates of a true orbit is imposed; this fourfold product is only the test of contraction of the transfer on branches.

For clarity spell out the two uses of a logarithmic depth. If \(T=T_0(e^{i(2\pi\sigma k W+\psi)^+}\cdot)\) is the true one-sided twisted operator (superscript future cohomology), then pairing identically labelled prehistories gives for some fixed \(0<\vartheta<1\)
\[
 \|T^j u\|_\infty\le\|u\|_\infty,\qquad
 |T^j u|_\vartheta\le C(1+k)\|u\|_\infty+\vartheta^j |u|_\vartheta .
\]
Use norm \(\max(\|u\|_\infty,|u|_\vartheta/[A(1+k)])\), \(A>4C\). Choose \(n=\lceil C_\epsilon\log(2+k)\rceil\) large enough for both the actual truncated four-phase and common-history input errors to be much smaller than the fixed angular conflict in (7). Indeed the stable future cohomology telescopes on the rectangle and the backward tail of the four future sums is \(O((1+k)\vartheta^n)\); the paired input values at \(A_nx,A_ny\) and at \(B_nx,B_ny\) differ by at most \(A(1+k)\vartheta^n\). For an arbitrary unit-ball input, at a future \(z\) let \(e_z\) be the unit direction of its output \(T^n u(z)\), chosen arbitrarily if zero. The true branch random phased input \(V\) obeys \(\mathbb E_z|V-e_z|^2\le2(1-|T^n u(z)|)\). By bounded distortion its history law is uniformly comparable to the chosen reference history for either test future in the state. If none of the four phased inputs differs appreciably from its own \(e_z\), all are nearly unit and their fourfold phase product is near one, since the four output directions cancel. The two pairs of nearly equal same-history inputs also have near-unit paired phase. This excludes the four-phase conflict of (7). Markov's inequality and the union bound therefore show
\[
        \int (1-|T^n u|)\,d\mu\ \ge c_\epsilon(1+k)^{-(1.01/.47-1)} .
\]
Real mixing of \(T_0\) applied to \(|T^n u|\), whose Hölder seminorm is \(O(1+k)\), costs another \(C_\epsilon\log(2+k)\) steps to transfer half that deficit to supremum norm, using \(|T^j v|\le T_0^j |v|\). The displayed seminorm inequality puts the scaled seminorm of the total block below \(1/2\). Iterate these uniform norm blocks; the strict inequality \(1.01/.47-1<6/5\) absorbs the logarithmic block lengths, giving
\[
                         \|T^m\|_{(k)}\le C_\epsilon e^{-c_\epsilon m/(1+k)^{6/5}}. \tag{8}
\]
This derivation uses absolute lower bounds on *genuine* Gibbs interval masses, not just absence of an exact lattice resonance.

To pass to the true normalized periodic sum in (5), take one test future per allowed prefix of length \(v=\lfloor\delta m/(1+k)^{6/5}\rfloor\) in the geometric trace-cylinder argument of the radial and Planck companions. In its diagonal sum of \(T^m{\bf1}_{[w]}\) evaluated at the representative, each admissible closed word appears once, with distortion \(O((1+k)\vartheta^{v})\) in its exponent: the closed future and representative have the same \(v\)-prefix, and their paired length-\(m\) prehistory has successively increasing common prefix lengths. The resulting absolute sum error relative to the real positive partition is \(O((1+k)\vartheta^{v})\) by bounded distortion and the uniform real Gibbs partition bound. The diagonal sum itself costs at most \(C^v\vartheta^{-v}\|T^m\|_{(k)}\). Choose fixed \(\delta>0\) sufficiently small; (8) then beats this cost. The positive real normalized periodic partition is bounded above and below uniformly, e.g. by the same trace-cylinder proof using its simple real gap. Boundary multiply coded orbits have an exponentially small fraction by the uniform real near-\(-H\) comparison and the fixed bare Markov boundary count (closing works in both codes). For \(k\le m^{5/8}\), \(m/(1+k)^{6/5}\gtrsim m^{1/4}\) swallows the frequency factor in the distortion bound as well. This proves \(|\nu_{\varphi,m}e^{iS_m(2\pi\sigma kW+\psi)}|\le C_\epsilon e^{-c_\epsilon m^{1/4}}\). Together with (5) and §1 this proves (2). For (1) use (3) below \(k_*\), (2) above, where the model kernel is itself exponentially small. Both equivalences follow by separating bounded subsequences of \(\sqrt m\,k\) from divergent ones and from zero, using uniform ellipticity of the warp.

## 5. One parameter-independent operational comparison on a growing interval

Absolute entrywise Gram convergence alone on a polynomially growing net would not suffice. Use the decaying difference (3) and global deterministic (2). Place an equally spaced net in the warped coordinate interval with spacing between \(h/2\) and \(h=m^{-1/6}\), including both endpoints (if the interval is shorter take its two endpoints). Its cardinality is \(O(1+N\sqrt m/h)\). For its columns the actual and model complex Gram matrices \(\Gamma,\Gamma'\) satisfy
\[
 \|\Gamma-\Gamma'\|_{\mathrm{op}}\le C\big[m^{-1/2}/h+
                (1+N\sqrt m/h)e^{-c m^{1/4}}\big]=O(m^{-1/3}).             \tag{9}
\]
Indeed Schur sum by rows and columns: on the local region sum \((1+d^3)e^{-c d^2}\) on the equally spaced grid, costing \(O(1/h)\), and on the rest use (2) with fixed \(k_*\), plus exponential model decay. No smallest-Gram-eigenvalue bound is needed. By the integral formula for the positive square root, comparing integrands \(A(A+t)^{-1}\) and \(B(B+t)^{-1}\) in operator norm by \(\min(2,\|A-B\|/t)\) and integrating \(t^{-1/2}dt/\pi\) gives \(\|\Gamma^{1/2}-{\Gamma'}^{1/2}\|\le C\|\Gamma-\Gamma'\|^{1/2}\), independently of grid dimension. Polar decomposition identifies each family's net vectors isometrically with the columns of the appropriate square root (transpose both Grams if using the opposite inner-product convention); extend into one common larger Hilbert space, allowing different unused summands. Corresponding embedded columns then differ by \(O(m^{-1/6})\) in Hilbert norm. For any parameter its closest net point differs by at most \(O(h)\) in model norm, and \(O(h+m^{-1/4})\) in actual norm by (3) and \(2-2\operatorname{Re}C_N\). These comparisons use the same common gauge; no parameter-dependent phase alignment or coarse localization measurement on an extra copy occurs. Finally embed, compress onto the other isometry's range, apply its inverse and put the lost trace in one fixed state. This is CPTP in either direction and contracts trace distance. The pure-state trace distance is bounded by Hilbert distance, proving the claimed uniform single-mode comparison.

**Direct inputs and boundary.** 2956bdc0 (exact mixed word identity, physically corrected ordinary gauge and local graph); b62c4526 (true varying-coupling interval, pressure and affinity); *exact_homoclinic_potential.md* H1,H2,H6,H7; *four_branch_parametrix.md* §4; *physical_dense_guarded_core_20261202.md* Physical inputs and its exact-sector dependencies; *native_true_w6_polynomial_radial_resolution.md* and *native_true_w6_planck_radial_joint_winding_haar.md* (rectangular cohomology, true four histories and trace cylinders); *native_true_w6_all_polynomial_intensity_measurements.md* §3 (many future strips and Gibbs-to-area comparison). Prior same-map harmonic statements are not used as assertions of a different-map Gram law. The proof does not identify a fixed-twist signed trace, sum over all independent pairs of labels, or the unmarked Sine law.
