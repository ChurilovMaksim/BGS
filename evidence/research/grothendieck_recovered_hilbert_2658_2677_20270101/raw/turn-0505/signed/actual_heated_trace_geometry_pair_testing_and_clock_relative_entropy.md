# The statistical geometry of two genuinely heated deterministic spectra: full testing by a weighted trace distance, and native Shannon/Fisher and clock-relative entropy

Assume the setup of the true deterministic-source theorem `actual_one_step_full_circular_heat_is_trace_ou_at_sharp_exponential_pressure_clock.md` (90863f9a...). All physical heat inputs x may vary with N and are in the common envelope |Tr x^j|≤C a^j, a>1. Work at t≥t₀>2log a. All errors below are absolute o(1), uniform on this time range and over the given envelope unless a smaller range is specified. We use honest positive unitary heat, not additive independent perturbations of the eigenphases. This applies directly to the **unchanged odd-dimensional one-step U_N**, at t≥log(3+2√2). References to the regular-clock thermodynamics use its independent exact source `clock_exact_principal_likelihood_and_all_age_entropy_fisher.md` (725c6394...).

**Testing geometry.** Suppose x and y have matching determinants, not necessarily equal to one, and put

    A_t(x,y)=Σ_{j≥1}|Tr x^j−Tr y^j|²/[j(e^{jt}−1)].

Then for the *entire* unrotated N-particle laws, with probability-TV convention sup_E|P(E)−Q(E)|,

    TV(P_{N,t}^x,P_{N,t}^y)=2Φ(√(A_t(x,y)/2))−1+o(1),
    ∫ sqrt(dP_{N,t}^x dP_{N,t}^y)=exp(−A_t(x,y)/4)+o(1).                         (1)

Thus any pair of such genuine fixed sources is asymptotically indistinguishable by **arbitrary full-spectral tests** iff A_t→0. If determinants differ, the affinity acquires the factor ∫√(h_t(d/d_x)h_t(d/d_y))dd (normalized circle measure), uniformly without a choice of phase cut. The classification is for the raw full observation, not if its orientation is discarded. Every finite menu, or even the entire envelope family as an experiment parametrized by x, is approximated in Le Cam distance by the product of the determinant Brownian circle and independent Gaussian trace channels with their exact source means. Both directions use the same fixed deterministic encoding and inverse on target spectra, independent of x and t. At a positive distance above threshold the trace-space energy A_t can be truncated uniformly to fixed order J with an error O_{a,C,t₀}((a²e^(−t₀))^J).

**Native thermodynamic observables.** Put q_j=e^(−jt), c_j=p_j(x)/√j, and h_∘(t)=∫h_t log h_t. In spacing-one coordinates use relative Fisher I_s with s=Nt/(4π²). Uniformly under the stated assumptions,

    D(P_{N,t}^x||Q_N)=h_∘(t)+Σ_{j≥1}[−log(1−q_j)+q_j(|c_j|²−1)]+o(1),
    N I_s(x)=8π²[−h′_∘(t)+Σ_{j≥1} j q_j(|c_j|²+q_j/(1−q_j))]+o(1).               (2)

For *any* t_N→∞ (even arbitrarily slowly) the leading equivalents, rather than only absolute errors, are

    H_{N,t_N}(x_N)=e^(−t_N)[1+|p₁(x_N)|²+o(1)],
    N I_{s_N}(x_N)=8π²e^(−t_N)[1+|p₁(x_N)|²+o(1)].                                (3)

Finally let b=rotated regular clock, det b arbitrary, N odd. Then the ordinary relative entropy of the native heat against the *other actual finite-N heat law*, not a Gaussian surrogate, obeys

    D(P_{N,t}^x||P_{N,t}^b)=D_circ(h_t(·/d_x)||h_t(·/d_b))
                                 +Σ_{j≥1}|p_j(x)|²/[j(e^{jt}−1)]+o(1).             (4)

When det b=det x this is precisely the trace displacement energy to the zero field: the true clock's p_(rN) aliases are exponentially negligible in (1). For t_N→∞ and matched determinants the stronger conclusion in (4) is D(P^x||P^b)=e^(−t_N)[|p₁(x)|²+o(1)] (additive coefficient error, allowing p₁→0). Unlike total variation, relative entropy is not in general continuous under two approaching L² densities. Formula (4) uses the exact *finite-dimensional clock reference potential* rather than inferring KL by coupling two limit densities.

## Proof

The predecessor provides a parameter-independent ν-measure-preserving invertible coding of the target class (mod null sets) with sourcewise L² error going to zero uniformly in x,t. Therefore the transformed full probability measures are uniformly close in TV to the indicated physical determinant circle law × product complex Gaussians of means ρ_j c_j and covariance 1−q_j, with ρ_j=e^(−jt/2). The map and its inverse are valid Markov kernels for the whole family of source parameters, proving the experiment statement without estimating x. Hellinger continuity follows by the integrated pointwise inequality (√f−√g)²≤|f−g|. The Gaussian-shift log likelihood between two means has law N(A,2A) under the first and N(−A,2A) under the second, where A=A_t(x,y). This can be seen in finitely many coordinates from the real part of a standard complex Gaussian (real variance 1/2); the summable squared displacement gives L² convergence of the centered log series. Its sign is the optimal likelihood-ratio test and its half-exponential moment gives the affinity; this proves (1), including A=0 by continuity and the independent determinant factor. The uniform tail of A uses the two exponential input bounds and q_j/(1−q_j)≤e^(−t₀j)/(1−e^(−t₀)).

For (2), compare f log f under the common target reference using bounded Lipschitz cutoffs, with 0log0=0. The predecessor gives a uniform L² bound for the real and explicit Gaussian rows on any closed region t≥t₁>2log a. Since u log u=o(u²) at infinity, this yields uniform mean continuity of entropy under their L² difference. The entropy of the independent Gaussian product is the sum of its one-coordinate entropies −log(1−q_j)+q_j(|c_j|²−1); monotonicity on increasing product coordinates or absolute summability gives equality. The independent determinant entropy is h_∘. The trace series and its first two t-derivatives have absolute uniform convergence on t≥t₁, by a²e^(−t₁)<1 and the fixed envelope. The circle entropy has bounded second derivative there and tends smoothly to zero as t→∞ from its absolutely convergent Fourier series. At every physical time de Bruijn and monotone Fisher give convex H_{N,t} and derivative H′=−N I_s/(8π²). Choose t₁ between 2log a and t₀. Uniformly for t≥t₀ the left/right difference quotients separated by ε∈(0,t₀−t₁) sandwich the derivative; the explicit entropy's second derivative is uniformly bounded there. Applying the entropy error first then ε↓0 proves the uniform derivative in (2) without differentiating an uncontrolled error.

For the finer large-time scale in (3), write v=e^(−t/2), f−1=v G_N+r. By the predecessor, G_N=2Re(conj(d_x)d_Y+conj(p₁(x))p₁(Y)), E_Q G_N²=2+2|p₁(x)|² for N large, and ||r||₂=O(v^(3/2)) uniformly. E|G_N|⁴≤C using Haar E|p₁|⁴≤2. Thus the family ((f−1)/v)² is uniformly integrable on every sequence N→∞, t_N→∞: it differs in L¹ by o(1) from G_N². For u≥−1 set g(u)=((1+u)log(1+u)−u)/u² with g(0)=1/2 and the continuous endpoint value g(−1)=1. This is bounded on its entire domain. Since f−1→0 in probability, write H/v²=E_Q [((f−1)/v)² g(f−1)] and use UI to obtain half the preceding limiting square norm, giving (3)'s first assertion. Sandwich its derivative at t_N using t_N±ε: the same dimensionwise multiplier 1+|p₁(x_N)|² appears on both sides. Divide by e^(−t_N) before sending ε↓0, using its boundedness and positivity to obtain the displayed second assertion.

For (4), the independently established true clock likelihood at N odd is

    f_t^b(Y)=h_t(d_Y/d_b) φ(e^(−t))^−1
                      exp[−Σ_{j≥1}|p_j(Y)|²/{j(e^{jt}−1)}],   φ(q)=Π_{j≥1}(1−q^j).

The determinant at output under P^x is exactly d_x times wrapped Brownian heat, so its contribution to the cross entropy is an exact scalar integral. At each fixed j, under P^x we have E|p_j(Y)|²/j=(1−q_j)+q_j|c_j|²+o(1), uniformly: apply (1) of the predecessor to the finite target polynomial, whose L²-under-reference norm is uniformly bounded by stable Haar moments, and apply convergence in L⁴ of the encoded reference coordinate with the Gaussian row's uniform L² norm. For all j, including growing orders beyond N, the Haar inequality E_Q|p_j|⁴≤2j² follows by stable symmetric-function norm contraction of p_j² (finite Haar projection deletes Schurs of length>N). Thus under any allowed P^x, E|p_j|²/j≤√2 ||f^x||₂≤C, uniformly over all j,t. The high-j part of the clock potential expectation is O(Σ_{j>J}q_j/(1−q_j)); for the Gaussian expression there is likewise a uniform geometric tail by the envelope. In H(P^x||Q)−E_{P^x}log f_t^b the −log φ and Gaussian determinant contributions cancel, and the per-j sum reduces to q_j|c_j|²/(1−q_j). This proves (4). For its late-time matched-determinant refinement, log φ(e^(−t))=−e^(−t)+O(e^(−2t)); E_{P^x}|p₁|²=1+e^(−t)(|p₁(x)|²−1) exactly from the actual adjoint character. The remaining j≥2 cross terms cost O(e^(−2t)). The circle entropy is e^(−t)+o(e^(−t)) by the same quadratic argument applied to its Fourier expansion. Substituting (3) and matching the determinant cross term gives the last assertion.

**Boundary.** The trace-channel distance in (1) is for equal physical times, full oriented observation and equal determinant for the displayed TV formula. It neither equips unheated spectra with that testing metric nor determines A_t for a hypothetical unknown deterministic comparison without its traces. The only nonsymmetric KL claim between two actual heated spectra in (4) has the *principal clock* as reference; no reverse or arbitrary-reference KL conclusion is inferred from L² convergence alone. No claim concerns the unheated signed BGS remainder or a polynomial-time encoding algorithm.
