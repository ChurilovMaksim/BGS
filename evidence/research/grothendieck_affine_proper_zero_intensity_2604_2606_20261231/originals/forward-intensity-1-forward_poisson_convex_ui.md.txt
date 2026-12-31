# Forward count-moment UI under microscopic circular Dyson heat by convex Poisson entropy

**Scope.** Any finite deterministic or random unitary starting spectra, including literal native source. Assume initial common-origin pth powers of counts in all fixed compact intervals are uniformly integrable. Then their actual circular Dyson heated counts have the same pth-power UI, uniformly over bounded microscopic times s∈[0,S]. No native initial UI is established. This forward direction uses exact circular log Burgers and convex Poisson radial order; it complements the separately proved backward higher-to-lower count UI transfer.

Use normalized group time t=b/N (b=4π²s) and generator G=L_N/N. Fix Poisson height h>0 in microscopic units and define C_h=X_h+iY_h=(1/N)Σ(1+e^{-h/N}zλ)/(1−e^{-h/N}zλ), z=e^{2π i x/N} at uniform unfolded origin x. X_h positive, with exact root mean1. From the finite determinant logarithm split/join identity (established in the companion slow-density source),

 G C_h=(1/2) C_h ∂_h C_h,   ∂_h C_h=(i/(2π))∂_x C_h.

Hence G X_h=(1/2)X_h∂_h X_h−Y_h ∂_x X_h/(4π) and ∂_x Y_h=−2π∂_h X_h. The quadratic gradient term of G on X_h is at most C_h X_h (more precisely C(1∨h^{-3}) X_h, with h fixed and large N): the scaled-HS gradient bound in the slow-density source follows by the scalar Poisson derivative estimate and max/mean kernel inequality. This is a pointwise finite bound, also at multiplicities by smoothness of the spectral functional.

Let Φ:[0,∞)→R be convex C² (smoothly approximated as needed). Define Ψ by Ψ'(x)=xΦ'(x)−Φ(x), arbitrary additive constant. Then Ψ''(x)=xΦ''(x)≥0. Write E_x for uniform origin expectation. At each finite starting spectrum, apply the diffusion generator chain rule and integrate in root; the first-order drift contribution is exactly

 E_x Φ'(X_h)G X_h
 =(1/2)E_x X_h Φ'(X_h)∂_h X_h − (1/(4π))E_x Y_h∂_x Φ(X_h)
 =(1/2)E_x (X_h Φ'(X_h)−Φ(X_h))∂_h X_h
 =(1/2)∂_h E_x Ψ(X_h).

Here root integration by parts on the period gives the second line using ∂_xY_h=−2π∂_hX_h. This term is nonpositive: increasing h convolves the positive Poisson density with another normalized circle Poisson kernel, so E Ψ decreases by Jensen for convex Ψ. All functions are smooth and bounded at fixed N,h (X_h always positive); expectations, derivatives and integration by parts are legitimate. The remaining diffusion term is at most C_h E_x[X_hΦ''(X_h)]. After averaging any initial law and actual heat, write E_b for joint heat/root expectation, and obtain

 d/db E_b Φ(X_h) ≤ C_h E_b[X_h Φ''(X_h)].                 (1)

The constant is uniform N sufficiently large and all b∈[0,4π²S]. Finite small N may be discarded in UI statements. At p>1, Φ=x^p gives uniform moment propagation E_b X_h^p≤C_{p,h,S}(1+E_0 X_h^p), by x^{p−1}≤1+x^p and Gronwall (or the sharper differential inequality). For noninteger p∈(1,2), X_h has a strictly positive lower bound at fixed N,h so no singular generator derivative at zero; can alternatively smooth Φ near zero. At p=1 the exact root mean is one for all b.

To propagate uniform integrability at p>1, choose a fixed smooth nonnegative cutoff χ, zero below1 and equal1 above2. Let Φ_M''(x)=p(p−1)x^{p−2}χ(x/M), Φ_M=Φ_M'=0 on [0,M]. Then Φ_M is convex smooth, 0≤Φ_M(x)≤x^p 1_{x>M}, and Φ_M(x)≥c_p x^p for x≥4M (integrate curvature over x/2 to 3x/4, where χ=1). Moreover xΦ_M''(x)≤C_p x^{p−1}1_{x>M}≤C_p M^-1 x^p. If initial X_h^p has UI, its mean is uniformly bounded and moment propagation yields uniform bound at all bounded b. Integrate (1) to obtain

 sup_{0≤b≤4π²S} E_b Φ_M(X_h) ≤ E_0 Φ_M(X_h)+C_{p,h,S}/M.

The right tends uniformly to zero as M→∞, giving forward pth-power UI. For p=1 choose Φ_M(x)=M φ(x/M) with φ smooth convex, zero below1, slope1 above2 and curvature supported in [1,2]. Then 0≤Φ_M≤x 1_{x>M}, Φ_M≥c x for x≥4M, and xΦ_M''≤C x/M. Exact mean one and (1) give the same conclusion. For 0<p<1 the exact mean-one bound alone gives UI of X_h^p (tail ≤M^{p−1} E X_h).

To transfer between X_h and local counts, use the actual circular Poisson kernel in unfolded coordinates: X_h=(1/N)Σ P_{e^{-h/N}}(θ_j−2πx/N) with P_r=(1−r²)/|1−r e^{iθ}|². For any fixed h>0 and large N, its unfolded summand is bounded by C_h/(1+d_N²) where d_N is the shortest distance on the unfolded circle; it is bounded below by a positive constant on every fixed finite unfolded distance interval. By grouping unit unfolded intervals around the root, this gives

 X_h ≤ C_h Σ_{j∈Z}(1+j²)^−1 count([j,j+1])

(using periodic copies and one shortest representative only if desired; the all-copy sum is an upper bound). Root translation stationarity makes every unit count have the same distribution. Convex Jensen with the summable positive weights shows initial pth-count UI implies initial X_h^p UI for p≥1: for any convex tail function of X_h, normalize the weights and absorb their fixed scalar sum into the count argument, then use Jensen and stationarity. Explicitly apply Φ_M-type tests above, whose expectations under scaled unit counts vanish initially by UI. Conversely any count on a fixed compact interval is ≤C_{h,I} X_h by the positive Poisson lower bound on that interval. Thus heated X_h^p UI implies heated local pth-count UI at every fixed compact window, uniformly bounded microscopic times. For p<1 count mean equal window length gives UI directly. These comparisons do not assume simplicity, finite limiting intensity or weak convergence.

Combined with the forward weak continuity theorem in the companion, if an initial weak local limit exists and pth counts are UI, heated weak law and corresponding count moments converge to those of the forward limiting semigroup (where endpoint-continuity counts apply). In the special case initial weak Sine₂, Sine₂ is a fixed point and these moments persist. For literal native U the requisite initial moment UI remains unproved; this is a propagation theorem only, not a way to infer native UI from logarithmic traces or uniform positive-band heated energy.
