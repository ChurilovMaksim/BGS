# Fixed microscopic circular heat is a static external-source Gaussian ensemble, with explicit microscopic slack

Scope: deterministic unitary spectra, including literal fixed BGS all odd N. This is a new candidate exact-scale comparison, not a proof of native universality or of any linear-clock cancellation. No repo edits.

Let normalized group Brownian time t=4π²s/N, 0≤s≤S fixed. Let G_N be centered Hermitian GUE with diagonal real variance 1/N and offdiagonal complex variance E|G_ij|²=1/N. For uniform root α in radians independent of all randomness, write eigenangles θ_j of deterministic U, and set

    D_α=diag_j 2 tan((θ_j−α)/2), H=√t G_N.

For Lebesgue-a.e. α every entry of D_α is finite. The unfolded static spectrum is (N/2π)spec(D_α+H). The unfolded circular heat spectrum of B_t U at the same α is the periodic set of unfolded arguments. For each fixed compact window [-L,L], there exists a coupling and microscopic endpoint slack ε_N=C_{L,S}/√N such that their counts on every subinterval of [-L,L] satisfy mutual interval-enlargement/contraction inequalities on an event of probability 1−Ce^{-cN}. The event for any one s is uniform in s and independent of α. In particular root-averaged smooth compact nonnegative Laplace functions differ by O_{f,S}(N^{-1/2}); the same holds after an arbitrary independent time mixture supported in [0,S]. Fixed compact count pth-power UI, p>0, is equivalent for the two families. These claims concern distributions of the respective random spectra; no claim about matching eigenvectors of the original U is needed.

## 1. Small-time radial coupling

For distinct ordered initial values within a small chart, synchronously couple the real-coordinate radial Brownian motions x,y with identical 1/√N scalar Brownian drivers:

 dx_i=dβ_i/√N +(1/(2N))∑_{j≠i}cot((x_i−x_j)/2) dt,
 dy_i=dβ_i/√N +(1/N)∑_{j≠i}1/(y_i−y_j) dt.

The first process is the ordered circular Dyson flow on arc lifts until chart exit, second the Hermitian Dyson flow. Both are noncolliding from distinct starts, with strong solutions on the ordered chambers (standard radial unitary/Hermitian Brownian facts). Start both from δ-distinct positions tending to zero. On |x_i|<1, (1/2)cot(r/2)=1/r+O(|r|) uniformly |r|<2. The difference x−y is absolutely continuous on compact noncollision subintervals. At an index i attaining the maximum difference, x_i−x_j ≥ y_i−y_j for all j. Both differences are of the same sign by ordered noncollision; f(r)=1/r is decreasing on either sign interval. Thus the rational drift difference is nonpositive at this index. The minimum index has the reverse inequality. The maximum absolute difference d(t) is absolutely continuous with a.e. derivative bounded above by C max_i|x_i|≤C(max_i|y_i|+d(t)). This uses max derivative inequality even if the maximizer switches. Therefore before chart exit

 d(t) ≤ C e^{Ct} ∫_0^t max_i |y_i(u)| du.

For matrix Hermitian Brownian Y(u) from zero, at any fixed deterministic unit vector v, v*Y(u)v is real Brownian of variance u/N. An ε-net of fixed radius 1/4 of the complex sphere can be chosen with at most 9^{2N} points. For Hermitian A, ||A||≤2 max_{net}|v*Av|. The Gaussian reflection principle and union bound show

 P(sup_{u≤T}||Y(u)||>K√T)≤4·9^{2N} exp(−K²N/8)≤Ce^{-cN}

for absolute K large enough. A distinct diagonal start Y(0) of norm δ adds δ. Take T=4π² S/N; then Gronwall gives max_i|x_i−y_i|≤C_S N^{-3/2}+Cδ/N, and max_i|x_i|<1 for all u≤T for all large N. Therefore the chart stop never occurs on this event. At any fixed N,T and time t, let initial δ→0. By Feller continuity of matrix Brownian at their respective initial matrices and continuity of ordered eigenvalue coordinates in the small chart, a weak limit of paired laws yields the same endpoint bound, allowing an arbitrarily small extra constant to close threshold inequalities. More explicitly one may take the circular principal-angle ordering on all spectra; its possible discontinuity lies at −1, which has zero mass at t>0 by smooth group heat density, and t=0 is trivial. On the good event the lifts coincide with the principal angles. Thus starting both at the degenerate identity/zero causes no singular initial-value assumption.

At any fixed t, the circular Brownian marginal B_t from identity and the Hermitian Gaussian marginal H from zero are conjugation invariant; conditional on ordered spectral values their orbit distributions are Haar conjugates. Choose a common independent Haar basis for the paired spectral arrays. Their resulting marginal matrix laws are the desired ones and

 ||B_t−exp(iH)||≤max_i|x_i−y_i|≤C_S N^{-3/2}

outside exponentially small probability. Also ||H||≤C_S N^{-1/2} there. This is an existence coupling for each t, not a pathwise coupling of whole matrices across t. Measurable time mixtures may be handled by the uniform-in-t comparison of expectations; the pointwise couplings need not be simultaneously put on one path. For pth-count UI under mixtures, use the same uniform conditional tail inequalities and then integrate over time.

## 2. Cayley and exact Hermitian equation

Set Q=(I+iH/2)(I−iH/2)^{-1}; scalar Taylor on the good event gives ||Q−exp(iH)||≤C||H||³=O_S(N^{-3/2}). Therefore ||B_tU−QU||≤C_S N^{-3/2}. Two unitary matrices with small operator-norm difference admit cyclically ordered eigenangle matching with max displacement ≤2 arcsin(||B_tU−QU||/2): take a continuous unitary path obtained through the principal logarithm of their relative unitary, and bound eigenangle velocities by the generator norm (local Hermitian log charts, including multiplicities). All periodic unfolded counts therefore squeeze with slack C_S/√N simultaneously at every root α.

Fix α not at an antipodal eigenangle of U, C=e^{-iα}U, and W_φ=e^{iφ}Q^*. For |φ|≤2π(L+1)/N and large N on the good event W_φ+I is invertible. Eigenvalue e^{iφ} of QC is equivalent to Cy=W_φ y. For any unitary V not having −1, set A(V)=i(I−V)(I+V)^{-1}=2i(I+V)^{-1}−iI. This is selfadjoint. The vector v=(I+C)y=(I+W_φ)y gives an isomorphism of the eigenspace with the kernel of A(C)−A(W_φ); conversely a vector in this kernel has (I+C)^−1v=(I+W_φ)^−1v. Thus multiplicities are exactly preserved. In the eigenbasis of C, 2A(C)=D_α; in the spectral calculus of H,

  A(W_φ)=tan(φ/2−arctan(H/2)).

Conjugating H into the eigenbasis of C does not change its isotropic Gaussian law, and no dependence on α is added since α is independent of the coupled increments and C's eigenbasis can be chosen once for U. Taylor gives uniformly for the local φ corridor

  ||2A(W_φ)−(φI−H)||≤C_S,L N^{-3/2}.

In addition d/dφ (2A(W_φ))=sec²(φ/2−arctan(H/2))≥ I exactly. Define F(φ)=D_α−2A(W_φ). Its eigenvalues in ordered order decrease at speed at least 1 in the difference-quotient sense by Loewner ordering. By Weyl minmax, each eigenvalue differs from λ_j(D_α+H)−φ by at most physical slack δ_N=C_S,L N^{-3/2}. Hence each λ_j(D_α+H) in the interior corridor has a unique crossing bracketed by λ_j±δ_N, and any crossing has corresponding λ_j within δ_N. Coincident crossings are counted with their kernel multiplicity. There is no global counting error caused by the tangent poles because the fixed C's Cayley inverse is well defined for almost all α; W_φ stays near I throughout the whole corridor. The matching proof holds no matter how large some entries of D_α become. This proves the claimed static endpoint slack after multiplying by N/(2π).

## 3. Weak tests and UI without spectral regularity

On the good event, both matchings imply the mutual interval squeezes between the heat and static local configurations with vanishing slack ε_N, and match their particles locally. For any fixed nonnegative smooth compact f with support strictly inside the chosen corridor, the difference between exp(−sum f) in the two spectra is bounded by Lip(f) ε_N times a heat count on the enlarged fixed support. Include only heat particles paired to a static particle where f can be nonzero; the local matching justifies this without a bound on global count. Integrate over α: conditional on every heat matrix the expected count in any fixed unfolded interval equals length, exactly, multiplicities included, so the bound is O(ε_N). Exceptional event costs at most Ce^{-cN}. This also proves mutual convergence for vectors of counts in fixed windows (continuity boundaries controlled by heat first intensity), and therefore weak limit equivalence by Laplace determining probes. The static process is not asserted stationary at finite N.

For fixed p>0, any count X or Y is ≤N on a fixed corridor for large N. On the good event X_I≤Y_{I^+} and Y_I≤X_{I^+}, where I^+ is a fixed slightly enlarged interval, so E[X_I^p 1_{X_I≥M}] ≤ E[Y_{I^+}^p 1_{Y_{I^+}≥M}]+N^p Ce^{-cN}, and vice versa. Thus UI of all fixed compact pth counts transfers both ways; finite initial N discarded harmlessly. For a time mixture bounded in [0,S] all constants uniform and the same bounds integrate. In particular the retrospective theorem's heated weak Sine₂ and fourth-count UI hypotheses can be established equivalently in the static model, without the operator Brownian path or circular nonlinear drift. At s=0 the same comparison is just local tangent approximation.

## 4. Native limitation and available analysis

For the specific literal fixed map, the source D_α is its actual eigenangle tangent list at the same common uniform origin, not a fresh source or classical density. Conditional on α, the ensemble D_α+√t G_N is exactly the additive external-source GUE; repeated angles present no problem (confluent limit). The classical external-source determinantal formulas are prior art, e.g. E. Brézin and S. Hikami, *Level spacing of random matrices in an external source*, Phys. Rev. E 58, 7176 (1998), DOI:10.1103/PhysRevE.58.7176. This theorem only supplies a uniform microscopic comparison to that static ensemble, not a new evaluation of its critical-time kernel. At t∼N^{-1} the source local gaps remain relevant; macro equidistribution of D_α and log-clock control do not supply a universal kernel limit. In particular operator-norm coupling does not directly give a small pair-energy error: telescoping at m∼N permits trace discrepancy O(√N). Pair transfer needs the stated count UI or a separate integrated trace estimate. No new estimate for primitive half-density native return at linear clocks or complete J₂ cancellation has been established.

## 5. Stronger variance-corrected Gaussian transfer at all linear clocks (no UI)

The first nontrivial curvature correction improves the matrix approximation by a whole inverse N. In the same chart,

  (1/2)cot(r/2)=1/r−r/12+O(r³),

with absolute remainder coefficient for |r|≤2. Couple circular x instead with radial Hermitian OU y having the same rational Dyson drift plus −κ(y_i−ȳ), κ=1/12, on the same independent Brownian drivers. This second process is the eigenvalue process of matrix OU on the traceless component and ordinary Brownian motion on the scalar component. Write matrix Hermitian Brownian Y^0 with covariance 1/N on the Hilbert–Schmidt coordinate directions, Π the traceless orthogonal projection. The solution from zero is

  Y(u)=e^{−κu}∫_0^u e^{κv} Π dY^0(v) +(I−Π)Y^0(u).

The first term in law as a path is e^{−κu}ΠZ((e^{2κu}−1)/(2κ)) with Z standard Hermitian Brownian; the scalar independent second term has no drift. The same net/reflection estimate, using ||ΠZ||≤2||Z|| and operator norm of the scalar projection ≤||Y^0||, yields sup_{u≤T}||Y(u)||≤K′√T except Ce^{-cN} uniformly T≤4π²S/N. A nonzero initial distinct diagonal of norm δ only adds ≤2δ from initial deterministic OU motion. Use strong synchronous ordered radial solutions as before and pass δ→0 by fixed-N Feller; the traceless OU correction is smooth and globally dissipative in the ordered chart.

At max/min of x_i−y_i the rational terms are dissipative as in §1. The difference of −κ(x_i−x̄) and −κ(y_i−ȳ) is also dissipative there, because extrema of the differences straddle their mean. The remaining circular drift error is at most (C/N)∑|x_i−x_j|³≤C(max|x|)^3. On the good OU event stop x when max|x| reaches 2(K′√T+2δ), chosen below one. Before this stop the difference is bounded by C T(√T+δ)^3; with δ→0 this is CT^{5/2}. For large N and small δ it is strictly less than K′√T+δ, so chart exit cannot occur. This proves after the same eigenorbit conjugation

  ||B_t−exp(iY(t))|| ≤ C_S N^{-5/2}

except Ce^{-cN}, uniformly on bounded s. The exact centered Gaussian variance coefficient is

  v(t)=∫_0^t e^{−2κ(t−u)}du =6(1−e^{-t/6}).

The traceless Gaussian Y(t) can be coupled to √v(t)G_N by retaining the common traceless part and replacing only the scalar. Both scalar distributions are Gaussian independent of the traceless part, variance t/N² and v(t)/N² respectively. This operation rotates every eigenangle by the same angle and so changes neither root-averaged microscopic laws (even before limits) nor |Tr U^m|. This is the only sense in which we replace the scalar; the operator-norm coupling is to the exact Y(t), not an independently chosen full GUE with the wrong scalar variance.

Let P= B_t U and Q=exp(iY(t))U, |m|≤BN, weights w(m/N) bounded. By unitarity telescope

  |Tr P^m−Tr Q^m|≤N|m| ||P−Q||≤ C_{S,B} N^{-1/2}

on the good event, including negative m by conjugation. Since both trace moduli ≤N, all squared trace differences ≤C N^{1/2}, uniformly in m≤BN. Consequently

 E[N^{-2}∑_{1≤m≤BN} |w(m/N)| · ||Tr P^m|²−|Tr Q^m|²|] ≤ C_{w,S,B} N^{-1/2}+C_{w,B}N e^{-cN}.

This is an unconditional quantitative estimate at linear clocks, not merely a weak observable comparison and not based on a trace-energy bound. It holds for every deterministic U, so applies to the actual native BGS map and any fixed bounded positive microscopic-time mixture. By the scalar invariance the same canonical observable (and all common-root weak laws) of Q can be computed instead with a single variance-corrected full GUE kick exp(i√v(t)G_N). For all t=O(N^{-1}) one may even replace v(t) by its two-term Taylor t−t²/12 when positive: the amplitude difference is O(T^{5/2}) via |√v−√v_approx|≤ C t^{5/2}, so same estimate. By contrast using the uncorrected t in §1 gives only O(N^{-3/2}) operator error and does not by trivial trace telescoping furnish additive o(1) canonical energy. This is why the curvature correction is essential to the strong transfer proved here. No actual evaluation of the resulting Gaussian-kick energy is supplied; fixed-s universality is still a native problem.

## 6. Native global discrepancy removes the variance correction for a bounded time mixture

This refinement uses actual native input: sorted/global arc discrepancy D_N≤C/log N for literal U_N (TRACE-113 `mathematics/fixed-map/fixed_kick_uniform_trace_bound.md` plus standard Erdős–Turán discrepancy, also explicitly used in `physical_size_three_maximal_match_leading_motifs_2026-12-04.md`). If q(t)=exp(i√t G_N)U_N and t≤4π²S/N, with probability 1−Ce^{-cN} its angle matching to U_N has max displacement O_S(N^{-1/2}) by the Gaussian net estimate and unitary logarithm path. Consequently the perturbed arc-count discrepancy is ≤D_N+C_S N^{-1/2}, uniformly in arc and t (the count bounds enlarge/shrink the arc endpoints, affecting the uniform reference by O(N^{-1/2})). In particular every interval of turn length 1/N has at most C N/log N levels. Multiplicity is allowed.

For a bounded compact frequency test w supported in [0,B], define V_{N,w}(V)=N^{-2}∑_{1≤m≤BN} |w(m/N)| |Tr V^m|². Let M=ceil(2BN)+2. The positive Fejér kernel F_M(θ)=∑_{|m|≤M}(1−|m|/(M+1))e^{2π i m θ} satisfies F_M(θ)≤C M/(1+M||θ||_T)^2 and every coefficient in the target range is ≥1/2. Hence

 V_{N,w}(V)≤(2||w||∞/N²)∑_{i,j}F_M(θ_i−θ_j).

For each i, partition distances to j into intervals of turn width 1/N on either side. Each such interval has count ≤C N/log N; the displayed kernel pointwise bound then sums geometrically/polynomially to C_B M N/log N. Summing i=1,…,N and dividing by N² gives C_B N/log N. Bad-event trivial bound V≤C_B N times exp-small probability is negligible. Thus

 sup_{0≤s≤S} E V_{N,w}(exp(i√(4π²s/N)G_N)U_N) ≤ C_{w,S} N/log N.

Let s have a fixed probability density ρ supported in [0,S], piecewise Lipschitz with finitely many pieces (in particular a uniform bounded interval). Define g_N(s)=N v(4π²s/N)/(4π²). Uniformly for 0≤s≤S, g_N(s)=s+O_S(1/N), g'_N(s)=1+O_S(1/N); hence ||(g_N)_*(ρds)−ρds||TV=O_ρ,S(1/N), extending ρ by zero. Indeed use inverse change of variables, bounded Lipschitz differences off O(1/N) neighborhoods of the finite breakpoints, and bounded density on their neighborhoods. The curvature-corrected Gaussian expectation at time s is exactly the plain Gaussian expectation at g_N(s). The TV times the preceding native bound yields O(1/log N) difference for the integrated linear-clock canonical observable. Combining §5 gives

 |E_{s,B} V_{N,w}(B_{4π²s/N}U_N) − E_{s,G}V_{N,w}(exp(i√(4π²s/N)G_N)U_N)| ≤ C_{w,S,ρ}/log N+O(N^{-1/2}).

The same follows for signed bounded w by applying the absolute-weight majorant. This simplifies the variance correction away **only after time averaging with such a density** and with the genuine macro discrepancy input. It does not assert fixed-time energy transfer for the uncorrected GUE kick. It is an actual native long-clock estimate but still does not evaluate either energy or establish the heated law.
