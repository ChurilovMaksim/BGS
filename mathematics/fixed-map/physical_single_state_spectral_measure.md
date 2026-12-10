# The literal fixed spectrum from one phase-only state in its original position coordinates

**BGS-TRACE-434 (scoped).**

**Scope.** The **original** U=e^{iNτA_N}M_N is fixed, τ=10⁻⁸⁰, N odd. The result is a two-way criterion for its actual local point process, also at coincident eigenangles, not a proof of Sine₂. The only fresh randomness is a common spatial origin and the preparation of a **single pure state**. Neither matrix, its true eigenangles, nor its eigenvectors are sampled from an ensemble. The one-state observable can equivalently be specified by one scalar return sequence, not by N simulated independent states.

**No companion, eigenbasis, or fitted tilt is needed to prepare the state.** By default take v_k=e_k, the physical position coordinates of U; let u_j be any orthonormal eigenbasis of U with angles θ_j in radians. Put D_jk=⟨u_j,v_k⟩, p_jk=|D_jk|² and T=⌊c log N⌋. The actual [native open-chain plane-comb estimate](fixed_power_plane_comb_flatness.md) gives max_xy |(U^r)_xy|≤200^r/√N simultaneously for all r≥1 and odd N sufficiently large; for negative powers use adjoints. Choose c so 200^T/√N≤N^(−η). For **every** normalized eigenstate ψ, including every vector in a repeated eigenspace, and each x,
~~~
 |⟨ψ,e_x⟩|² ≤ || T^(-1)Σ_{h<T} exp(−ihθ_ψ) U^h e_x ||²
             ≤ 1/T + N^(−η) .                                      (0)
~~~
The eigenvector component of the average has unchanged modulus; expand its square and bound the nonzero diagonal powers with |h−k|<T. In fact (0) bounds the full weight of that eigenvalue's projector on e_x. In particular max_jk p_jk≤C/T, uniformly, much stronger than a vanishing fraction of bad eigenstates. Also |tr_N U^d|≤N^(−η) for 1≤|d|≤T, hence the standard degree-T Selberg majorant/minorant of an angular arc A gives #A/N=|A|/(2π)+O(1/T+T N^(−η)), uniformly in its location. For completeness, their means differ from the arc fraction by O(1/T); the majorant and the majorant-minus-minorant are nonnegative, so each nonzero Fourier coefficient is bounded by the appropriate mean. Comparing the ≤2T nonzero Fourier moments yields the stated rank error. No bound of this sort at microscopic arc widths is needed.

**Optional second physical preparation.** One can instead use eigenvectors v_k of the genuine companion V=e^{isA_N}U, s=Nδ, |s|≤B fixed, q=min(s²,1), qT→∞. The [native two-kick individual-state theorem](physical_parametric_eigenstate_line_shape.md), (3), gives N^(-1)Σ_j Σ_k p_jk²≤C/(1+qT), also on each permitted θ-arc. Here uniform-in-every-state delocalization is not claimed. Write Λ=T for position preparation and Λ=qT for this alternative. The weak proof otherwise applies to *any* bases with the corresponding average delocalization. No hypothesis treats the p_jk as independent.

Prepare ξ=(ξ_k) with independent uniform unit complex phases (Steinhaus). Define
~~~
 w=N^(−1/2) Σ_k ξ_k v_k,    Z_j=√N ⟨u_j,w⟩=Σ_k D_jk ξ_k,
 Y_j=|Z_j|²,                  Σ_j Y_j=N exactly.
~~~
In the chosen preparation basis this state has exactly equal moduli; it is **not** a Haar-distributed vector. Write t_j=Nθ_j/(2π) modulo N. Choose X uniform on the circle of length N, independently of ξ. The unweighted and observed measures on the line are
~~~
 X_U^X = Σ_{j,h∈ℤ} δ_{t_j−X+hN},        W_w^X= Σ_{j,h∈ℤ} Y_j δ_{t_j−X+hN},
~~~
where in both sums j=1,…,N and only h ranges over all integers. The physical scalar sequence ⟨w,U^m w⟩, m∈ℤ, is the Fourier record of (1/N)Σ_j Y_j δ_{θ_j}; equal eigenangles require only their grouped weight for this observable. This is not a finite short-clock reconstruction claim.

### Invertible local weak law, for one preparation

For each compactly supported continuous f≥0, with E_X averaging **only** the origin, the following difference tends to zero in probability (indeed in L²) over ξ:
~~~
 E_X exp[−W_w^X(f)] − E_X exp[−X_U^X(log(1+f))] → 0.                 (1)
~~~
For the position preparation the same finite-label limit holds even in a prescribed rare microscopic window containing any fixed number of states, since every row is good. The origin-averaged one-state inference is the separate concentration assertion below. The matrix size tends to infinity; the same w is used for every origin and every spectral label. The conclusion also holds along **any prescribed sequence** of angular arcs for the common origin of widths w_N T→∞, uniformly in their prescribed positions (not one simultaneous maximum over all arcs after drawing w).

Hence, for any locally finite reference point process X*, the true local laws tend weakly to X* if and only if the conditional-on-w local laws of the positive measure W_w converge weakly in probability to X* with independent mean-one exponential masses on its labels. To invert use f=exp(g)−1 for each g≥0 in C_c; its compact support and boundedness are preserved. Indeed the Laplace functional after independent exponential marking is L_X(log(1+f)). Countable determining nonnegative smooth tests and the usual tightness of finite masses on each compact suffice for the measure-valued formulation. For the unconditioned origin first intensities of both measures equal Lebesgue measure exactly even for each w (ΣY_j=N). For the restricted-origin statement, tightness in probability over w follows by the mean rank bound below and Markov. Multiplicities pose no problem: at a repeated phase the limiting weight is the sum of as many independent exponentials as there are labels there. This is a genuine weak criterion for the Sine₂ law or any other candidate; the criterion's input about the one-state long record has not been evaluated. There is no claim of almost-sure convergence along every full dimension sequence.

### Why independent exponential marks appear without randomizing the spectrum

For positions all rows are good, max_{jk}|D_jk|≤C/√T by (0). For the optional companion set r_j=Σ_k p_jk², calling good those rows with r_j≤(qT)^(-1/2). Its bad fraction is O((qT)^(-1/2)), globally and in each allowed arc. Each good row there has max_k|D_jk|≤r_j^(1/4)→0. For any fixed h and h distinct good rows the vector (Z_j) converges in law to h independent standard circular complex Gaussians, **uniformly** over the choices. To see it, take an arbitrary real linear combination of real and imaginary parts. Its independent scalar summands are bounded by C_h max_good |D_jk|; the mean is zero, the variance is exactly the corresponding circular-Gaussian variance by D D*=I and E ξ_k²=0. Lindeberg's theorem and Cramér–Wold apply to any sequence of choices (zero direction is trivial). This proves uniform sequential convergence. Consequently their Y's converge jointly to independent Exp(1) marks. For every integer h≥1,
~~~
 E Y_j^h = E|Σ_k D_jk ξ_k|^(2h) ≤ h! (Σ_k|D_jk|²)^h=h!;
~~~
expand the two powers and group common multisets: the squared multinomial coefficient is at most h! times a single multinomial. Hölder gives uniform bounded moments for products of any fixed number of marks. Finite-row convergence therefore also holds for fixed polynomial moments. It is not a statement that all N weights are independent (their sum is N).

For f supported in [−R,R], the expected unweighted number in that compact is 2R. The probability of seeing even one bad row is at most 2R times its overall fraction. For the arc-origin version, a participating row must be in the origin arc enlarged by 2π R/N on both sides. The actual rank estimate gives O(N(w_N+1/T)) there and the localized IPR count gives the bad fraction just stated. The conditional probability of hitting any specified row is ≤C_R/(Nw_N). Thus the expected number is uniformly bounded and the bad-hit probability is o(1) in this case too. Truncate the number of labels at fixed K, then let K grow; by Markov this costs O_R(1/K). For any remaining window the row-vector CLT applies. Its exponential test has coefficients f(t_j−X+hN) in a compact set; convergence is uniform also in these coefficients, by passing to a convergent subsequence or the uniform first moments. The expectation over the preparation equals the exponential-mark product to o(1), after averaging origins.

For the **one-state** assertion, condition on two independent origins in the same allowed arc (or the full circle). Their radius-R windows intersect with probability O_R(1/(Nw_N)), or O_R(1/N) in the full circle. Otherwise the two finite good lists have disjoint labels and the same joint CLT applies to their union. It factors the joint limiting Laplace test, with error uniform for counts≤K and the same bad/truncation bounds on their complements. The variance over ξ of the origin-averaged Laplace statistic therefore tends to zero. This proves (1); no uniform integrability of an unweighted second or higher occupancy moment is used.

For all fixed correlation orders, including possible escape of the top moment under weak convergence, see [the separate moment theorem](physical_single_state_correlation_hierarchy.md). For explicit original pair/form-factor scales see [the calibrated pair readout](physical_single_state_pair_readout.md).
