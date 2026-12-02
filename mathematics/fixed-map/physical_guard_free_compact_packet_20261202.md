# Arbitrarily long physical winding packets: uniform half-density Fourier decay

2 December 2026. Project analytic proof for the literal fixed kick and all sufficiently large odd dimensions. The uniform physical area estimate does not need a quantum Hölder jet, Gibbs transfer, or statistical independence. The actual periodic estimate uses the preceding published sources and the guarded-core construction, and has no guard pulses. It is per displacement class, not a sum over all such classes.

## 1. Digits up to four and a uniform cone
Use S=((3,4),(2,3)), Φ=χSχ⁻¹ the true fixed area map, d=(1/√2,−1/2), Ψ=χ R_d χ⁻¹ as in [physical homoclinic weights](physical_homoclinic_weights.md), W7–W8. The maps are on the physical torus, not the label Haar chart. For integer r∈[−4,4], set T_r=Φ Ψ^r, and F₀=0, F_r=Σ_{j=0}^{r−1}B∘Ψ^j for r>0, F_{−r}=−F_r∘Ψ^{−r}, modulo unimportant constant phases. W7 supplies B; B_r(t+e_j)−B_r(t)=r δ_{1j} on lifts. Sequential insertion of |r| unit homoclinic shifts at the SAME frame gives exactly this phase and modulus sqrt(det DΨ^r); no bare cross term depending on initial point is dropped. For a finite signed word (r₀,…,r_{L−1}), y_{j+1}=T_{r_j}(y_j), H(y₀)=Σ_j F_{r_j}(y_j), M(y₀)=∏_j sqrt(det DΨ^{r_j}(y_j)). Strip all trailing zero letters. Let k be the last nonzero index. Leading zeros are allowed. The transfer’s exact area preservation gives the crucial
  M²=det D(T_{r_k}∘⋯∘T_{r₀}),  ∫_{T²} M² dy=1,   ∫ M dy≤1.
This identity is for the full initial-area integral; it is not asserted fibre by fibre.

From W5–W8 literal bounds with δ=10⁻⁵⁰, ||D T_r−S||_{max} < 1/100 and ||D F_r/r−(1,0)||_{max}<1/100 for 1≤|r|≤4. Indeed Ψ and Ψ⁻¹ are C¹-close to translations, derivative errors ≪10⁻¹⁰ even after four iterates and multiplication by Φ, as follows from the source’s leaf/implicit bounds 10²²δ and 10²⁵δ. All T_r and F_r have a common finite C^{1,1/2} bound; all positive Jacobians and their reciprocals are bounded. Set e=(3,2), cone slope interval [2/3,3/4], b=5.6. For every derivative matrix D T_r=[[a,b'],[c,d]], its action on vector (1,s), s in that interval, keeps the slope there, with q-expansion a+b's>b. The slope map s↦(c+d s)/(a+b's) has Lipschitz norm κ<1/20 there, since |det D T_r|/(a+b's)²<1/20; these inequalities follow directly from |D T_r−S|≤0.01 and endpoint bounds. For example |det D T_r|≤1+0.01(3+3+2+4)+2·0.01²=1.1202, denominator >5.6².

Write v_j=D_y y_j·e, x_j=(v_j)_q>0, s_j=(v_j)_p/x_j. Then x₀=3, x_{j+1}≥b x_j. For r≠0 the scalar D F_r(y_j)·(1,s_j) has sign r and magnitude in [0.97|r|,1.03|r|]. Consequently
  sign(r_k) D_e H ≥ [0.97−4·1.03/(5.6−1)] x_k = (171/2300) x_k.
The last nonzero digit may have magnitude 1, all earlier digits magnitude 4; this is the worst bound. The lower bound is uniform for ANY packet length and ALL internal zeros and signs. The one-time operators are smooth enough on physical coordinates; no derivative of χ or its inverse was assumed. The direction e is primitive and (e,f)=((3,2),(1,1)) is a unimodular frame.

## 2. Relative bounded distortion with respect to the phase (uniform in length)
On each physical area fibre y₀=u e+v f, v fixed, lift the oriented phase H_v(u)=sign(r_k)H(u e+v f). Its derivative is everywhere ≥c x_k. Its lift has H_v(u+1)=H_v(u)+d_w for an integer degree d_w depending only on the word, not v. Indeed each Ψ^r is isotopic to the identity, Φ has integer action S, and F_r has degree (r,0), so d_w=sign(r_k) Σ_j r_j (S^j e)_q ∈Z; equivalently the integer follows from circle-valuedness and is strictly positive by the derivative lower bound. Lift H_v as an increasing diffeomorphism of R. Let I_v its inverse; I_v(t+d_w)=I_v(t)+1. Constants may depend on the pinned map and digit bound but not v,w,L.

For any two real values t,t' with |t−t'|≤1 and any j≤k, along the *same inverse fibre*, d y_j(I_v(t))/dt = v_j/H'_v with |v_j/H'_v|≤C b^{−(k−j)} by the cone (including leading zeros). Thus the torus distance between the j-th physical states is ≤C b^{−(k−j)}|t−t'|. This is a path-length bound, valid across lift/fundamental-cell boundaries without choosing unrelated shortest lifts. Set α=1/2. The Hölder norms of the finite list of derivative matrices and the strict projective contraction give for Δs_j between those two histories
  |Δs_{j+1}| ≤ κ |Δs_j|+C b^{−α(k−j)}|t−t'|^α.
Since Δs₀=0, iteration gives |Δs_j|≤ C b^{−α(k−j)}|t−t'|^α (the convolution uses κ b^{−α}<1). The logarithmic growth increment log(x_{j+1}/x_j)=log(a(y_j)+b'(y_j)s_j) obeys the same bound as the right source term, by the cone and fixed Hölder coefficient bounds. Summation gives |Δ log x_i|≤C |t−t'|^α for 0≤i≤k; more sharply it is ≤C b^{−α(k−i)}|t−t'|^α. In particular |Δ(x_i/x_k)|≤C b^{−(k−i)} |t−t'|^α because the ratio ≤b^{−(k−i)} separately at either point and its relative logarithmic variation is controlled.

Now H'_v/x_k is the oriented sum of the bounded coefficients D F_{r_i}(y_i)·(1,s_i) multiplied by x_i/x_k. Each coefficient varies by ≤C b^{−α(k−i)}|t−t'|^α; summing the bounded geometric weights yields |Δ(H'_v/x_k)|≤C|t−t'|^α. Its strictly positive uniform lower bound in §1 implies |Δ log H'_v|≤C |t−t'|^α. Likewise log M=Σ_i (1/2) log det DΨ^{r_i}(y_i); geometric shrink of the physical path displacements and the common C^α bound for log det DΨ^{r_i} give |Δ log M|≤C |t−t'|^α. There is NO product of L sup factors in these distortion statements.

## 3. Oscillatory integral
Each real-branch density R_v(t)=M(I_v(t)e+v f)/H'_v(I_v(t)) is positive, d_w-periodic, and obeys |log R_v(t+a)−log R_v(t)|≤C|a|^α for every real t, |a|≤1, including across periods. The density of the pushforward by phase mod 1 is ρ_v(t)=Σ_{j=0}^{d_w−1} R_v(t+j), genuinely 1-periodic by branch relabeling. Since all branch densities are positive, |ρ_v(t+a)−ρ_v(t)|≤(exp(C|a|^α)−1)ρ_v(t). No factor d_w appears. The half-period difference with a=1/(2N) now yields
  |∫ M(y) exp(2πiN H(y)) dy| ≤ C N^{−1/2} ∫ M(y) dy ≤ C N^{−1/2}
uniformly over EVERY nonempty ternary/seven-digit/nine-digit word of EVERY finite length L. Fibre masses need not be 1: the half-difference bounds integrate their masses over v to use §1. A fixed α<1 version uses the project’s additional C^{1,α} physical regularity; the stated theorem only uses W7–W8's 1/2. The claim is for an area/physical-chart stationary mean in the infinite homoclinic model: not a uniform finite discrete periodic trace bound without further transfer.

## 4. Physical complete coefficients for a guard-free dense short fraction of the clock

Keep the initial fixed kick, \(N<m<2N\) and sufficiently large odd
\(N\). There is \(\delta>0\) such that a nonzero digit word with
\(|r_j|\le4\), all nonzero digits contained in one interval of length
at most \(\delta m\), gives a physical displacement \(v\) for which
\[
 |A(v)|+|A_{\mathrm{pr}}(v)|\le C N^{-1/2}.
\]
There are no required nonzero guards, no spacing condition inside the
interval, and no fixed pattern of signs or zeros. This statement concerns
each complete class, **not** a sum of their absolute signed values.

Use the exact amplitude, phase and orientation of the
[guarded-core proof](physical_dense_guarded_core_20261202.md). First
remove the *real* modulus correction \(p_h-p_0\) in the two-amplitude
product, leaving its actual quantum angle \(\theta_h\). The multiplicative
error in absolute value is \(O(mh^2)=O(N^{-1})\) uniformly on the
given band; Cauchy–Schwarz bounds the sum of the reference positive
two-amplitude products by the zero-\(h\) periodic mass \(Z_{m,0}=O(1)\).
This is a per-class comparison. It would be inappropriate to sum this
error over exponentially many classes.

Rebase the short occupied arc to start at zero. Telescope the
digits in chronological order using the exact homoclinic action and
replace each finite shift by its infinite homoclinic counterpart,
as in the guarded-core construction. In the arc of length
\(L\le\delta m\), all finite incoming shifts differ from the infinite
ones by \(O(m\lambda^{L-m})\), since each elementary difference starts
as \(O(\lambda^{-m})\) and is translated at most \(L\) times. The
finite and infinite single-letter holonomies differ by \(O(e^{-c m})\)
in sup uniformly for the finite set of digits, by the bilateral
centered estimate. Uniform Hölder norms of the local amplitudes and the
\(O(N)\) phase factor then give a total sup error
\(\mathrm{poly}(N)e^{CL-c' m}\); the phase scalars independent of the
base point do not affect the modulus. The exponential Gaussian
remainder is bounded separately by the reference positive mass.

The resulting positive weight over labels is the principal \(p_0\)
weight times the amplitude in Sections 1–3. The possible multiplicative
phase correction is \(\exp(iV)\), where \(V\) is the sum of the
one-letter bilateral differences of \(\theta_h\) at the intermediate
physical states. The public sup jet and uniform Hölder control from the
guarded-core proof give \(\|\theta_h\|_{C^\nu}=O(h^{7/8})\) for fixed
small \(\nu>0\), without an \(O(h)\) Hölder-norm assertion. The
homoclinic difference reduces the exponent but preserves the power of
\(h\): split the two-sided sum at half the logarithmic scale of the
point separation and bound by the minimum of the two Hölder estimates
on each term. Pullback by \(\chi^{-1}\) further reduces the fixed
exponent to some \(\nu'>0\). Along the inverse physical phase fibre,
the earlier state changes are geometrically small by Section 2, so
\(|\Delta V|\le C h^{7/8}|\Delta t|^{\nu'}\) uniformly in \(L\).
The half-period difference in Section 3 applies to the complex
density with its positive amplitude as the dominating weight. Since
\(h^{7/8} N^{-\nu'}=o(N^{-1/2})\), its area mean is still \(O(N^{-1/2})\).

To transfer this area mean to periodic points, use the public
[weighted periodic equidistribution](weighted_periodic_equidistribution.md)
directly, not an unpublished symbolic anchor. The packet observable
as a function of its initial physical point has \(C^\alpha\) norm at
most \(CN K^L\) for some fixed \(K,\alpha>0\): differentiability of the
conjugacy is unnecessary; each bounded pulse profile after pullback
has a fixed Hölder exponent and composition across \(L\) times costs
only a fixed exponential in \(L\). The difference between the exact
inverse-unstable-multiplier weight and the inverse-fixed-point-determinant
weight is relative \(O(e^{-c m})\), by the two hyperbolic multipliers,
area preservation, and the same bounded geometric mass. The transfer
error is therefore \(O(N K^L e^{-c_\alpha m})\). Choose the fixed
\(\delta\) to absorb all such exponents. This gives the full physical
class estimate with its exact original signs.

The class is nonzero for a nonempty supported word. In the complement
there is a blank interval of length \((1-\delta)m\), which can be
split about its midpoint in the lift. The eigenline estimates then
make \(D_m^{-1}P(S)k\) exponentially small; if the class is zero this
integer lift must vanish. With coefficients bounded by 4, a nonzero
polynomial cannot vanish at \(\lambda\), since \(4/(\lambda-1)<1\)
gives strict leading-digit domination. This verifies that removing
imprimitive or same-orbit roots costs exponentially little by the
guarded-core proof, and proves the assertion for \(A_{\mathrm{pr}}\).
No uniqueness of the signed words representing nonzero displacements
is used.

## 5. One logarithmic blank permits arbitrary other sites
There are constants B,C such that the Section 4 finite conclusion |A(v(w))|+|A_pr(v(w))|≤C N^{-1/2} holds whenever the nonempty circular word w, |r_j|≤4, has **just one** run of at least g=ceil(B log N) consecutive zero sites. All m−g other symbols are arbitrary; no mandatory nonzero guard, no internal blank, no density or short-span restriction. In particular with one fixed blank there are 3^{m−g}−1 distinct nonzero ternary classes for which this holds, sharing the full ternary exponential cardinality rate (NOT a positive fraction of the full group or an absolute bound on the SUM). For a fixed blank, two ternary words have a difference with the same blank and digits at most 2 in magnitude. The midpoint integer-lift and leading-digit argument in Section 4 proves injectivity directly. All are free of N-torsion using the same middle-gap integer bound; for a single bounded word |r_j|≤4 the leading term dominates by λ>5. No solution of the full signed trace problem is asserted.

**Why the exponential-in-length sup factors from Section 4 are avoidable.** Choose any g-long blank, rotate so all occupied sites are in [0,L−1], L=m−g; additional blanks do not matter. Use the zero-h-real fallback of Section 4; it costs O(mh²)≤C/N for the entire exact class *before* any symbolic or geometric approximations. The real/imaginary paired weight after this freezing is the exact finite p₀ half-density ratio with the true imaginary θ_h phase. The p₀ periodic source w₀(z)=exp(S_m p₀(z)) has total Z₀=O(1). The corresponding positive mass equals Σ sqrt(w₀(z)w₀(z+v))≤Z₀ by Cauchy. The β→Gaussian error likewise is per-class exponential by the exact Gaussian formula in the guarded-core proof. Keep θ_h exactly.

Let Z_j=S^j z+η_{j,m} be the moving label with all prior impulses, η_{j,m}=Σ_{i<j}r_i S^{j-i} d_m; use η_{j,∞} with d. Unit local finite→infinite homoclinic difference errors in each *logarithm* (including the N-scaled oscillatory potential) are O((N+1)e^{-cm}) uniformly at all translated G_m points by the centered bilateral comparison in the guarded-core proof, also for bounded r. The incoming offsets satisfy uniformly
  dist(η_{j,m},η_{j,∞})≤C λ^{-m} Σ_{i<j} λ^{j−i} ≤ C' λ^{−(m−j)}.
All infinite local real logs, unscaled quantum phases and unscaled action phases have some fixed Hölder exponent γ>0 on labels, uniformly over the finite digit list and their deterministic translates, the bare circle characters included modulo integers. Therefore, summing REAL log errors and phase distances modulo 2π separately, the total discrepancy is at most ε₁=C(N+1)[m e^{-cm}+λ^{-γg}]. This exploits Σ_{j<L} λ^{-γ(m−j)}≤C λ^{-γg}, not an exponential-in-L sup. Scalar bare rephasings are allowed for a complete fixed class. The difference between products is at most (e^{ε₁}−1+O(ε₁)) times the *positive* finite product. Thus integrating on geometric periodic labels costs O(ε₁) by the displayed Cauchy bound. This already transfers the finite exact bracket to the infinite packet sampled on these same periodic labels, without any condition that L be a small fraction of m.

**Boundary multiplicities under a large mark.** Let E be geometric periodic points on Markov boundaries, which include ones lacking period-m symbolic lifts. weighted_periodic_equidistribution.md, §Section 4.3–5.4 gives Σ_E w₀≤Ce^{-cm}; Appendix III.3 as checked in the source explicitly gives a UNIFORM bound M_* on the size of the coding fibres. Away from E multiplicities are one with a period-preserving lift. Cohomology preserves all periodic weights. On E, the exact finite p₀ product against *any* unit phase has absolute total ≤(Σ_E w₀)^{1/2}(Σ_E w₀(z+v))^{1/2}≤C e^{-cm/2}, since translation permutes G_m. The symbolic boundary sum above the same labels costs at most M_* times this quantity. This argument first uses the genuine finite product then, if needed, the pointwise relative comparison ε₁. No estimate e^{-cm}||F_packet||∞ or measure-zero shortcut. Thus we may evaluate the infinite packet in the full p₀ symbolic periodic partition sum with absolute error O(ε₁+e^{-cm/2}); the periodic *absolute* mass is O(1).

**One long marked cylinder retains relative absolute precision.** On the two-sided code let the central superword contain all positions 0,…,L−1 and both collars of R=floor(g/8) letters. For any two infinite codes agreeing there, their torus labels in frame j are exponentially close in R+min(j,L−1−j); the same is true after adding the deterministic η_{j,∞}. Hence the sum of all local real log errors and of the local phases modulo 2π is bounded by
  ε₂=C(N+1) Σ_{j=0}^{L−1} exp(−c[R+min(j,L−1−j)])≤C'(N+1)e^{-cR}.
All factor norms here are for unscaled logs, not sup norms of a whole product. Choose one representative value F_C per admissible central word C. On each C, the amplitude modulus has multiplicative variation exp(O(ε₂)), and |F−F_C|≤O(ε₂)|F_C| if ε₂≤1/10. The stationary integral of the original absolute infinite packet equals ∫M dy≤1: its θ_h multiplier has modulus one and the p₀ amplitude is the exact physical Jacobian. Thus Σ_C |F_C| μ₀[C]≤exp(Cε₂). The analogous periodic absolute total is O(1) from the geometric comparison just proved, or from the positive relative partition comparison in the next paragraph.

For each of those central words C (length L+2R may be m−O(log N)), the genuine rooted periodic symbolic partition sum satisfies
  Z_m(C)=(1+O(ρ^R)) μ₀[C],    ρ<1,
uniformly in C and its length. Details: choose an anchor word P of length R inside the unused arc; there are two gaps ≥R between P, C, and P at time m since g−2R≥3R, with rounding slack. This periodic-to-line unrolling has pointwise relative error 1+O(ρ^R): w^∞ and w x agree on m+R symbols when x starts with P, so their accumulated difference of m log potentials is O(ρ^R). For the three nonnegative specified words P,C,P in the line, successive peeling across each R gap gives μ[P]^2 μ[C](1+O(ρ^R)) uniformly in lengths, by ||L^n 1_C||_{C^ν}≤C μ[C] for arbitrary n and the Ruelle gap. Sum after dividing by μ[P] over P; Σ μ[P]=1. Only a fixed number of gaps is involved, so nothing like Lρ^R is needed (the latter too could be paid by B). Multiplying each positive formula by the possibly complex F_C costs O(ρ^R)Σ |F_C|μ₀[C]=O(ρ^R), not an exponential times sup F_C. Together with ε₂ this identifies the finite coefficient with the stationary *p₀*, native-θ, infinite mean up to O(mh²+ε₁+ε₂+ρ^R+e^{-c' m}).

Sections 1–3 and the angular correction of Section 4 alone bound the latter by C[N^{-1/2}+h^{7/8}N^{-η}], assuming only sup θ_h=O(h) and bounded C^ν profiles (interpolate to get C^{ν'} small as h^{7/8}, then fixed homoclinic/χ pullback exponent η>0). Choose B large to make ε₁, ε₂ and ρ^R≤N^{-1}; the claimed classwise finite result follows. Primitive/noncyclic exclusions have already-established per-class exponential bound, independent of digit density. No strong staged C^ν real quantum jet or stationary μ_h perturbation is needed for §6.

## Finite reproducibility

The [exact replay](../../computations/verification/replay_physical_packet_cone_20261202.py)
checks 128 rational cone and gradient corners and 66,424 signed-word
degrees, with strict margin \(171/2300\). It does not check the analytic
physical phase or any infinite-time asymptotic estimate.
