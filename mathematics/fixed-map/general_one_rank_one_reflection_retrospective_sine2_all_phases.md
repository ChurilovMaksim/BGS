# One actual rank-one interlacing update is already retrospective for weak Sine₂, at every phase

**General breakthrough candidate; full proof below, literal native output premise not proved.** Let arbitrary finite deterministic or random unitary arrays U_N of size N have only one common uniform spectral origin (independent of the arrays and perturbation), unfolding density 1 on length-N circle. Let v be an independent Haar unit direction, and let U'_N=(I+(e^{iφ_N}−1) vv*)U_N be the genuine one-rank reflection. If φ_N→φ∈[0,2π] (endpoints identity) and the uniform-root local point laws of U'_N tend weakly to unit-density Sine₂, then the original U_N uniform-root laws tend weakly to Sine₂. NO initial density-one component, count moment, pair UI or stationarity assumption beyond the actual common-origin laws is required. The same holds for any independent probability mixture of phases (fixed or converging to a probability law on the circle, identity allowed). At the weak process level, a stationary density-one canonical law cannot be mapped exactly to Sine₂ by a single such bead transition unless it was Sine₂. This is a true one-step backward theorem, stronger than merely classifying invariant laws: it does not require the unmarked law be assumed unchanged by the update. It treats the central phase φ=π as well as every noncentral phase.

Inputs: the exact cyclic Jacobi rank-one transform of Kieburg–Li–Zhang–Forrester arXiv:2012.11993v2, Proposition 13, printed pp.20–21, and its complete signed ratio differential intertwining already proved in `general_fixed_phase_jacobi_dual_stationarity.md` (maintained source); the density-one canonical rooted rank-one/PV continuity from `rooted_rank_one_interlacing_continuity_and_escaped_hilbert_barrier.md` and the real-field extension used in that Jacobi note; the gauge-free bead current F_Y−F_X=∂ log(F^m−h) established in `general_stationary_bead_forces_logarithmic_count_variance.md` and companions; positive ratio hierarchy completeness. These are separate prior proofs. The new mechanism is to obtain global signed-ratio integrability and a one-numerator DECAY boundary from interlacing with the **known outgoing Sine law**, then invert the complete Jacobi differential identity along independent horizontal probes without any prelimit unbounded ratio moment. Actual fixed BGS rank-one-reflected weak Sine₂ remains an unproved premise; the theorem does not evaluate native J₂, which also needs original pair UI.

## 1. Density of the input follows from the actual output

Write X_N for original uniform-root point process, Y_N for updated one with the SAME origin, and keep marks and phase genuine as above. Both have exact intensity one and are tight in the space of locally finite counting measures on the line. For every fixed finite interval I and all sufficiently large N its width is less than N, and the rank-one unitary reflection roots cyclically interlace the original labels, retaining multiplicities; hence

    |X_N(I)−Y_N(I)| ≤ 1                                    (1)

for endpoint conventions away from roots (a harmless bound 2 would also suffice everywhere). This is the exact finite spectral-shift arc inequality, not a closeness assumption about the spectrum.

From any subsequence extract a jointly weakly convergent subsubsequence (X_N,Y_N)→(X,Y). The marginals are spatially stationary counting laws of finite intensity at most one by Fatou, with Y=Sine₂. Fixed deterministic endpoints are almost surely nonatoms for either stationary finite-intensity law. Thus counts on each rational interval converge jointly and (1) passes almost surely, simultaneously for the countable rational intervals. Since Y has two-sided pathwise density one, so does X. Also E X([0,L)) differs from L by at most1 for rational L; stationarity/finite intensity and L→∞ give intensity exactly one. This uses no second count moment and rules out any loss of intensity or mixture of wrong component densities.

Consequently the exact finite-to-weak rank-one continuity theorem in the cited density-one source applies along the subsubsequence: if φ is interior, the marginal outgoing law is precisely the canonical spatial bead transform K_h X with independent fresh mean-one Exp marks and finite level h=π cot(φ/2) in the unnormalized field F used here (the cited continuity source uses F/π). Varying deterministic φ_N→φ is allowed by its continuity argument (or uniform-root BL path coupling from finite monotonicity of eigenphase velocities). We may henceforth choose an actual coupling of X and Y=K_h X=Sine₂ with iid Exp marks independent of X, and use its bounded interlacing boundary current J(t)∈[0,1] with X−Y=J'. If φ is identity, the finite uniform-phase interpolation path moves total angular length ≤dist(φ_N,identity) by sum of nonnegative rank-one spectral velocities1; bounded local BL tests under shared uniform root change O(dist), so immediate. Below treat every fixed interior φ, including π.

**No realizability restriction for the stated stationary-law form.** Conversely any spatially stationary canonical law P of component density one is a weak limit of random N-point periodic arrays with independent common uniform origin, so the finite Jacobi argument below is available for that class as well. Sample one realization on [-N/2,N/2); its count M_N satisfies |M_N−N|=o(N) a.s. by component density. Delete any measurable selection of excess labels or insert the missing labels at a fixed location to obtain exactly N labels and periodize. For every fixed window of radius R, the fraction of independent uniform origins for which any altered label is seen is ≤min(1,C_R|M_N−N|/N), whose expectation tends to zero by bounded convergence. The wrap seam can affect only O(R/N) of origins. Away from the modifications and seam the original translated local configuration is observed; by spatial stationarity, translation by an independent uniform origin preserves its law. Thus these arrays converge weakly to P. The prior density-one weak phase continuity also makes their actual finite rank-one-reflected output converge to K_φP (or the independently sampled phase mixture). Therefore the retrospective proof below applies to every such canonical P, not merely a pre-assumed deterministic weak realization.

## 2. Canonical products and field moments inherited from the outgoing Sine process

For each upper or lower half-plane z, use the canonical symmetric spatial field

    F_X(z)=PV Σ_{x∈X} (z−x)^−1,
    F^m(z)=F_X(z)+ξ(z),    ξ(z)=Σ (E_x−1)/(z−x),

and similarly F_Y. The noise sum is conditionally L² convergent (independent centered marks, sum of squared coefficients finite), not assumed absolutely summable without compensation. The canonical PV exists by the maintained stationary finite-intensity result, and the prior direct density-one weak continuity identifies this exact gauge as the limit of finite periodic cot fields jointly with local configurations. No independent Hilbert-field gauge is introduced here. Let v_X(z)=|Im F_X(z)|=Σ |Im z|/|z−x|², and v^m analogously. These fields are strictly positive in both half-planes since component density one.

We show for any q<∞ and compact set of imaginary heights bounded away from zero, uniformly in horizontal Re z,

    E|F_X(z)|^q + E|F^m(z)−h|^q + E|F^m(z)−h|^(−q) ≤ C_q.      (2)

**Sine moments.** Counts in an interval of length L for Sine₂ have the distribution of a sum of independent Bernoulli variables with parameters the eigenvalues of its trace-class restricted determinantal kernel (Fredholm determinant generating function). Their mean is L and variance O(log(2+L)); the latter follows directly from Var C_I=∫_I∫_(I^c)|sin π(x−y)/(π(x−y))|² and the bounded/minimum inverse-square kernel bound. For even order 2m, expand the centered Bernoulli sum; every singleton index vanishes and each higher absolute centered Bernoulli moment ≤its variance. Grouping by distinct indices gives E|C_I−L|^{2m}≤C_m(1+Var C_I)^m; pass from finite sums by the same moment bounds (the trace-class Bernoulli series converges). Thus for every fixed q≥1, ||C_I−L||_q≤C_q(1+log(2+L))^(1/2). Local count moments including uncentered all finite. Positive imaginary field moments follow by Minkowski over unit intervals, since the kernel is summable in their supremum norm. For the real part at z=iη, subtract the symmetric Lebesgue integral zero, split positive and negative tails, integrate the real kernel −t/(t²+η²) by parts against each centered counting function. The boundary at R costs O(R^-1 (log R)^1/2) in L^q, the tail integral is bounded by ∫_1∞ C_η (1+t²)^−1 (1+log(2+t))^1/2 dt <∞, by the centered count bound. Compact part has known finite count moments. This gives every moment of the canonical real Hilbert field, uniformly for η in compact nonzero range (lower half-plane by conjugation) and all horizontal positions by stationarity. The L^q version agrees with the canonical PV because the corresponding finite symmetric sums converge in L^q and by canonical PV. None of this presumes X itself is Sine.

**Transfer to X.** The bounded interlacing current implies

    F_X(z)−F_Y(z) = −∫ J(t) ∂_t[(z−t)^−1] dt,
    |F_X(z)−F_Y(z)|≤π/|Im z|.                               (3)

Boundary terms vanish because the kernel tends to zero and J is bounded; the derivative absolutely integrable. This is valid for both half-planes, with the canonical PV gauges on both sides. Thus all F_X moments and v_X moments follow from Y. For marked noise, expand conditional even moments of finite independent centered sums (real and imaginary parts separately). Each nonvanishing term has each index multiplicity j≥2; fixed Exp centered moments finite, and each sum of |c_x|^j≤(Σ|c_x|²)^{j/2}. Finite partition count gives E(|ξ(z)|^{2m}|X)≤C_m(Σ|z−x|^−2)^m=C_m(v_X/|η|)^m. The same bound on tails proves conditional higher moment convergence, or use L² convergence and Fatou. This gives all moments of F^m−h (h fixed finite).

**Reciprocal.** Let R_K^X(a) be the radius of a centered interval containing at least K of the actual old labels. By (1) in the infinite coupled process, R_K^X(a)≤R_(K+1)^Y(a) (include boundary conventions by approximation). The Sine₂ Bernoulli representation also gives exponential lower-tail count estimate: E e^(−C_I)=∏(1−(1−e^-1)λ_j)≤exp(−(1−e^-1)L). Hence

    Pr(R_K^X(a)>R)≤Pr(C_Y([a−R,a+R])≤K)≤e^K exp[−2(1−e^-1)R].

All positive moments of R_K^X are finite uniformly horizontal. Given X, choose its K nearest labels to a measurably (ties arbitrary). The chosen K marks remain independent Exp; their sum has Gamma(K,1) law, independent of the configuration. For z=a+iη,

    |F^m(z)−h|^-q ≤ (v^m(z))^-q
      ≤ [(η²+(R_K^X(a))²)/|η|]^q (Σ_{K nearest} E_i)^−q.

Take K>q, so the Gamma negative qth moment is finite. Integrate using the radius tail. No independence of marks from the outgoing Y was assumed (only from X exactly as in the actual kernel). This proves (2) for arbitrary q and both half-planes. It is an inverse moment bound of a SMOOTHED field, not a claim about individual zero marks or point gaps.

## 3. Entire signed ratio families: exact current transport and Sine polynomial moment upper bounds

Fix a positive integer p and p numerator variables u_α and denominator variables v_β, all off the real line. Use a connected component of these half-plane assignments in which the number of numerator and denominator variables in EACH half-plane is equal (every positive ratio product is in one such component). For a configuration Z=X or Y with canonical PV, define

    Q_Z(u,v)=PV product_{z∈Z} [ ∏_α (z−u_α)/∏_β(z−v_β) ],     (4)

where PV means symmetric spatial truncation of the product. This is nonzero and holomorphic on the off-real probe component for each fixed configuration: on the far region expand the analytic logarithm as −(Σu−Σv)/z+O_compact(|z|^-2); the PV of Σ1/z exists and Σ1/z² is absolutely summable by finite intensity, while near factors are a finite product. Differentiating the locally convergent expansion gives (∂_{u_α}Q_Z)/Q_Z=F_Z(u_α), and (∂_{v_β}Q_Z)/Q_Z=−F_Z(v_β). This avoids a globally chosen complex logarithm across all variables.

The exact bead current in the earlier source is F_Y(z)−F_X(z)=∂_z log(F^m(z)−h) on the upper half-plane and by conjugation on the lower. It is an identity of the canonical spatial fields, with no additive escaped constant. Therefore the holomorphic nonzero function

    [Q_Y/Q_X] [ ∏_β(F^m(v_β)−h)/∏_α(F^m(u_α)−h) ]

has all logarithmic partial derivatives zero. It is constant on the connected product of the assigned half-planes. In each half-plane pair each numerator with one denominator, and set them equal; then both products cancel and constant=1. Hence EXACTLY

    Q_X/Q_Y = ∏_β(F^m(v_β)−h)/∏_α(F^m(u_α)−h).                (5)

This equality includes the potential integration constants for the two half-planes: they cancel separately by the equal-count assignment. Formula (3) and the absolute density estimates also verify that no arbitrary gauge can be inserted. By (2) and finite Hölder, the right side of (5) has all absolute positive moments bounded uniformly in ALL horizontal probe positions when imaginary heights lie in a fixed compact set away from zero. The same is true of its inverse, although not needed. Crucially this uses the known outgoing law only, not a conjectured equilibrium or stationarity of X.

We next give a precise Sine₂ moment bound for Q_Y. It is easiest to derive from the following elementary finite CUE strong Szegő upper bound. For real f on the unit circle with absolutely summable Fourier coefficients and finite ∑_{m≥1}m|f_m|²,

    E_CUE,N exp[Σ_(j=1)^N f(θ_j)]
      ≤ exp[N f_0 + Σ_(m≥1) m |f_m|²].                       (6)

For completeness prove (6) by Schur Cauchy and Haar character orthogonality (classical symmetric-function approach to strong Szegő, see Bump–Diaconis, `Toeplitz Minors`, JCTA 97 (2002), pp.252–271, DOI 10.1006/jcta.2001.3214, primary author PDF https://sites.math.washington.edu/~billey/classes/symmetric.functions/bump.diaconis.pdf). Start with finitely many nonzero f_m. Specialize symmetric functions by p_m=m f_m. The exponential formal Cauchy expansion is exp(Σ_{m≥1} f_m p_m(z))=Σ_λ s_λ(specialization) s_λ(z). A radial factor r^{|λ|/2}, r<1, gives the actual analytic homogeneous expansion on the closed unit torus. By orthogonality of Schur characters on U(N), its square-integral is Σ_{ℓ(λ)≤N} r^{|λ|}|s_λ(specialization)|². The full sum over partitions equals exp(Σ m r^m |f_m|²) by the Schur Cauchy identity coefficient-by-coefficient (nonnegative, so monotone convergence to r↑1); the analytic exponential converges uniformly as r↑1 for finite f_m. This proves (6) since real f yields the squared absolute exponential of positive modes times e^{N f_0}. Pass to absolutely summable f_m by uniform convergence and finite energy. Thus no asymptotic error constant of a large-N Szegő theorem is needed for N-dependent near-boundary probes.

For unfolded finite CUE roots use precisely the sine ratio

    Q_N(w)=∏_j ∏_α sin[(π/N)(x_j−u_α)]/∏_β sin[(π/N)(x_j−v_β)].

For each factor w=a+ib, its unit-circle log modulus has Fourier expansion

    log|2 sin[(θ−2πw/N)/2]|
      = π|b|/N − Σ_{m≥1} e^(−2π|b|m/N) cos[m(θ−2πa/N)]/m.

Let f_N be the signed sum of these single-angle logarithms. Its mean satisfies N(f_N)_0=π(Σ|Im u|−Σ|Im v|), independent of horizontal coordinates. Denote the actual Szegő energy

    E_N(f_N)=(1/4)Σ_{m≥1} m^-1 |Σ_α e^(−2πm(|Im u_α|+i Re u_α)/N)
                                      −Σ_β e^(−2πm(|Im v_β|+i Re v_β)/N)|².

If all imaginary heights are in a fixed compact nonzero set and T=2+max_a |Re w_a|, then E_N(f_N)≤C log(2+T), uniformly N (constants depending only on p and the height bounds). Indeed pair the p numerator terms with p denominator terms, use |e^-s a−e^-s b|≤min(2,s|a−b|)e^-s η_min for Re a,Re b≥η_min>0, then split m at N/T and N. The low sum ≤C, intermediate harmonic sum ≤C log(2+T), high exponential sum ≤C (if N/T<1 omit low range, remaining log N≤log T). All coefficients use positive |height|, not the signed centroid. By (6) with q f_N for any fixed q>0, we have E|Q_N(w)|^q≤C_q (2+T)^{C_q}.

For the crucial SHARPER one-numerator bound, fix all other probes, and move only Re u_1=a_0+t at fixed imaginary height b≠0. Decompose f_N into f_N^0 (with u_1 replaced by a_0+ib, fixed) plus g_N,t (moving-minus-reference term). The exact energy of this last term is

    E_N(g_N,t) = (1/2) Σ_{m≥1} r^m (1−cos(2π m t/N))/m
                = (1/2) log( |1−r e^(2πit/N)| / (1−r) ),
    r=e^(−4π|b|/N).

It is nonnegative, at most (1/2)log(1+C_b |t|): use |1−r e^(iθ)|≤1−r+|θ| and N(1−r) bounded below for N≥3 and b in compact nonzero set. The seminorm E_N^(1/2) is Hilbert; E_N(f_N^0)≤C from the preceding estimate, so for each ε>0,

    E_N(f_N) ≤ (1/2+ε) log(2+|t|) + C_ε.                    (7)

This is the sharp coefficient needed for the central phase; a crude arbitrary polynomial estimate would not suffice.

**Pass to Sine and canonical ratio.** Unfolded CUE common-root local laws converge weakly to Sine₂, component density one. Here there is even a direct projection-kernel argument for every fixed w, including nonzero real centroid, independent of the general input-field continuity. In the real representatives x∈[−N/2,N/2), for |x|>R much larger than the fixed probe positions the far log ratio factors are −L k_N(x)+O_w(|x|^-2), L=Σu−Σv, k_N=(π/N)cot(πx/N) real. The symmetric cutoff sum of k_N on |x|>R has mean zero and variance at most ∫_(R<|t|≤N/2) k_N(t)^2 dt=O(1/R): the CUE scaled kernel is an orthogonal projection of intensity one, and for real f the variance of its linear statistic is ≤Tr(K f²)=∫f² since the subtracted Tr(K f K f)=||K f K||_HS²≥0. The expected absolute remainder sum is O(1/R) by intensity. The analogous real-line truncated tail of 1/t for Sine has mean zero and variance O(1/R), uniformly in the outer symmetric truncation, by the same positive projection-kernel calculation; it agrees with the canonical PV. Thus in both finite reference and Sine, far ratio products tend to one in probability uniformly as R→∞. Near finite products have no real poles and converge by local weak convergence at fixed smooth/continuity cutoffs. The exponential of the far correction need not be bounded when Re L≠0; probability convergence and the continuous mapping theorem suffice for distribution convergence, without moment convergence. This proves convergence of finite CUE Q_N to (4) for ALL fixed off-real w. Fatou/Portmanteau for |Q|^q now passes the preceding CUE upper bounds (NOT equality of unbounded expectations). In particular

    E|Q_Y(w)|^q ≤ C_q (2+T)^C_q,
    E|Q_Y(w_1+t)|^q ≤ C_(q,ε) (2+|t|)^[q²(1/2+ε)]          (8)

when one numerator alone moves horizontally with all other probes fixed. There is no circular assumption about the input law or a Sine limit of any native array in this calculation: CUE is only the reference bound for the GIVEN output Sine law.

## 4. Global holomorphic continuation of the actual weak Jacobi identity

Let F_P(w)=E Q_X(w), F_S(w)=E Q_Y(w). Equations (5),(2),(8) and Hölder show that both have all absolute ratio moments finite with polynomial span growth and uniform bounds on every compact off-real probe neighborhood. The expectations are globally holomorphic on each balanced half-plane assignment: pathwise products (4) holomorphic, all q>1 moment uniform on compact implies continuity by uniform integrability (for w_n→w, pathwise continuity and uniform higher moment). Morera separately in each variable uses Fubini with uniform first moment along contour, and local boundedness plus separate holomorphy gives joint holomorphy. Thus we can now extend beyond the prior bounded **Re signed centroid zero** slice; there is no need to assert any unbounded ratio moment convergence of the original finite arrays.

Recall the exact weak Jacobi differential relation from `general_fixed_phase_jacobi_dual_stationarity.md` §§1–3, which followed from the maintained finite cyclic transform and the Cauchy-Vandermonde determinant. Its displayed centered sea was odd N, but the same derivation works for even N, so the present theorem has no parity restriction. In the primary Kieburg et al. Proposition 13, equation (2.4.23), the exponent labels s_j are uncentered integers and each multiplier factor uses (1−N)/2−iγ+s_j. Set h_N=(N−1)/2; the centered sea S={−h_N,…,h_N}, added E and complements A,B in the determinant argument are half-integers if N even. The determinant ratio χ_A/sea is still the actual integer character because the common centering monomial cancels on particle variables. The numerator and denominator probe factors U_α^(−h_N), V_β^(h_N+1) are read in their actual local analytic branches U=e^(2πiu/N), V=e^(2πiv/N); they may yield an antiperiodic H_N in a probe for even N, but the local holomorphic differential identity is unchanged. Every exponent derivative gives the same centered factor b−iγ or e−iγ, hence the identical identity. This is a parity extension of the exact prior proof, not an extrapolation from odd subsequences. For each N choose Jacobi parameters γ_N/N→g=−cot(φ/2)/2, with γ_N≠0; its phase distribution concentrates at φ. The finite Haar rank-one convolution T_γ^N obeys

    ∏_β(−∂v_β+2πγ/N)(T_γ^N(J_N Q_N))
       = ∏_α(∂u_α+2πγ/N)(J_N Q_N).

Let J(w) be its balanced rational mixed Vandermonde limit (nonzero constant irrelevant): the product of numerator and denominator internal Vandermondes divided by all numerator–denominator differences. The previous §3 proof works identically with distinct input/output weak laws, not just stationary same law. On a small neighborhood of an aligned positive tuple w^0, restricted to Re L=0 where L=Σu−Σv, finite Q_N and all rank-one-convolved Q_N have modulus≤1 by the single-particle bound. The canonical cot PV continuity gives convergence to F_P and F_S there; the output of the concentrated Jacobi phase convolution has the known Sine law by fixed-phase continuity with φ_N→φ. The normal derivative on this slice is represented by (1/i)∂_(Im L) using Cauchy-Riemann as in §3, no off-slice prelimit control needed. Thus the exact identity passes in distribution on this bounded slice. The finite J_N→J uniformly on local distinct probes. Put c=2πg=−πcot(φ/2), real; we obtain on the slice

    ∏_β(c−∂v_β)(J F_S)=∏_α(c+∂u_α)(J F_P).              (9)

Sine itself is invariant under every such phase: finite Haar CUE is unchanged by independent left unitary rank-one reflection, and its weak Sine limit transfers by the same density-one continuity. Apply (9) with Sine as both input/output and subtract. Since the just proved F_P,F_S are holomorphic globally, restriction of the differential operators to the slice agrees with the above distributional representation. Thus the holomorphic identity

    ∏_α(c+∂u_α) H(w)=0,   H(w)=J(w)(F_P(w)−F_S(w))       (10)

holds in a full complex neighborhood by identity theorem: fix complex tangent variables ζ in a small open box and let L=iℓ vary over a real interval; holomorphy in L extends the zero identity. Then continue on the assigned balanced product of half-planes. Possible opposite-charge collision poles of J can be cleared by a sufficiently high fixed power of ∏(u−v) before applying holomorphic identity theorem on the connected product domain, or work on the meromorphic complement. Thus (10) holds at every distinct probe tuple in that domain. No normal derivative of a merely bounded weak ratio or unsupported global prelimit UI was used.

## 5. Horizontal boundary inversion, including the zero cot level φ=π

Fix the denominator variables, and fix imaginary heights of each numerator off the real line, with no numerator height equal to a denominator height. Then all independently varying numerator horizontal coordinates x_α=Re u_α lie in the domain avoiding J poles. H is a smooth function of x∈R^p. In (10) each holomorphic derivative ∂u_α equals the real horizontal derivative ∂x_α at fixed heights. The global ratio moment estimates show H has polynomial growth in horizontal span. More is true: if ONE numerator x_α is sent to ±∞ with all other coordinates fixed, H→0. Indeed by (5), the uniform field-ratio moments of any fixed order, and (8) with q∈(1,2), Hölder gives for any small ε>0

    |F_P(w_α+t)| ≤ (E|Q_Y(w_α+t)|^q)^(1/q) C_(q/(q−1))
                   ≤ C (2+|t|)^[ q(1/2+ε) ].

Choose e.g. q=3/2, ε=1/16, so exponent<1; the same bound holds for F_S by (8). Meanwhile J(w_α+t) grows with exactly p−1 numerator difference factors and p denominator difference factors involving that variable, hence |J|=O(1/|t|) with all others fixed. Thus H tends to zero in either horizontal direction, including when c=0. There is no claim of simultaneous multi-variable uniform decay; sequential limits below need only one variable at a time.

If c≠0, define G(x)=e^(c Σ x_α) H(x). Equation (10) says ∂x_1…∂x_p G=0. For c>0 let each auxiliary endpoint T_α→−∞ sequentially; for c<0 choose T_α→+∞. With all other coordinates temporarily fixed, G vanishes at that chosen infinite endpoint because of polynomial growth times the decaying exponential. For c=0 take G=H and T_α→+∞, using the stronger one-variable decay just proved. Integrate the mixed derivative over any finite product of oriented intervals from x_α to T_α. The exact fundamental theorem of calculus is the alternating sum over its 2^p corners, equal zero. Send T_1 to its chosen endpoint first, keeping all other T_j finite; every corner involving T_1 vanishes. Then send T_2, etc. The single surviving term is ±G(x)=0. Thus H(x)=0 for arbitrary independent numerator horizontal coordinates. Equivalently for c≠0 one could use the tempered Fourier multiplier ∏(c+2π i k_α), but the sequential boundary argument also resolves c=0, whose multiplier vanishes on hyperplanes.

Since J≠0 off internal coincidences, F_P=F_S there; continuity/holomorphic continuation recovers all aligned positive ratio products (approximate fixed heights by distinct opposite-charge heights as needed). Their established completeness for weak stationary point laws identifies P=Sine₂. Every original subsequential weak law is therefore Sine₂. This closes the one-step retrospective theorem at ALL interior φ, without an assumed original invariant law; in particular the central phase was not inferred by an invalid nonzero-polynomial multiplier argument.

## 6. Independent arbitrary phase mixtures

Suppose independent phases have a fixed probability distribution on the angle circle, or distributions converging weakly to such a law. The cyclic interlacing/count argument §1 again forces component density one for every subsequential input law. The true rank-one weak continuity joint in phases (interior by canonical field continuity, identity by monotone-angle root coupling) implies the outgoing law is the corresponding mixture ∫K_φ P dν(φ), with identity at φ=0. This can be seen by coupling phase variables converging almost surely via a distributional representation and applying bounded test convergence for each deterministic convergent phase sequence, then dominated convergence; no level moment condition required. By assumption the mixture is Sine₂.

Sine₂ is translation mixing and hence an extreme stationary law. For explicit mixture use, its determinantal kernel decays between separated bounded windows; each joint factorial density factors in the separation limit by its determinant, with Hadamard bound1, so the compact count generating functions and bounded local tests factor by dominated series/approximation. Thus for any bounded local continuous test f, the spatial average A_T f converges in L² under Sine₂ to its mean s. For any stationary component Q=K_φ P, Jensen gives |E_Q f−s|²≤E_Q|A_T f−s|². Integrate against ν; the RHS is E_Sine|A_T f−s|²→0. A countable determining test class yields K_φ P=Sine₂ for ν-a.e. φ. For identity this is P=Sine₂ directly; for every other phase the retrospective theorem §§2–5 gives the same. Hence the mixture version follows, without requiring stationarity at each phase in advance. Arbitrary independent finite real cot-level distributions correspond to such interior phase distributions, including unbounded level tails.

## 7. Genuine native short-pulse implementation, not just ideal Haar

On the actual N=41^n sequence one may replace the auxiliary Haar v by the true closed native bridge direction Yv_0 of Part B of `rooted_rank_one_interlacing_continuity_and_escaped_hilbert_barrier.md` (any prescribed deterministic unit v_0, independent native short pulse with uniformly superpolynomial finite fixed-degree balanced-design errors). More generally use those exact vector-design hypotheses. The finite cyclic spectral interlacing (1) remains true even if some marks vanish at finite N, by finite continuity from positive weights. If the **actual pulse-reflected** spectra have weak Sine₂, the joint root argument in §1 first forces unit component density of every input limit. Part B of the actual weak rank-one source then identifies its canonical Exp-mark outgoing law as precisely K_φP (or the independently sampled phase mixture); this is its true finite-design transfer, not a growing-degree assumption. Now the same finite input arrays, if tested with an exact Haar direction instead, have this SAME canonical limiting output by Part A. Apply the proof above to those actual exact Haar comparison arrays; this is the only place the finite Jacobi transform is needed. We have not substituted Haar for the native pulse in an uncontrolled finite characteristic ratio or an original unmarked observable. This proves the retrospective conclusion for the genuinely generated native pulse as well, conditional solely on its actual reflected weak Sine₂ premise. It supplies an alternative native experiment/proof target; no claim that the premise follows from the pulse's first/fixed-degree design itself is made.

**Boundaries and potential application.** The proof is one-step reverse uniqueness of the weak point law under the genuine independent Haar rank-one operation, not a statement that every array becomes Sine after one update (rigid clocks disprove that). It permits checking the updated native model instead of proving one-phase invariance of the unmarked one, but neither a fixed-phase nor mixed-phase actual native outgoing Sine₂ theorem has been obtained here. It does not infer uniform finite pair moments or the original canonical J₂ from weak convergence. The key new argument is the polynomial bound/one-coordinate decay of ALL limiting signed ratios inherited through exact interlacing with the known output, removing the unbalanced-probe moment obstruction to reversing the complete Jacobi dual. The standard Schur/Szegő and Jacobi identities are credited above, as are the earlier exact current and PV transfer theorems; no historical priority claim is made for those inputs.
