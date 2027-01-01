# Running-average covariance layers retain all earlier independent Lie brackets with only linear dominance loss

**Status.** Addendum to the growing common-tangent source bc4b3213, the dimension-free Wick refinement f7242659, and the explicit polylog genuine dispersion law dcf79723. The half-mixture covariance recurrence unnecessarily incurs exponential dominance loss 2^m. A true running average retains every previously propagated covariance with weight at least 1/(m+2), and its deterministic Ward/near-invariance/operator-norm recurrences accumulate only a harmonic product. This allows substantially deeper growing independent Lie covariance layers, **polynomial in N when the true dispersion constant has a fixed positive lower bound**, while retaining one common small native tangent for every prior layer and cross bracket at power accuracy. The literal new lower proved in dcf79723 is polylogarithmic, not constant; the quantitative unconditional layer count here is at least c log N/log log N. No rank amplification beyond N or unheated Sine2 follows.

## 1. Running average and harmonic recurrence

Keep the same actual initial normalized curvature prefix covariance Y0 as bc4b3213, trace one, flat matrix second moment S0=I+o(N^-9), h0(x)<=C log N N^-1/4 under the true common physical label law and actual integrated Ward E0<=N^-3/4+o. The true dispersion law can now be taken to be the single explicit polylog law of dcf79723, with fixed positive mass in the genuine common law nu, along with strong actual broad design h. Equivalently rebuild the initial auxiliary diffusions with that fixed mixture; all original physical error bounds apply to its actual polynomial labels and bounded effective word length. Thus κ_N>=c(log(2N))^-B for one fixed B, and all prior law-mixed Ward/Hellinger proofs are unchanged. (The following also works for the prior unspecified subpower κ or any better authenticated bound.)

For each i, let Ω_i be the second-moment covariance of independent Gaussian brackets from covariance Y_i, W_i its trace, R_i the actual broad-design refresh of Ω_i/W_i. As long as Y_i has bounded almost-flat matrix variance and polynomial-small h_i, f7242659 and bc4b3213 give uniformly on bases W_i>=cκ_N², flat matrix variance of R_i, and

    h(R_i)<=K_N h(Y_i),    ||R_i||op<=K_N||Y_i||op,
    integral Tr(T R_i)<= K_N(E_i+e²),   K_N=C_*/κ_N²>=4,              (1)

where E_i=integral Tr(TY_i), e²=N^-1+o actual integrated collective error. The Hellinger estimate uses independent leaf coupling, rectangular square-root inequality and the true broad refresh; Ward uses dimension-free Gaussian independent generator variance. All these estimates are verified in the cited sources and depend only on ordinary bilinear covariance identities, no physical independent-return law required. We absorb fixed constants in the definition of K_N.

Now set

    Y_i=(Y0+sum_(j<i)R_j)/(i+1),  equivalently
    Y_(i+1)=((i+1)Y_i+R_i)/(i+2).                                    (2)

This is a fixed covariance construction independent of the hypothetical frame; actual h, κ, Gaussian covariance and measured norm W_i determine the test law. Define per-base auxiliary Hellinger average

    u_i(x)=(h(Y0)+sum_(j<i) h(R_j))/(i+1).

The finite rectangular square-root mixture inequality (d46860f6 §4) applied to (2) as **one entire mixture** gives h(Y_i)<=2u_i, not a factor two accumulated at each old layer. By (1),

    u_(i+1)<= (1+(2K_N−1)/(i+2)) u_i.

The other scalar recurrences follow from exact linearity of the covariance mixture and positivity: writing p_i=||Y_i||op at any base,

    p_(i+1)<= (1+(K_N−1)/(i+2)) p_i,
    E_(i+1)+e²<= (1+K_N/(i+2))(E_i+e²).

The physical matrix second moment of Y_i remains flat I+o(N^-9), as an average of the flat initial and genuinely refreshed layers (uniform since W_i>=cκ_N²>=N^-o). Set S_N=2K_N, then all losses through depth m+1 are bounded by the finite product

    P_N(m)=prod_(j=2)^(m+2)(1+S_N/j).                                 (3)

This estimate also holds for the Hellinger average uniformly on every base. No repeated loss factor has been hidden in the square-root mixture.

## 2. Depth choice and quantitative guarantee

Let d_*=min(epsilon_*/8,1/100) as in bc4b3213, and 0<γ<min(.01,epsilon_*/100) the later actual restart power. Choose m_N the largest nonnegative integer for which

    m+2<=N^(γ/100),    P_N(m)<=N^d_* ,                                 (4)

using m=0 if needed before the asymptotic onset. For every fixed m, the two inequalities hold eventually since S_N=N^o. Hence m_N→∞ even for the old unspecified subpower κ. The elementary bound P_N(m)<=(1+S_N)^(m+1) shows directly that with κ>=c log^-B N from dcf79723, m_N>=c_B log N/log log N for all sufficiently large N (reduce c_B to respect d_*; the first inequality in (4) is then automatic). When κ is bounded below by a fixed positive constant, S_N is bounded and log P_N(m)<=S_N sum_(j<=m+2)1/j<=C+S_N log(m+2). Thus (4) permits m_N>=N^c for some fixed c>0 depending on d_*,γ and that actual κ lower. More generally the harmonic product (3) can be used without choosing an unnecessarily crude power of K_N at each step.

By induction starting at (1), for all i<=m_N+1, the bounds (3)–(4) imply ||Y_i||op<=N^-3epsilon_*/4, h(Y_i)(x)<=N^-1/5 uniformly, E_i<=N^-7/10, and S_i=I+o(N^-9), exactly as bc4b3213. Indeed h(Y_i)<=2u_i; each product is <=N^d_*; thus all the actual smallness needed to invoke the independent-bracket lower at every stage is validated uniformly. There is no circular assumption of good Ward or dispersion normalization at growing i.

## 3. Common tangent with linear rather than exponential loss in the number of layers

Apply the final seed restart of bc4b3213/f7242659 to Y_*=Y_(m_N+1), with auxiliary symmetric exponential scale a_*=N^-3/20, restart alpha=N^-1+γ, and beta=N^-γ/8. All required initial covariance, Ward and genuine test-label bounds are unchanged, so the same selected actual P=P_s, rank between N^(epsilon_*/2) and 2N^(1+τ), captures Y_* and X_* already at P_(4s) with defect beta, has true native relative adjoint Grassmann leakage <=C N^-1/2+3γ, and generator leakage for Y_* <=C N^-1/5+3γ.

Equation (2) gives the exact domination at every base

    Y_*>=Y_i/(m_N+2)  (all i<=m_N+1),
    Y_*>=R_i/(m_N+2)  (all i<=m_N).

The first can even be improved by (i+1), but the uniform factor suffices. By (4) this is at worst N^(γ/100), regardless of whether m_N is polynomial or log-size. Consequently all precursor and refreshed covariances have trace outside P_(4s) <=N^-23γ/200+o and squared relative infinitesimal-normalizer leakage <=N^-1/5+3γ+γ/100+o. The unrefreshed normalized bracket covariances retain these bounds, by exactly the square-root coupling/flat Casimir clipping argument in bc4b3213 §5. No factor proportional to the ambient Hilbert dimension occurs in that transfer. All hold simultaneously at the selected base and common P for every preceding layer, not merely a fixed i chosen before N.

The positive covariance bilinear order as in bc4b3213 yields for every i,j<=m_N, Ω(Y_i,Y_j)<= (m_N+2)^2 Ω(Y_(m_N),Y_(m_N)). Its raw normalized covariance is one of the contained previous laws and W_(m_N)<=C. Therefore all independent cross-bracket second moments lie in the same actual tangent at absolute leakage <=N^-21γ/200+o, relative for same-layer brackets by the uniform κ² lower. The conditional adjoint-Casimir obstruction of 026a8f9c/f7242659 similarly transfers to every convex mixture by the same linear domination factor, with explicit bound N^-7/10+γ+γ/100+o on scalar-orthogonal Rayleigh gap. This is the same strong common-layers inverse, now with no exponential depth loss and a precise harmonic depth bound (3)–(4). The actual polylog evidence guarantees logarithmic-order growing depth; a constant κ sufficient for polynomial depth remains to be demonstrated on the native map. Neither count of constructed layers nor their nonzero covariance energies constitutes a rank increase beyond N automatically.
