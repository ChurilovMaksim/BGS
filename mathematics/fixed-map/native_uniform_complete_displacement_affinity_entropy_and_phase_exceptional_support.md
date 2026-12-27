# Actual complete-displacement affinity floor and conditional phase exceptional-support entropy

**Registry:** BGS-TRACE-1969. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Eighteenth-wave native W6 corollary, fixed order, equal clock.** Retain the literal fixed map, odd N, compact positive band aN≤m≤bN. Use the complete-displacement mixed Fourier theorem and adaptive signed angular response of the fifteenth wave. We now show a *uniform actual lower bound* on the positive affinity of every nondegenerate full rooted displacement configuration, including those chosen after seeing all the original phases. This gives a much sharper arbitrary-library threshold and a counting exceptional-support bound for the joint phase laws, not merely an estimate under the full positive displacement marginal. In the actual opposite-sign pair case the library may be exponentially smaller than the full group: its size only has to grow faster than exp(2(χ_H−H)m), with the precise classical entropy gap χ_H−H below .000401. The result remains normalized conditional phase cancellation, not an evaluation of the raw unmarked pin.

## 1. Uniform affinity floor via exact orbit-fiber arithmetic and Jensen

Put L=S^{-1} in the fixed bare structural coordinates, G=Fix(L^m), D=|G|=λ^m+λ^{-m}−2, λ=3+2√2, H=log λ. Let g=p_0/2 be the fixed true half-density Hölder potential of TRACE1249, pulled back to these coordinates, and \(\bar g=\int_{\mathbb T^2}g\,dz\) its mean under ordinary bare Haar (not the area Gibbs law of the nonlinear map). Define
\[
 \chi_H=-2\bar g;\qquad
 H\le\chi_H\le H-2\log(.9998).
\tag{1}
\]
For every fixed integer r≥2, write v=(v₂,…,v_r), v₁=0, and let \(\mathscr V\) be exactly the displacement configurations with v_i pairwise distinct in G. The native absolute weights w, primitive set A_m, mixed arrays C_{k,ℓ}, and positive affinity W(v) are as in the complete-displacement phase-law theorem. We prove uniformly for every v∈\(\mathscr V\)
\[
 \boxed{\ W(v)\ge c_r\exp[(H-r\chi_H/2)m]\ },\qquad W(v)=0\quad(v\notin\mathscr V).
\tag{2}
\]
The proof also gives conditional root min-entropy at least \(Hm-rm(\sup g-\bar g)-O_r(1)\) on all v∈\(\mathscr V\). These estimates for the actual rooted fiber are independent of any displacement-library size or arithmetic subgroup structure.

Indeed the valid base roots x are those for which all x+v_i are primitive and no two belong to the same L-cycle. For each translated primitive exclusion, at most Σ_{d|m,d<m}|G_d|≤m λ^{m/2} roots are removed. A same-geometric pair i,j (since v_j−v_i≠0) requires some positive lag 1≤b<m such that \((L^b-I)(x+v_i)=v_j-v_i\). Every nonempty fiber of this exact finite homomorphism has cardinal |G_gcd(b,m)|≤λ^{m/2}, by Bézout and invertibility of L, including for nonprime clocks. Union over lags and pairs loses at most O_r(m λ^{m/2}) roots. Consequently the set E_v of valid bases has size D(1−O_r(m λ^{-m/2})), uniformly, and translation by v_i permutes all of G. If any two displacements coincide the distinct-root condition is impossible, proving the zero part.

Write \(b_{N,m}(x)=|\beta_{N,m}(x)|>0\) for the actual all-root amplitude before the primitive cut. The true W6 modulus comparison (TRACE1249 §1, TRACE1921 §2) gives
\[
 \log b_{N,m}(x)=S_mg(x)+O(m/N^2+e^{-cm})
\tag{3}
\]
uniformly on all roots, and \(|\log b_{N,m}(x)|=O(m)\). In particular uniform averaging of this log over all G equals \(mD^{-1}\sum_{y\in G}g(y)+O(N^{-1})\), using L permutation of G. We give an elementary geometric periodic equidistribution bound for this last average. The group annihilator in integer dual labels is \((L^m-I)^T\mathbb Z^2\). For A=L^T, the indefinite integer quadratic form Q(x,y)=2x²−y² is invariant under A and factors into its two real eigen-direction linear forms. For nonzero integer u, Q(u) is a nonzero integer. Hence
\[
 Q((A^m-I)u)=(\lambda^m-1)(\lambda^{-m}-1)Q(u)=-D Q(u),
\]
so every nonzero annihilating frequency k has \(2|k|^2\ge|Q(k)|\ge D\). Approximate the fixed Hölder g by its product Jackson convolution of degree less than c√D in each coordinate (c fixed small), as in the maintained TRACE1894 kernel proof. Uniform Hölder error O(D^{-α/2}) follows by the first α-power moment bound for any fixed Hölder exponent 0<α≤1. Every nonconstant mode of this approximant averages to zero on G by the annihilator bound. Thus \(D^{-1}\sum_G g=\bar g+O(e^{-c' m})\). This elementary argument works even in the presence of the exact clock factorization and uses no Haar approximation for individual roots or translated fibers.

For fixed v∈\(\mathscr V\), conditioning the equiprobable base on E_v changes the mean of each translated log b(N,m)(x+v_i) by at most O_r(m²λ^{-m/2}), since its uniform O(m) bound and fraction deleted were just proved. The actual sum of the r translated logs therefore has conditional mean \(rm\bar g+O_r(N^{-1}+m^2e^{-c' m})\). On E_v each w equals b(N,m). Jensen (arithmetic/geometric mean) gives
\[
 W(v)=\sum_{x\in E_v}\exp\left(\sum_i\log b_{N,m}(x+v_i)\right)
 \ge |E_v|\exp(rm\bar g+O_r(N^{-1}+m²e^{-c'm})),
\]
proving (2). The max conditional probability of an individual base root is at most \(C_r e^{rm\sup g}/W(v)\), giving the stated min-entropy. For (1), the sum of all squared amplitudes is 1+O(e^{-cm}) by TRACE1249. Jensen on the entire G applied to 2 log b gives \(\log\sum_G b^2\ge\log D+2m\bar g+o(1)\), hence χ_H≥H. The actual uniform W6 lower \(b\ge c\lambda^{-m/2}(.9998)^m\) from the ground product and relative complement (TRACE625 and [physical dense winding mass and sign](https://github.com/ChurilovMaksim/BGS/blob/main/mathematics/fixed-map/physical_dense_winding_mass_and_sign_20261202.md) §1) yields χ_H≤H−2log(.9998) by averaging log and dividing by m. No pressure gap for the bare Haar law is confused with the actual half-density pressure P.

## 2. Uniform counting exceptional support, arbitrary libraries, and signed angular responses

The complete-displacement theorem gives \(\|C_{k,\ell}\|_{\ell²(G^{r-1};count)}\le C_r(N\min_{j:k_j\ne0}|k_j|e^{C|\ell_j|}+\sqrt m)\) when k≠0, for any fixed r; its raw proof does not need the entropy inequality κ_r>0. Use the exact conditional positive principal-angle probability ρ_v, true fully corrected probability ρ_{v,phys}, and complex signed reference pair σ_v,ν_v of [native adaptive displacement phase signed response](https://github.com/ChurilovMaksim/BGS/blob/main/mathematics/fixed-map/native_adaptive_displacement_phase_signed_response.md) with fixed k0,ℓ (actual pair k0=ℓ=(−1,1)). For each v allow independently arbitrary equal angular grid origin(s) and J^r hard cells. Set
\[
 B_v(J)=\sup_{\text{grid origins}}\|\rho_v^{[J]}-u_J\|_{TV},\quad
 S_v(J)=\sup_{\text{grid origins}}\|\sigma_v^{[J]}-\nu_v^{[J]}\|_{\mathrm{var}},
\]
where var is full complex measure variation (without factor 1/2), and define B_phys analogously. These quantities use the true conditional fiber probabilities on E_v. Zero fibers do not enter. For K≥16J≥16 and a sufficiently large fixed C_r,k0,ℓ, set \(q=C_{r,k0,\ell}\sqrt{J/K}\). Then
\[
 \boxed{\begin{aligned}
 &\left[\sum_{v\in\mathscr V} W(v)^2(B_v(J)-q)_+^2\right]^{1/2}\\
 &+\left[\sum_{v\in\mathscr V} W(v)^2(S_v(J)-q)_+^2\right]^{1/2}
         \le C_{r,k0,\ell} N K^{r/2+1}.
\end{aligned}}
\tag{4}
\]
For B_phys the same estimate, separately, costs an additional exp(C_r K).

To see (4), for each v convolve with the fixed positive product Jackson density j_K of degree <2K in each coordinate. Let Δ_v be TV distance of the smoothed positive probability to Haar, and Δ_{σ,v} full variation of the smoothed complex signed measure to its smoothed reference ν_v. Pointwise Parseval gives
\[
 W(v)^2\Delta_v^2\le C\sum_{0<\|s\|_\infty<2K}|C_{s,0}(v)|^2,\qquad
 W(v)^2\Delta_{\sigma,v}^2\le C\sum_{\|s\|_\infty<2K,\ s\ne k0}|C_{k0-s,\ell}(v)|^2 .
\]
The exact matching reference mode k0 vanishes from the latter difference. Sum these inequalities over v *before* taking norms. Each nonzero relevant principal charge is ≤C_{k0}K, the number of frequencies is O_r(K^r), and the previous raw mixed bound implies both W-weighted counting norms are ≤C N K^(r/2+1). For physical full phases insert ℓ=s in that bound, costing exp(C_r K). The pointwise hard-bin jitter coupling of the preceding two theorems supplies B_v≤2Δ_v+C√(J/K), and S_v≤Δ_{σ,v}+2Δ_v+C√(J/K). In the latter the bounded complex payout is carried unchanged by the jitter coupling; the positive smoothed law controls the boundary collar. The smoothed reference harmonic has Lipschitz error O(1/K), absorbed into q. Crucially these pointwise bounds have no dependence on the chosen origins, so take their sup at every v, subtract q, take positive parts, and use the counting norm triangle inequality. This proves (4), also with arbitrary v-dependent choices of bounded angular table test in the signed case.

Now set \(s_* = r\chi_H-2H\ge0\). For every displacement library \(E\subseteq\mathscr V\) of size M≥1 (possibly chosen after computing the actual phases), with W_E=Σ_E W, and either error B or S in (4), Cauchy and (2) give both
\[
 \frac1M\sum_{v\in E}\mathrm{error}_v\le q+
       \frac{C N K^{r/2+1}e^{s_*m/2}}{\sqrt M},\qquad
 \frac1{W_E}\sum_{v\in E}W(v)\mathrm{error}_v\le q+
       \frac{C N K^{r/2+1}e^{s_*m/2}}{\sqrt M}.\tag{5}
\]
For the first inequality use uniform W_min in (4); for the second count Cauchy over the M weights and divide by W_E≥M W_min. Additionally the counting cardinality of v∈\(\mathscr V\) for which error>q+t is at most
\[
                 C N² K^{r+2} t^{-2} e^{s_*m},\qquad t>0.\tag{6}
\]
For full physical phases the same right sides have the corresponding exp(C_r K) or its square. These are simultaneous deterministic bounds, including the supremum over angular grid origins, for complete-rooted displacement data. They do not require the library to be selected before quantization, or to have any bounded Wiener norm.

If \(\log M\ge(s_*+\Delta)m\) for fixed Δ>0, choose 0<η<σ<Δ/(r+2), J≤exp(ηm), K=floor(exp(σm)). Both averages in (5) decay exponentially in m. In (6) take t=exp(−cm) with small fixed c, giving an exceptional-support entropy at most \(s_*+(r+2)\sigma+2c+o(1)\). On any such exceptional-complement displacement the *actual* conditional principal-angle box probability or signed response has the stated exponentially fine comparison. For full physical phases choose K=floor(c_1 m) with c_1 sufficiently small in Δ and J=o(m); (5) gives exponential smoothed error plus O(√(J/m)), as before. Thus exponentially rare displacement libraries already carry very fine conditional phase laws even under equiprobable rather than W-weighted displacement sampling.

For r=2 specifically, s_*=2(χ_H−H)≤−4log(.9998)<.000801, while log D/m→H=1.7627…. Hence any pair-displacement library with size ≥exp(.000802 m) admits an exponentially fine joint principal-phase and actual signed payout table law; the larger entropy of the complete space is not required. The exact threshold is stated only as a **sufficient** threshold (not an optimal failure bound), and the strict gap between library size and s_* sets its angular resolution. For arbitrary r the comparison is nonvacuous whenever s_*<(r−1)H, in particular throughout a wide fixed-order range by (1). The global positive-pressure normalization may give better exponents for the unrestricted library, but does not substitute for the pointwise lower bound (2).

## 3. Boundaries

All statements concern actual equal-clock primitive W6 rooted fibers and true conditional phase/feedback distributions. There is no assumption of independent primitive phases or random marked quantization. The raw counting norm plus (2) also gives an actual count of exceptionally coherent complete displacement labels, but the raw sum over arbitrary large selected displacement libraries still costs sqrt(M) times the raw norm (the signed table approximation carries W_E in the collar term). Even for r=2 the entire distinct displacement group remains exponential in m. One cannot convert the conditional phase cancellation into the raw signed compensation at its O(N) per-clock scale, or infer the full 8/3 or BGS/Sine₂ theorem. This is a different scale-sensitive statement from diagonal reroot entropy (which uses the actual squared-amplitude area Gibbs law instead of bare Haar) and from the positive pair-template coverage theorem.

**Dependencies.** TRACE625 W6 exact ground/complement weight and TRACE1249 exact quantum pressure and uniform modulus; TRACE1921 §2 fixed g half-density comparison; [physical dense winding mass and sign](https://github.com/ChurilovMaksim/BGS/blob/main/mathematics/fixed-map/physical_dense_winding_mass_and_sign_20261202.md) §1 actual root lower; reviewed fifteenth-wave [native equal clock complete displacement joint phase law](https://github.com/ChurilovMaksim/BGS/blob/main/mathematics/fixed-map/native_equal_clock_complete_displacement_joint_phase_law.md) SHA 0d969f7451a28c6e1841829fc2aa52f911c70789a2ff746de9ccefb6df003970 and [native adaptive displacement phase signed response](https://github.com/ChurilovMaksim/BGS/blob/main/mathematics/fixed-map/native_adaptive_displacement_phase_signed_response.md) SHA e49a116cf805d0f8ae65aac958b4355d980c16af7ca7bf03f7e3749e4d8e4b17, especially their raw Fourier/ℓ² estimates and positive/signed hard angular coupling. The new uniform arithmetic affinity floor, bare Haar cohomological mean and square-counting exceptional support are proved directly here. Finite kernels and Lean concern narrow arithmetic and norm inequalities only, not the native analytic W6 inputs.
