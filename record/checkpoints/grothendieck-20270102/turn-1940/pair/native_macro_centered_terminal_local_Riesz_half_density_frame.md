# Genuine macro-centered local Riesz frames for the native terminal marks

Maintain TRACE1524's actual universal ordinary terminal field F_{N,k}(x) and the exact mixed Jacobian identity 9aa62b43, now independently reviewed. For any label center k₀ with v₀=Jk₀/N in a fixed sufficiently small real parameter box, let the label offsets l range over any subset of the integer cube |l|∞≤R, with centered representatives k₀+l still in the original label grid. We prove uniformly

    ||𝓕_{k₀,R}*𝓕_{k₀,R}−I|| ≤ C (R²/N+R/N),              (1)

for the actual synthesis 𝓕 c=Σ_l c_l F_{N,k₀+l} into physical L²(area), whenever R≤c_*√N with a sufficiently small fixed c_*. The same holds with the actual positive proportional-clock rooted measure up to an additional O(N^-1) error. Thus every small macro-centered frequency window is a genuine near-isometric terminal frame (error o(1) if R=o(√N)); at fixed small Planck width it is uniformly bounded above/below. This is not a global frame over all k or a signed scalar inverse-join transfer.

## 1. Uniform complex parameter Taylor bounds and exact moving-midpoint reference

Put ξ₀=k₀/N. On a fixed real lift, write the actual terminal mark

    F_{N,k}(x)=exp(2π i N s(x,ξ)) exp(−L_{Jξ}(x)/2+B_{Jξ}(x)/N),

with ξ=k/N and the genuine infinite relative quantities of TRACE1524. The relative Green, slope and vertical contractions used in that source and 372b4edc are strict also for a fixed sufficiently small complex parameter neighborhood. Weighted-date contraction with analytic local maps gives uniform analytic dependence in v=Jξ of w_0 and all infinite relative rate/ribbon sums: every relative variable is O(|v|e^-c|j|), and each local summed expression vanishes at zero and is uniformly analytic, so the infinite sums converge locally uniformly on this complex box. This supplies bounded Cauchy derivatives of fixed orders, uniform in the real physical base x and admissible real v₀, with no derivative of the long trajectory in x. The normalized magnetic action s=ξ·x+ξ·w₀/2−A_v is likewise analytic in ξ, after separating its explicit lift-linear term ξ·x. Its quadratic Taylor remainder in ξ is uniformly O(|ξ−ξ₀|²), including complex values near the real box. L,B have uniformly Lipschitz complex increments by the same Cauchy bounds.

By 9aa62b43 the exact real midpoint and modulus are

    P₀(x)=∂_ξs(x,ξ₀)=H_{v₀}(x)+v₀/2,
    |F_{N,k₀}(x)|²=Jac H_{v₀}(x).

The map P₀ on the torus is a degree-one diffeomorphism with the same positive Jacobian. Therefore the reference synthesis

    𝓤₀ c(x)=F_{N,k₀}(x) Σ_l c_l e(l·P₀(x)), e(t)=exp(2πit),

is an EXACT isometry from ℓ² of the finite offset set into L²(physical area), by the physical change y=P₀(x), unit modulus phase and ordinary torus Fourier orthogonality. Integer offsets ensure invariance under the common deck representative. No derivatives of F_{N,k₀} in x or flat terminal chirp approximation enter this identity.

## 2. Analytic offset expansion gives operator comparison, not a columnwise error

For R>0 define z=l/R as a two-component real variable in the unit cube. The true/reference ratio at each label offset is

    D(z;x)= exp{2π i N [s(x,ξ₀+R z/N)−s(x,ξ₀)−(R/N) z·P₀(x)]}
            ×exp{−[L_{J(ξ₀+Rz/N)}−L_{Jξ₀}](x)/2
                   +[B_{J(ξ₀+Rz/N)}−B_{Jξ₀}](x)/N}.

This formula uses the exact real derivative at ξ₀ from §1 and extends as a holomorphic function of complex z on the polydisk |z_i|≤2, because R≤c_*√N and v₀ has a fixed margin in the analytic parameter box. By the uniform Taylor bounds,

    sup_{x, |z_i|≤2}|D(z;x)−1| ≤ C (R²/N+R/N),

choosing c_* to keep the exponential perturbation bounded (R=0 trivial). Expand D(z;x)=1+Σ_α d_α(x) z^α. Cauchy on that polydisk yields

    Σ_α sup_x|d_α(x)|≤ C (R²/N+R/N).

This is a norm on coefficient multipliers, not a sum over all label columns. Indeed

    (𝓕−𝓤₀)c = Σ_α M_{d_α(x)} 𝓤₀ diag_{l}[(l/R)^α] c.

Every diagonal factor has norm≤1 and the reference synthesis is an exact isometry, hence ||𝓕−𝓤₀||≤C(R²/N+R/N). This proves (1) by the elementary Gram difference bound. For R=o(√N) the estimate is o(1), and for fixed small c_* it gives spectral bounds in a fixed compact subset of (0,∞). The result is uniform over the arbitrary macro center k₀, because only its fixed small parameter margin and the exact mixed half-density enter.

## 3. Actual positive periodic root frame

At any proportional clock m, let ν_m be the ordinary stability-weighted positive periodic measure (or its literal squared W6 variant). TRACE1524 establishes a fixed uniform positive Hölder exponent for the universal terminal quantities on real compact v and terminal marks F_{N,k} of fixed Hölder norm O(N). Thus each Gram test F_{N,k₀+l}overline{F_{N,k₀+l'}} has polynomial Hölder norm uniformly in these labels. Norm-uniform positive periodic equidistribution transfers each entry to physical area with exponentially small error for proportional m. The number of offsets is O(R²+1)=O(N+1); the operator norm of the matrix of entrywise errors is still exponentially small. Literal squared weights compare relatively by 1+O(N^-1); via positive Gram Loewner comparison, and the just-proved bounded area Gram operator, this adds only O(N^-1) to the Gram norm. This gives the stated actual positive periodic version.

This local frame result involves true nonperturbative macro centers, in contrast to a Taylor expansion of the whole phase at k=0. It can supply bounded local inverses for Fourier mark synthesis patches. To synthesize the full inverse-join A_m or control its signed projection one still needs: a global or microlocal patching estimate with interactions between different k₀, actual two-terminal scalar-history recovery at those labels, and a cross-time signed quantum covariance estimate. The local positive frame and its exact Van Vleck amplitude do not by themselves establish any of these or the full native cubic/J2/Sine₂.
