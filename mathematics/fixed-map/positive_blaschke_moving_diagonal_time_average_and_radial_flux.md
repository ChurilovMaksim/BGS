# Complete heated trace deficit as a moving Blaschke probability balance, uniform microscopic time-average cap, and radial projection flux

**Scope.** Exact identities and uniform estimates for arbitrary deterministic N×N unitary spectra, including multiplicities, thus the literal fixed native odd-dimensional family. Circular Dyson heat normalized E B_t=e^{-t/2}I; unfolded microscopic s means t=4π²s/N. No direct original/native fixed-s weak Sine₂, fourth-count UI, pair J₂, or all-clock trace law is proved. We obtain a uniform positive time-averaged Fourier-energy budget, a precise positive moving-projector reformulation and its limitation, and a companion time-mixture retrospective theorem conditional on actual mixture Sine₂. The latter uses the independently audited fixed-positive-time retrospective theorem and backward count-moment transfer; no stochastic replacement of the physical pin is made.

## 1. Exact whole heated character grouping in ordinary positive Blaschke coefficients

The complete global lower/upper anti-reciprocal polynomial identity (`native_global_secular_gram_anti_reflection_deficit.md`, its exact rational mixed-hook character companion and Casimir shell theorem) yields for any compact clock weight w on positive t, writing h=N−1, κ=4π²s and t_p=e^{κ p/N²},

  D_{N,w}(s):=V_{N,w}(s)−N^-2Σ_m w(m/N)min(m,N)
     =N^-2 Σ_p w(p/N)e^{-κp(p+h)/N²}P_p(t_p,t_p),
  V_{N,w}(s)=N^-2 Σ_m w(m/N) E|Tr(B_{4π²s/N}U)^m|².

Here P_p=[x^p]P_N is the exact pole-removed polynomial in the cited identity, not a primitive-marker approximation. For completeness use D(z)=det(I−zU), D(uT)/D(u)=Σ F_p(T)u^p, and actual origin Z=Σ x^p F_p(T)overline(F_p)(T'), R=(1−xT)(1−xT')/[(1−x)(1−xTT')], A=(1−T)(1−T'). Then

 (Z/R−1)/A=(Z−1)/A−x Z/[(1−xT)(1−xT')],
 P_N=(Z/R−1)/A+x^{N+1}(TT')^N/[(1−xT)(1−xT')].

At T=T'=t>1 real, finite coefficients give exactly

 P_p(t,t)=|F_p(t)|²/(1−t)²
            −Σ_{k<p}(p−k)t^{p−1−k}|F_k(t)|²
            +1_{p>N}(p−N)t^{p+N−1}.

At κ=0 the quotient uses its removable derivative. The first displayed heat grouping follows from lower p,L and reflected upper q=p+h−L carrying opposite coefficient and identical Casimir 2p q, hence symmetric heat e^{-κpq/N²}; no truncation of the rational character law is used. It applies for arbitrary positive clocks, not only above N.

Let B_{N,a}(z)=D_r^*(z)/D_r(z), D_r(z)=D(e^{-a/N}z), and β_k(a) its analytic Taylor coefficients. It is the true finite Blaschke product of degree N. From self-reciprocity, up to a constant unit phase,

 B_{N,a}(z)=e^{-a}D(e^{a/N}z)/D(e^{-a/N}z),
 |β_k(a)|²=e^{-2a}e^{-2ak/N}|F_k(e^{2a/N})|².

Boundary modulus one gives Σ_k|β_k|²=1 by Parseval. The real phase lift has winding N, so applying Parseval to its boundary angular derivative gives Σ_k k|β_k|²=N (the Taylor series extends beyond the closed disk for fixed N,a>0, justifying all operations). These are exact probabilities with exact mean degree N. At the moving height a_p=κ p/(2N)=2π²s p/N, t_p=e^{2a_p/N}, substitute into the global heat grouping. The cancellation of heat and radial exponents is exact:

 e^{-κp(p+h)/N²}|F_p(t_p)|²=t_p |β_p(a_p)|²,
 e^{-κp(p+h)/N²}t_p^{p−1−k}|F_k(t_p)|²=|β_k(a_p)|²,
 e^{-κp(p+h)/N²}(p−N)t_p^{p+N−1}=p−N.

Thus for every s>0

 D_{N,w}(s)=N^-2 Σ_p w(p/N) [ |β_p(a_p)|²/(4 sinh²(a_p/N))
                  −Σ_{k<p}(p−k)|β_k(a_p)|² +(p−N)_+ ].          (1)

Since min(p,N)+(p−N)_+=p and Σ|β_k|²=1, Σ k|β_k|²=N, equivalently

 V_{N,w}(s)=N^-2 Σ_p w(p/N)[ |β_p(a_p)|²/(4 sinh²(a_p/N)) + p−Σ_{k<p}(p−k)|β_k(a_p)|²],  (2)
 D_{N,w}(s)=N^-2 Σ_p w(p/N)[ |β_p(a_p)|²/(4 sinh²(a_p/N)) −Σ_{k>p}(k−p)|β_k(a_p)|² +(N−p)_+ ].  (3)

For the canonical w supported above one, (3) is exactly the balance of a moving-height, moving-index one-site probability and its integrated survival tail, with no remaining signed coefficient convolution. The unknown diagonal values are not implied by weak convergence of the fixed-a Fourier probabilities: the radial parameter varies with p. This exact positive representation is valid also at repeated roots by Blaschke construction and the earlier finite character identities.

## 2. Uniform microscopic time-average energy bound (unconditional)

Fix w≥0, bounded compact support in [u_0,u_1]⊂(0,∞). For every N (at least N≥2 where the character notation is needed) and s>0, (2), nonnegativity and N sinh(a/N)≥a give

 0≤V_{N,w}(s) ≤ C_w + (||w||∞/4) Σ_{u_0≤p/N≤u_1} a_p^-2 |β_p(a_p)|²,  (4)

where C_w uniform N bounds N^-2 Σ_p w(p/N)p (number of active p ≤(u_1−u_0)N+1). The actual local trace energy is nonnegative by definition; the inequality does not take absolute values of its character coefficients. For 0<s₀<s₁<∞, substitute a=2π² s p/N, ds=N da/(2π²p). Then since p/N≥u_0,

 ∫_{s₀}^{s₁} Σ_{p band} |β_p(a_p)|² ds
   ≤ (2π²u_0)^-1 ∫_{2π²s₀u_0}^{2π²s₁u_1} Σ_{p≥0}|β_p(a)|² da
   = (s₁u_1−s₀u_0)/u_0.

Use a_p≥2π²s₀u_0 in (4). It follows that

  sup_{N,U} ∫_{s₀}^{s₁} V_{N,w}(s) ds ≤ C_{w,s₀,s₁}<∞.          (5)

The constant is uniform over all spectra and N. We have also

  sup_{N,U} ∫_0^S s² V_{N,w}(s)ds ≤ C_w(S³+S),                  (6)

because s²/a_p²=(2π² p/N)^−2≤(2π²u_0)^−2 and the same change of variables integrates from 0 to 2π²Su_1. The endpoint s=0 is measure-zero; for every fixed N the original heat is continuous there. In particular the averaged canonical discrepancy has uniformly bounded absolute integral on compact positive s intervals, as its reference bounded. This is a genuine unconditional time-averaged microscopic bound, not a pointwise upper bound on the actual native value at a prescribed s. It does not imply local-count UI: low frequencies near zero and very slowly varying local density components are not controlled. Large initial clusters can produce broad dense regions under fixed time even while high-pass fluctuation tests are small.

Optional extension to decaying weights: suppose w≥0 is continuous with w(t)≤C min(t^{1+δ},(1+t)^−2) for some δ>0. The reference term in (4), replaced by N^-2Σ p w(p/N), would not be summably bounded for t^-2, so either require faster decay O(t^{-2−ε}) or use (3) with the actual min(p,N) reference and (N−p)_+ contribution instead. The latter gives upper reference N^-2Σ [min(p,N)+(N−p)_+] w(p/N), uniformly bounded for O(t^-2). For b₀≤s≤b₁, changing to height a shows positive term integral ≤C∫_0∞ a^-2 sup_{t∈[a/(2π²b₁),a/(2π²b₀)]}w(t)/t · Σ_{p≥1}|β_p(a)|² da. At small a, Σ_{p≥1}|β_p(a)|²=1−e^-2a≤2a and w(t)/t=O(a^δ), giving integrable a^{δ−1}; at infinity total mass≤1 and decay suffices. Thus (5) holds also for e.g. w(t)=t² e^-2ct, c>0 (the time-averaged variance of a Poisson-smoothed density derivative, with fixed Fourier constants). Here noncompact weights can first be truncated to compact intervals and then passed by monotone convergence of positive energy and uniform bounds. Ordinary Poisson-smoothed count variance uses weight nonvanishing at zero and is not included.

## 3. Exact model-space radial flux / convex order and a precise limitation

For each a>0, let P_a be the orthogonal projection in H² identified with ℓ²(k≥0) onto the rank-N model space K_{B_{N,a}}=H²⊖B_{N,a}H². Its kernel is the exact maintained Schur--Cauchy occupation kernel, including repeats,

 (P_a)_{ij}=δ_{ij}−Σ_{l=0}^{min(i,j)}β_{i−l}(a) overline{β_{j−l}(a)}.

In particular Q_j(a)=(P_a)_{jj}=Σ_{k>j}|β_k(a)|². Put S_p(a)=Tr(1_{k≥p} P_a)=Σ_{j≥p}Q_j(a)=Σ_{k>p}(k−p)|β_k(a)|². Then |β_p(a)|²=Q_{p−1}−Q_p=S_{p−1}−2S_p+S_{p+1}. The moving-height heated discrepancy (3) becomes a discrete second-difference of this positive integrated occupation tail at a_p, opposed to the same S_p, plus explicit short-clock constant.

Let K=diag(k) on ℓ². For simple roots the model space is spanned by geometric coordinate vectors (e^{-a k/N}u_j^k)_{k≥0}; for repeated roots use the usual derivative kernels, equivalently these geometric sequences multiplied by k-polynomials of degrees less than multiplicity. Therefore for any reference a₀>0 the range is exactly e^{-(a−a₀)K/N} applied to the old finite-dimensional range; for a<a₀ this possibly unbounded ambient operator is well-defined on that range because every column has geometric decay and a>0. Choose a smooth full-column-rank frame W_a with W'_a=−K W_a/N (polynomial basis avoids a harmless scalar derivative factor). Then P_a=W_a(W_a^* W_a)^−1W_a^* differentiable in trace norm on every compact positive height interval, with K applied to its range finite rank and finite trace norms. Differentiating P_a W_a=W_a, idempotency and self-adjointness gives exact

 ∂_a P_a=−[(I−P_a)K P_a+P_a K(I−P_a)]/N.

Taking diagonal and using projection row norm Σ_j|P_ij|²=P_ii yields

 ∂_a Q_i=−(2/N)Σ_j (i−j)|P_ij|².

Hence

 ∂_a S_p=−(2/N)Σ_{i≥p,j<p}(i−j)|P_ij|²≤0.                  (7)

Upper/upper summands cancel pairwise by Hermitian symmetry. All weighted sums absolutely converge, since Σ_i i P_ii<∞ on compact positive a (finite model rank with geometric-polynomial coefficient decay; equivalently the finite Schur size mean). Thus trace differentiation and cancellation are legitimate, not formal infinite matrix operations. The degree probability μ_a=Σ|β_k(a)|²δ_{k/N} has mean1 and E(Y_a−p/N)_+=S_p/N decreasing in a. For arbitrary real thresholds interpolate linearly between grid points, so the exact degree distribution contracts in the standard convex order with increasing inward height a. This statement concerns this auxiliary genuine Blaschke probability, not a direct motion of the physical roots.

However the integrated-tail monotonicity (7) and mean1 do not by themselves bound the moving diagonal in (1). An explicit abstract comparator on the same integer grid: for t=p/N∈[5/4,7/4], prescribe ν_{a_p}=(1/2)δ_0+(1/4)δ_t+(1/4)δ_{4−t}. Its mean is exactly1. As p and a_p increase, the two upper atoms move toward common center 2; for every convex φ, φ(t)+φ(4−t) decreases on t<2. Thus all stop-loss tails contract. Linear interpolation of consecutive measures preserves this convex ordering. Yet ν_{a_p}({p/N})=1/4 at every p, with moving diagonal sum Θ(N). This is not a Blaschke probability sequence or a native counterexample; it proves only that (7) as a monotonic scalar statement, even with exact grid and mean, is insufficient for the desired diagonal estimate. Individual occupations Q_j are not asserted monotone in a (even elementary finite Blaschke examples may increase before decaying). A stronger actual special projection estimate or signed cancellation remains necessary.

## 4. Retrospective removal from a positive-time mixture of heated weak laws

Let the starting spectra be any deterministic U_N, or random spectra by conditioning. Fix a compact nondegenerate interval [s₀,s₁]⊂[0,∞), s₁>s₀. Let μ_{N,s} be the uniformly rooted heat marginal at microscopic time s (normalized 4π²s/N). Suppose the positive time mixture

   (s₁−s₀)^-1 ∫_{s₀}^{s₁} μ_{N,s} ds ⇒ Sine₂.                 (8)

Then the initial weak common-origin law also converges to Sine₂. This is weaker than assuming a specified heated fixed-s law in advance; it is not a claim that arbitrary time mixtures preserve microscopic law or that a different target is extreme.

Proof: the previously audited dimension-free bounded Laplace heat modulus |P_hF_{N,f}−F_{N,f}|≤C_f√h gives equicontinuity for every fixed nonnegative smooth compact Laplace test over all s∈[0,s₁], by conditioning at the earlier time. Exact unit intensity gives uniform tightness. Rational-time diagonal extraction, countably many determining Laplace tests and equicontinuity give, from every subsequence, a further subsequence converging at every s to a weakly continuous family μ_s. These laws are all stationary, intensity≤1. For bounded continuous Laplace tests, dominated convergence in s implies average of μ_s over [s₀,s₁] equals Sine₂, by (8).

We need extremality of Sine among stationary laws; a direct argument using only compact Laplace tests suffices. For F(ξ)=exp(−〈f,ξ〉) with f≥0 smooth compact, the Sine covariance of F at two origins separated by x tends to zero as |x|→∞. Indeed for large separation the two supports are disjoint, joint Laplace Fredholm expansion has off-block sine kernel entries tending to zero uniformly (|sin πd/(πd)|≤1/(π|d|)). For each fixed determinant order its terms converge to the block determinant product, whose series factorizes; Hadamard gives a summable majorant k^{k/2} (total support length)^k/k! in the Fredholm expansion, since sine entries bounded by one. Thus covariance tends zero. Stationarity gives Var_Sine(A_T F)→0 for spatial average A_T F=T^-1∫₀^T F(τ_x ξ)dx, by the Cesàro integral of this bounded covariance, and mean E_Sine F.

For each s stationarity of μ_s gives E_{μ_s} A_T F=E_{μ_s}F. Apply Jensen and the exact limiting mixture:

 (s₁−s₀)^-1 ∫_{s₀}^{s₁}|E_{μ_s}F−E_Sine F|² ds
     ≤ E_Sine |A_T F−E_Sine F|² →0.

Countably many determining F imply μ_s=Sine₂ for almost every s in the interval; weak continuity then gives it for every s there. Since the subsequence was arbitrary, for any fixed positive s∈[s₀,s₁] the full heated sequence converges to Sine₂. Apply the already independently audited fixed-positive-microscopic-time retrospective Sine₂ theorem (principal corrected source SHA f2cadd8fdca6e792165a3aff375f9e8949450907221d4c0e390d790e58da1248) to obtain the initial weak law. The proof explicitly uses ergodicity of the target as verified by its Laplace mixing, not false general injectivity of mixture over arbitrary stationary laws.

### Time-mixture fourth-count UI transfers original pair UI

If in addition to (8), the mixed-time fourth powers of unit-window counts satisfy

 lim_{R→∞} limsup_{N→∞} (s₁−s₀)^-1 ∫_{s₀}^{s₁} E_{μ_{N,s}}[C_1^4 1_{C_1≥R}] ds=0,

then original unit-window second-count UI follows. Indeed the separately audited finite-N backward cluster moment comparison gives, uniformly 0≤s≤s₁ and large N,

 E_{μ_{N,0}}[C_1² 1_{C_1≥R}]≤C_{s₁} E_{μ_{N,s}}[C_1^4 1_{C_1≥c_{s₁}√R}].

Its layer-cake proof uses the deterministic block variance bound, the final window length O_{s₁}(√r), partition into O_{s₁}(√r) unit bins and the resulting one-count tail comparison P(C₀≥r)≤C r^-1/2 E[C_s 1_{C_s≥c√r}]; constants uniform across the interval, valid after conditioning on random initial spectra as well. Integrate in s and apply the assumed mixed fourth UI. Original weak Sine from (8) plus original second UI gives canonical squared pulse UI (summable inverse-square weights over unit bins and Minkowski L² tail), so V_N→8/3, hence J₂→−4/3 for the literal model with its exact matched/unmatched canonical identity. This is conditional; neither (8) nor the mixed fourth UI is established at the actual native pin. In particular the uniform time-averaged high-pass/derivative energy cap (5)–(6) does not imply either, and no pointwise or count UI inference from that cap is claimed.

## Verification boundaries
The exact finite heat-character grouping and anti-reciprocal/R pole correction are prior independently checked native algebra (and hold all unitary spectra); the normalized Blaschke inner norm/degree identities are ordinary Parseval and winding. The model-space kernel is the established exact Schur–Cauchy projection. New ingredients in this companion are the complete moving-degree simplification (1)–(3), unconditional time-average integral estimate including vanishing-low-clock weights, radial finite-rank projection flux calculation, convex-order limitation and precise ergodic time-mixture removal. No claim is made of a first-ever mathematical observation about contractive projection flows, model spaces, or ergodicity. All scope is for bounded weak law unless an explicit moment hypothesis is stated.

## 5. Original weak Sine₂ alone fixes the positive-time AVERAGED heated high-pass pair energy (no pair UI)

There is a useful exact converse direction to interpreting time mixture. Assume only that the original uniformly rooted weak law tends to Sine₂; no fourth/second count UI and no ordinary unheated pair equality is assumed. Then for every fixed positive interval 0<s₀<s₁ and every nonnegative bounded continuous compact clock weight supported in (0,∞),

  ∫_{s₀}^{s₁} V_{N,w}(s) ds → (s₁−s₀)∫₀∞ w(t)min(t,1) dt.     (9)

The proof uses positive fixed-height degree probabilities and exact moving-height reparametrization, not a differentiation of a weak law. It thus differs from pointwise-in-s heat pair claims and does not imply unheated original pair UI.

For each real h>0, ν_{N,h}=Σ|β_k(h)|²δ_{k/N} is the ordinary Blaschke degree probability. Its Laplace at any b>0 is Z_N(h,b) by the exact coefficient normalization of §1. For b>h this is the bounded physical positive ratio at amplitudes h,b, hence original weak Sine₂ gives convergence by inverse-square tails and exact first intensity. For 0<b<h the exact self-inversive identity gives Z_N(h,b)=Z_N(b,h): the numerator radius e^{(h−b)/N}>1 is reflected, and its modulus factor e^{2(h−b)} changes the normalization e^-2h to e^-2b. At b=h both formulas continuous; one could rely on the already established one-radius Blaschke spectral criterion, which gives weak degree convergence at every fixed h with no pair UI. More explicitly the exact finite CUE ratio formula yields limiting Laplace transform (parameter 2b)

 L_h(b)=e^{-2h}+h² (e^{-2h}−e^{-2b})/(b²−h²), b>0,

with removable b=h. This is the same analytic expression from either swapped pair. Its normalized probability is explicitly

  ν_h = e^{-2h}δ_0 + 1_{0<y<1} 2h e^{-2h}sinh(2hy) dy
                   + 1_{y≥1} 2h sinh(2h)e^{-2hy} dy.             (10)

To verify, partial fractions h²/(b²−h²)=h/2[(b−h)^-1−(b+h)^-1] and integration of exponentials for b>h give exactly the Laplace transform in (10), then analytic equality for all b>0. All density factors nonnegative; its integral plus atom is 1. Its mean is 1, either directly by integration or derivative L_h'(0)=−2 (when b↓0 use swapped formula L_h=e^-2b[1+O(b²)]). It has no positive atoms, in particular none at moving band edges. Finite ν_N,h have exact mean 1; therefore the weak probability convergence is also first-moment convergence and W₁ UI (alternatively the earlier theorem B derives this from intensity preservation). Identical weak probability/first mean convergence holds for the expected degree probability under Haar spectra by the exact finite CUE ratio benchmark. No finite higher degree moment bound is needed.

For the positive term in (1), change h=2π²s p/N exactly as in §2. With t=p/N, its time integral is

 ∫_{h_min}^{h_max} [1/(4N² sinh²(h/N))] Σ_p |β_p(h)|² [w(t)/(2π²t)]
        1_{s₀≤h/(2π²t)≤s₁} dh,

where h_min=2π²s₀u_0>0, h_max=2π²s₁u_1, and w supported [u_0,u_1]. The scalar prefactor converges uniformly to 1/(4h²). At each fixed h, the bracket is a bounded test of ν_N,h, whose only possible discontinuities are the two positive interval edges t=h/(2π²s_i). Formula (10) has no atoms there, so weak convergence suffices. The exact probability mass one, h compact away 0 and fixed clock support dominate the integral. The limiting positive term is thus identical for the native hypothesized weak-Sine sequence and for Haar expectation.

For the negative term use (3): N^-2 Σ_p w(t)Σ_{k>p}(k−p)|β_k(a_p)|²=N^-1 Σ_p w(t) E_{ν_{N,a_p}}[(Y−t)_+]. Change h as above; its time integral is

 ∫_{h_min}^{h_max} (1/N)Σ_p [w(t)/(2π²t)] 1_{s₀≤h/(2π²t)≤s₁}
                       E_{ν_{N,h}}[(Y−t)_+] dh.

For each fixed h, W₁ convergence gives uniform t-convergence of stop-loss functions (their dependence on Y is 1-Lipschitz), and the Riemann sum of the limiting continuous-in-t function with only the interval-edge jumps converges. Stop-loss ≤E Y=1 supplies an h-independent bound. (Equivalently the lower-tail term of (1) is bounded by t and passes even by ordinary weak probability convergence.) The universal/reference constants are independent of U. Thus integrated heated discrepancy has the same limit as under Haar heat, where it is exactly zero for each N by stationarity. This proves (9). All variable-height sums have been handled by the continuous change of variables, not by an unjustified interchange of limits along the diagonal p/N.

The same result extends by truncation to the derivative weights of §2 (w(t)=O(t^{1+δ}) at zero and decaying at infinity), since the integral proof there bounds the omitted small/large frequency portions uniformly and they tend to zero. A weighted time average including the endpoint s=0 with weight s² is also possible by first cutting off s≤ε and using (6) to bound that part by O_w(ε³+ε), then letting ε↓0. Unweighted integration down to zero is not asserted.

Combining (9) with §4, hypothetical heated weak Sine₂ for a time mixture (8) alone already enforces the time-averaged heated high-pass pair value. It still does NOT prove unheated pair UI/J₂ or local count UI, nor pointwise fixed-s pair energy convergence. The stronger conditional moment transfer in §4 is separate. This does not evaluate the actual native time-mixture weak law, which remains a decisive missing premise.

### Native signed-average requirement under the hypothetical weak time mixture alone

On the exact native tower, combine (8) with (9) at the canonical w and the separately audited complete W6 raw global formula (9) of `native_fixed_micro_heat_lower_calendar_signed_reversal.md`. Its matched light/heavy truncation error O_s(1/N) is uniform over this compact positive s interval (bounded κ and degree), and its universal raw pole-tail contribution is heat-independent +4/3. Consequently, if the actual heated weak time mixture were Sine₂, the complete raw unmatched variable-contrast signed sum would necessarily satisfy

 (s₁−s₀)^-1 ∫_{s₀}^{s₁} N^-2 Σ_p w(p/N)e^{-κp(p+N−1)/N²} C_un,p(t_p,t_p) ds → −4/3.

This implication does not need the additional fourth-count UI: (9) already fixes the averaged heated high-pass target from original weak Sine obtained via the time-mixture retrospective theorem. The lower-channel grouped signed sum likewise must average to zero. The earlier conditional limiting TWO-SINGLE sign measures rely on the original full ramp/plateau, which needs separate original pair UI (e.g. mixed fourth UI); weak mixture alone does not furnish that. The actual averaged signed sum above is not evaluated here.
