# An all-source finite-dimensional Gaussian path coupling for true unitary heat, uniformly down to arbitrarily small times

Use **physical** normalized unitary Brownian time t (E B_t=e^(−t/2)I), unnormalized traces T_k(t)=Tr[(B_t x)^k], and empirical moments m_k=T_k/N. The initial unitary x can have any multiplicities and any spectrum, deterministic or random independent of subsequent heat. All estimates below condition on its value. K is fixed; no moment, convergence, tightness, gap, or eigenvector assumptions on x. Negative moments are conjugates, m₀=1. These are global traces, not local spacings.

## Explicit finite algorithm and uniform estimates

For j≤2K compute the finite triangular ODE with the **actual dimensionwise input**, not a putative limiting measure:

    μ_j(0)=m_j(0),       μ'_j=−(j/2)[μ_j+Σ_{l=1}^{j−1} μ_l μ_{j−l}].                 (1)

Write a_k=k/2 and A(v) for the Jacobian of this drift on the first K complex variables, viewed on R^{2K}. Thus (Az)_k=−a_k[z_k+Σ_{l<k}(μ_l z_{k−l}+z_l μ_{k−l})]. Given moments b through order 2K with b₀=1, form the real 2K×2K symmetric matrix G(b) of the bracket having complex conjugate covariance H_{kl}=kl b_{k−l} and nonconjugate covariance P_{kl}=−kl b_{k+l}. Equivalently, if b are circle moments of a measure, this is the real Gram matrix of the vector (i k e^{ikθ})_{k≤K}, splitting into real and imaginary parts. The ODE output has G(μ(v))≥0. Conditional on x, let Z^G solve

    dZ^G=A(v) Z^G dv+G(μ(v))^{1/2} dW_v,       Z^G(0)=0,                        (2)

where W is a standard real 2K-dimensional Brownian motion independent of x. The proxy covariance at each t is C_x(t)=∫₀ᵗ Φ(t,v)G(μ(v))Φ(t,v)ᵀdv, where Φ is the variational propagator of A. These are finite ODEs; they allow singular covariance without an inverse or artificial ellipticity.

**All-source theorem.** For every T<∞ and K there exists on an extension a single coupling through time T such that, for every frozen x and every 0<t≤T,

    [E_x sup_{0≤v≤t} ||T(v)−N μ(v)−Z^G(v)||²]^{1/2}/√t
       ≤ C_{K,T} [t^{1/4}/√N + t^{3/2}/N].                                      (3)

Here vectors in (3) use the first K components. In addition for every R<∞, uniformly for real q with |q|≤R,

    |E_x exp(i q·[T(t)−Nμ(t)]/√t) − exp(−qᵀ C_x(t)q/(2t))|
       ≤ C_{K,T,R} √t/N.                                                           (4)

All constants are independent of N, x and the speed at which t may vanish. These bounds concern the actual dependent trace process, not independent Brownian shifts of eigenangles. The arbitrary-source coupling is allowed to be degenerate; positivity of the covariance is not an ellipticity assertion.

**Native corollary (all odd N, every 0<t≤T).** Freeze the unmodified U_N=e^{iN10⁻⁸⁰A_N}M_N. There is a coupling with independent standard circular complex Brownian motions β_k, independent of the frozen source, giving independent Z_k^0 solving dZ_k^0=−(k/2)Z_k^0 dt+k dβ_k, Z_k^0(0)=0, such that

    [E sup_{0≤v≤t} Σ_{k≤K}|T_k(v)−e^(−kv/2)Tr U_N^k−Z_k^0(v)|²]^{1/2}
         ≤ C_{K,T} √t/N.                                                           (5)

The constant may use the finite family of native fixed-time trace bounds, not a claim of uniformity in K. In particular at **any t_N↓0**, even a bounded, shrinking or super-exponentially small microscopic age Nt_N, the rescaled centered path on [0,1] at physical times t_N w, divided by √t_N, converges to (kβ_k(w))_{k≤K}. The deterministic centers e^(−kt_N w/2)Tr U_N^k need not converge. At bounded nonzero ages the entire path still has the explicit O(N⁻¹) normalized error (5). This does not deconvolve added noise, create randomness in the unheated traces, or prove a microscopic point law.

## Proof of the all-source approximation

The exact matrix Itô equations in these units are dT_k=−a_k[T_k+N⁻¹Σ_{l<k}T_l T_{k−l}]dt+dM_k, with brackets d⟨M_k,bar M_l⟩=kl m_{k−l}dt and d⟨M_k,M_l⟩=−kl m_{k+l}dt. They follow from dB=i dH B−B dt/2, E[dH_{ab}dH_{cd}]=δ_adδ_bc dt/N; cyclic first derivatives give the brackets, contracting two insertions in a trace gives the split. These formulas hold at repeated spectrum. Each real or imaginary component bracket rate is bounded by k². The ODE is triangular, globally defined on [0,T], and its coefficients/solutions are uniformly bounded there by induction from |μ_j(0)|≤1.

Put Z=T−Nμ, first through 2K, and subtract (1). Its linear drift at k is (AZ)_k, and the sole remainder is −(a_k/N)Σ_{l<k}Z_l Z_{k−l}. For every finite p≥2,

    (E_x sup_{v≤t}|Z_j(v)|^p)^{1/p} ≤ C_{j,T,p} √t,        j≤2K.                  (6)

Indeed the bounded-rate martingale integral after multiplication by e^(a_jv) has this estimate by Burkholder–Davis–Gundy. Each lower-index linear contribution has L^p integral norm O_T(t^{3/2}); the nonlinear product contributes O_T(t²/N) by the inductive bounds with exponent 2p and Cauchy–Schwarz. This simultaneous-in-finite-p induction uses only smaller indices. Multiplication back by e^(−a_jv) proves (6) at every t≤T. Hence G(m(v))−G(μ(v)) has conditional L² Hilbert–Schmidt norm ≤C√v/N. For completeness G(μ(v)) is positive semidefinite for every input: repeat the initial spectrum r times in dimension rN, preserving exactly all initial normalized moments. The same ODE applies, and (6) shows that the normalized random trace moments of the repeats converge in L² to μ(v) as r→∞. Their genuine bracket Grams are positive, and the cone is closed. Equivalently one can take a weak limit of circle measures. No inverse moment problem or assumed limiting freeness is needed.

Let M denote the real vector of the martingale components for the first K traces. On an extension with an independent 2K-Brownian motion W', set

    dW=G(m)^{†1/2} dM + (I−P_m)dW',

where †1/2 is the Moore–Penrose inverse of the positive square root and P_m projects onto its range (predictable Borel matrix functions). Its real bracket is I dt, so W is standard Brownian for the enlarged filtration by Lévy's characterization and is independent of the time-zero spectrum. The possibly unbounded pseudoinverse is square-integrable against d⟨M⟩ because G^{†1/2}GG^{†1/2}=P_m. Conversely dM=G(m)^{1/2}dW, since the discarded martingale part has zero bracket. This constructs the required coupling, including singular and varying ranks.

For PSD matrices H,J, ||√H−√J||_{op}≤√||H−J||_{op}. Indeed H≤J+δI implies √H≤√(J+δI)≤√J+√δ I by operator monotonicity of the square root, and interchange H,J. In fixed dimension the squared Hilbert–Schmidt difference is therefore at most 2K||H−J||_{op}. By (6), the square-root-noise mismatch integrated to t has expected quadratic variation O_{K,T}(t^{3/2}/N). The nonlinear forcing has L² norm of its integrated absolute value O_{K,T}(t²/N) by (6) with p=4. Variation of constants, or bounded linear Gronwall with the L² martingale maximal inequality, gives path RMS ≤C(t^{3/4}/√N+t²/N). This proves (3).

For (4) keep the original martingale; variation of constants yields a terminal stochastic integral ∫Φ(t,v)dM_v and error O_{L²,x}(t²/N). Both Φ and its inverse are uniformly bounded on the fixed time interval by bounded drift. In the real projection with integrand qᵀΦ(t,v)/√t, the terminal scalar bracket B is bounded by C_{K,T,R}, and differs in L¹_x from b=qᵀC_x(t)q/t by O_{K,T,R}(√t/N) by (6). The scalar complex exponential martingale gives E_x e^{iA+B/2}=1 for that integral A: the modulus bound by e^{C/2} justifies it directly. Replacing B by b costs O(√t/N); adding back the normalized forcing costs O(t^{3/2}/N), absorbed for t≤T. This proves (4). It also explains why we do not claim a uniform Wasserstein O(1/N) from the characteristic estimate in degenerate cases.

## True native path, not replacement of its initial spectrum

[FM013](../../mathematics/fixed-map/fixed_time_wavepacket_trace_bound.md) proves |Tr U_N^j|≤C_j for each fixed j in every odd dimension at the literal coupling. Apply this through 2K; the finitely many initial dimensions can enlarge the constants. The integrator of (1) gives sup_{v≤T}|μ_j(v)|=O_{K,T}(1/N) by induction. Thus (6) gives sup_{v≤T}||T_j(v)||_{L^p}=O_{K,T,p}(1). Let G_* be the circular independent Gram, i.e. real diagonal with entries k²/2 twice. Uniformly, ||G(m(v))−G_*||_{L²,HS}≤C/N, since m₀=1 exactly and each needed nonzero normalized trace has L² bound O(1/N). For positive definite J and any PSD H the sharper estimate

    ||√H−√J||_HS ≤ ||H−J||_HS /√λ_min(J)

follows by diagonalizing the Sylvester identity √H(√H−√J)+(√H−√J)√J=H−J in the two different eigenbases. Even singular H causes no problem when J=G_*. In the same Brownian W representation the L² maximal error of the stochastic integral versus √G_* dW is O(√t/N), and the actual unnormalized quadratic drift error in the original trace equation is O_{L²}(t/N) since all lower traces are bounded in L⁴. Gronwall (or the integrating factors) proves (5). Brownian scaling of the independent OU path, with its bounded linear drift contributing O(t_N) after normalization on [0,1], proves the tangent claim.

## Exactly which hidden modes obstruct one finite trace family

Suppose only the first K unnormalized initial trace modes are tight, not higher ones. Along any subsequence with a joint limit of those traces X_k and normalized initial m_j(0)→c_j in distribution through 2K, the c_j are zero for 1≤j≤K, and |c_j|≤1 for the remainder. Under this condition (1) through K has μ_j(v)=O_P(1/N); in fact Nμ_j(v)=e^(−jv/2)T_j(0)+o_P(1) uniformly on bounded intervals by the split. For K<j≤2K the quadratic term has at least one lower factor with index ≤K, so μ_j(v)=e^(−jv/2)m_j(0)+o_P(1). The first K linear drift coefficients tend to independent diagonal damping −k/2. Uniform (3), source-measurable covariance continuity, and the independence of W from the source give, at fixed t>0,

    Y_k=e^(−kt/2)X_k+η_k,
    E(η_k bar η_l | X,c)=δ_kl k(1−e^(−kt)),
    E(η_k η_l | X,c)=−kl t e^(−(k+l)t/2) c_{k+l}.                                (7)

The conditional law is centered complex Gaussian interpreted as a real Gaussian. Its nonconjugate covariance is **generally nonzero**: the damping of the hidden field exactly resonates with the two exterior dampings in the time integral, giving the factor t. In particular vanishing of the normalized, not necessarily tight *unnormalized*, modes K<j≤2K suffices for circular independent noise. For deterministic u>0 conditionally on c, this noise is proper exactly when those c_j vanish (the represented sums k+l cover all additional j). The uniform estimate avoids assuming that an arbitrarily dependent initial trace vector and these hidden moments are independent.

This qualification is indispensable even if one sees a seemingly perfect terminal Gaussian. Fix t>0 and 0<c<min(1,1/t). Let X be mean-zero complex Gaussian with E|X|²=1 and EX²=tc, e.g. independent real and imaginary components of variances (1+tc)/2,(1−tc)/2. Realize T_1(0)→X together with m₂(0)→c on odd N as follows. Reserve r_N→∞, r_N=o(N) eigenvalues with N−r_N even. In the remaining even space choose balanced ±1 and ±i pairs, making m₂ of this part converge to c. Their first trace is zero. Use the reserved phases to realize X clipped to |X|≤r_N: any complex number of modulus ≤r_N is a sum of r_N unit phases for integer r_N≥2 (two phases fill the disk of radius 2, and adding phases inductively fills the larger disks). They change m₂ by at most r_N/N. All initial data are chosen independently of the heat. In (7) the c is deterministic, so η is independent of X, and the final first-trace variance is exactly one while its pseudovariance e^(−t)tc−t e^(−t)c vanishes. The terminal first trace converges to a *proper* standard complex Gaussian, yet the initial |X| is not Rayleigh: E|X|⁴=2+(tc)². A uniform common rotation of initial and terminal still leaves this counterexample to **single-mode retrospection**, since modulus is unchanged. This says nothing against the all-orders retrospective theorem: normalized m₂ is visibly not small here.

**Credit and boundary.** Global Gaussian fluctuations of unitary heat, including general trace-polynomial methods, are classical: [Lévy–Maïda, JFA 2010](https://doi.org/10.1016/j.jfa.2010.08.005), [Cébron–Kemp, *Fluctuations of Brownian motions on GL_N*](https://mathweb.ucsd.edu/~tkemp/CeK-Fluctuations.pdf). We claim no priority for a fixed-time CLT in homogeneous starts. The repository's [FLOW006](../../mathematics/fixed-map/quadratic_noise_trace_fluctuations.md) concerns two different auxiliary noise covariances. Here the explicit all-source, all-small-time stable coupling bounds, hidden Hankel covariance, finite-trace counterexample and physical U_N tangent estimate follow from the direct argument. Finite K cannot control BGS-BGS-001 or the signed canonical remainder.
