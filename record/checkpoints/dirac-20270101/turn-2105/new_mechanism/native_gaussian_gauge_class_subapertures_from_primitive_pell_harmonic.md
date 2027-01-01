# Genuine balanced Gaussian spatial law for a growing family of native dynamical gauge-class subapertures

**Actual semiclassical theorem with a precisely selected branch sector.** Keep the original unchanged U_N, τ=10^-80, N=41^n, zero character. Let M=floor(c log log log N) with 0<c<1/(100 log 6); take the powers of two m in [sqrt(M),M], a growing collection of K clocks. Write b_m for the true diagonal comb multiplicity, p_m=a_(m/2), g_m=b_m/p_m. At each clock choose *any one* deck-branch residue class C_m={l in [0,b_m): l≡ l_m (mod g_m)}, of cardinality p_m. Use the actual exact partial comb sum of this class at the physical position x, with its positive Van Vleck normalization

    S_m(q)=Σ_(l∈C_m)|B_(m,l)(q)|^-1,     q=x/N,
    W_m(x)=sqrt(N) [actual exact quantum diagonal comb sum over C_m]/sqrt(S_m(q)).

The joint law of (W_m(x)) on the uniform physical x approaches a product of K independent standard proper complex Gaussians (E|G|²=1) in bounded-Lipschitz distance under the Euclidean product metric, uniformly over the choices of the residue classes. In particular this is a genuine balanced radial-moment mechanism, not just independent angular phases, and resolves all fixed space moments of these selected true subapertures.

**Important boundary:** these are exact branch-restricted contributions to the original diagonal kernel, not new random operators. The full actual diagonal sum has g_m such gauge classes. We do not infer their mutual independence at the same clock, the full diagonal Gaussian law, the eigenangle point process, or canonical J₂. The sole uniform x here is the physical coordinate readout, not the spectral angular origin.

## 1. Uniform nonzero terminal harmonic at every sufficiently large actual clock

Use true folded symbol, original open generating action and exact C¹ graph transforms from 911a83d5, 06039d8c, efd9a133. The lifted classical map is f_t=Φ_t∘L at literal t=10^-80/(2π), L=[[3,-4],[-2,3]], λ=3+2√2. Write L^m=[[a_m,-b_m],[-b_m/2,a_m]] and d_m=(a_m−1)/b_m. The true phase φ_(m,l)(q)=F_(t,m)(q,q+l) has the bare quadratic/affine phase plus H_(m,l)(q). The exact bare diagonal momenta at the two ends are

    p_in^0(q)=d_m q+a_m l/b_m,
    p_out^0(q)=−d_m q+l/b_m,                                       (1)

with q_in=q+l, q_out=q.

We first record that the actual endpoint momenta differ from (1) by O(|t|) **uniformly for all real q, labels and m**. This follows directly from the complex/real internal stationarity contraction in 1a386d0c §1 (also 911a83d5): along the bare open trajectory the internal Hessian is tridiagonal with diagonal -3/2, offdiagonal 1/4, inverse row-sum ≤1, and the per-row perturbation gradient ≤2·10⁴|t|. Thus actual internal positions differ by at most 4·10⁴|t| in sup norm. Each one-step endpoint generating momentum is an affine bare expression with bounded coefficients plus the true one-step generating gradient perturbation bounded by O(|t|) on the real plane. Evaluating it on the actual neighboring positions gives the claimed end bound, for example 10^8|t| safely. For m=1 the internal step is absent. This uniform-in-q fact is stronger than affine approximation on a fixed real interval.

With the exact endpoint slopes,

    φ_(m,l)''=s_u^{(m)}(z_out)−s_s^{(m)}(z_in)−2/B_(m,l).

The C¹ approximations of efd9a133 are s_v^{(m)}=w_v+t h_v+E_(m,v), with w_u=-1/√2,w_s=1/√2, ||E||_{C¹}≤10²⁷|t|^(3/2)+C .6^(m-1),

    h_u(z)=Σ_(j≥0) λ^(-2j) a_uu(L^-j z),
    h_s(z)=−Σ_(j≥1) λ^(-2j) a_ss(L^j z).

Their sup gradients are ≤10¹⁰; replace actual ends by bare (1) at error ≤10^18|t| in h_v. The reciprocal twist term |1/B|≤1/(3·4^(m−1)) is exponentially small. For m sufficiently large all exponential errors after division by t are <10^-14, while 2·10²⁷ sqrt(|t|)<10^-13.

Put ν_m=8+d_m. Use the Fourier coefficient on period b_m (or any true shorter integer period of H) at this nonzero rational frequency. The constant bare curvature and the constant infinite bare slopes contribute zero to it. In h_u restricted to the bare terminal line, the j=0 term has the original frequency k+l'(-d_m), whose unique contribution at ν_m is (k,l')=(8,-1), with coefficient

    −(2π (8+1/√2))² a_(8,-1) exp(−2πi l/b_m),

and |a_(8,-1)|=1/800 for the genuine native folded symbol. This is the derivative along the invariant tangent u, so its multiplier uses d_infty=1/√2, not d_m. For every j≥1 but j≤m/2, applying L^-j to the bare terminal diagonal direction (1,-d_m) gives λ^-j u+O(λ^(j-m)), since |d_m−1/√2|≤Cλ^-m. Thus its Fourier frequencies have absolute value <2 for all sufficiently large m, using the bounded original support. The same holds for h_s at the bare initial line with direction (1,d_m), L^j, j≥1. All these real frequencies are rational integer multiples of 1/b_m (or of 1/p when d_m is reduced with denominator p), since L^±j has integer entries. They integrate exactly to zero against ν_m. The remaining j>m/2 tails have sup norm ≤Cλ^-m, eventually <10^-14. Consequently the actual Fourier coefficient satisfies uniformly in l,

    Fourier_(ν_m)(H_(m,l)'') =
       t[−(2π (8+1/√2))² a_(8,-1) exp(−2πi l/b_m)+e_(m,l)],
    |e_(m,l)|<10^-12.                                             (2)

The principal coefficient magnitude exceeds 2 (indeed >3), so this is nonzero at every sufficiently large m. The proof does not divide by branch separation or take t→0; the endpoint closeness for all q permits projection on the long exact period. This individual harmonic theorem complements rather than replaces the earlier pairwise relative-slope arguments.

## 2. Exact gauge shifts and primitive Pell root-sum rigidity

For m=2r, the hyperbolic doubling identities give a_m−1=b_r² and b_m=2a_r b_r. Put p_m=a_r (odd), then d_m=b_r/(2a_r) in lowest terms with denominator p_m. The exact integer covariance of the lifted map and generating correction imply

    H_(m,l+d)(q+s)=H_(m,l)(q)
    whenever (a_m−1)s+a_m d ≡0 mod b_m.                           (3)

Indeed the input endpoint shift is s+d and the output shift is s; the necessary integer momentum deck is [a_m(s+d)−s]/b_m. All internal bare increments are the corresponding L^j integer vectors; the original perturbation is periodic and the stationary internal equations shift exactly, preserving the reduced correction. In particular H has period p_m. Set g_m=b_m/p_m (which equals gcd(a_m−1,b_m)). For a fixed residue class l mod g_m, shifts d through its p_m labels correspond bijectively to s mod p_m in (3): gcd((a_m−1)/g_m,p_m)=1 and a_m coprime b_m. Thus the functions H_(m,l) of this class are exact integer translates of one function, with distinct translation indices mod p_m. Their ν_m Fourier coefficients (of H'' too) differ by the distinct p_m-th roots of unity, because ν_m has reduced denominator p_m.

Take m a power of two ≥2. Every prime ℓ dividing p_m satisfies ℓ≥2m−1. For completeness p_m odd, so ℓ is odd. Over F_ℓ or its quadratic extension containing sqrt2 (2 nonzero), λ=3+2sqrt2 is a unit with inverse 3−2sqrt2. The identity 2a_(m/2)=λ^(m/2)+λ^(−m/2) implies λ^m=−1 at every such divisor. As m is a power of two, the multiplicative order is exactly 2m. If sqrt2 lies in F_ℓ, this order divides ℓ−1. Otherwise Frobenius conjugates sqrt2 to −sqrt2, so λ^ℓ=λ^-1 and the order divides ℓ+1. Thus ℓ≡±1 mod 2m, proving the bound.

Elementary short-root-sum lemma: for primitive ζ_n and integer coefficients c_j on distinct residues, if 0<Σ|c_j|<the smallest prime factor of n, then Σ c_j ζ_n^j≠0. One proof is induction on n using the standard cyclotomic degree φ(n). Write n=p^a n_0 with p prime, gcd(p,n_0)=1, and express ζ_n as a product of primitive p^a- and n_0-th roots. Group by exponent mod p of the first factor. Over K=Q(ζ_(p^(a-1)),ζ_(n_0)), the primitive p^a root has degree p when a≥2, so its first p powers are independent and every smaller-group coefficient must vanish. For a=1 its minimal polynomial over K=Q(ζ_n0) is 1+X+...+X^(p−1), so all group coefficients must be equal. But fewer than p nonzero integer terms implies some group is empty, hence all zero. In either case in each group the remaining actual roots of order n/p are distinct (the CRT decomposition and fixed mod-p exponent are injective), and a nonempty group would contradict induction. Base n=1 is immediate for its only possible coefficient. This also covers signed coefficients. If S=Σ c_j ζ_n^j is nonzero with l¹ norm≤L, its algebraic integer norm has nonzero integer absolute value≥1, while every conjugate has absolute value≤L. Therefore |S|≥L^(-φ(n)+1)≥L^-n for L≥2.

Consequently any nonzero signed branch occupation vector of l¹ size≤L<2m−1 on a single C_m has a nonzero ν_m Fourier coefficient in its H'' sum, by (2),(3), of modulus ≥c |t| L^-p_m. It cannot be affine up to a constant bare quadratic or linear adjustment. This is stronger balanced-moment information than mere pairwise no-alias.

For distinct power-of-two clocks their p_m are pairwise coprime: a_(2r)=2a_r²−1 gives residue -1 at the first next doubling and 1 at every later doubling modulo a_r. Thus a noninteger frequency of reduced denominator p_m cannot belong to any of the other clocks' periodic Fourier lattices. The isolated ν_m coefficient of any nonempty selected-class signed sum cannot be canceled by those of different clocks. This is the genuine multicl ock extension; it does not separate different residue classes of one common clock.

## 3. Quantitative paired-moment evaluation for the selected classes

Take the actual clock collection in the theorem, so every m≥sqrt M→∞ and sum_m m≤2M. Set L an even integer of order K^8, eventually 2≤L<2 min m−1 (K≤log_2 M+1). The actual open contour/comb asymptotics used in 1a386d0c and 8518b447 give

    W_m(x)=ζ_(N,m) Σ_(l∈C_m) Atilde_(m,l)(q) exp(2πiN φ_(m,l)(q))
                             +O(exp(CM) N^-1/5),
    Atilde_(m,l)=|B_(m,l)|^-1/2 / sqrt(S_m).

These weights are positive real, Σ_l Atilde²=1 exactly, and their first derivatives are bounded by exp(CM): mixed Hessians and derivatives have this bound, S_m≥p_m 8^-m by the true B upper bound, and quotient differentiation preserves exponential bounds. The stated leading error after dividing by sqrt(S_m) follows from the uniform actual open-contour bound and that same lower bound.

Expand any mixed product of W_m and conjugates of total degree≤L. For a branch term let w_(m,l) be its individual signed occupations. If all w vanish, the phase cancels exactly, including the common unit factors. Otherwise pick one clock with nonzero occupations. If total bare curvature κ of the signed phase Φ is nonzero, its rational denominators divide the common period P=Π_m p_m≤6^M, and h=Φ'−k obeys h(P)−h(0)=κP a nonzero integer for any integer k. If κ=0, the primitive isolated noninteger Fourier coefficient from §2 of the chosen clock contributes to h through H' (divide the displayed H'' coefficient by 2πiν_m). Other clocks have no such frequency, and the bare derivative and k are constants. Thus sup_[0,P]|h|≥c|t| L^-p_m in this case too. In either case there is a uniform lower value ≥exp(−C(1+P log L)).

On the fixed-width complex strip over [-1,P+1], the same actual analytic stationary bounds of 8518b447 §2 give sup|h|≤exp(C(M+log L)) for relevant k. Chaining three-circle disks over P and extracting a finite Taylor derivative as there gives analytic small-value type bound

    D ≤ C(1+M+P log L) exp(CP) = (log N)^o(1).

Indeed M=c log log log N, P≤6^M≤(log log N)^(c log6), and L grows at most polynomially in log M. The sublevel bound exp(CD log(2D)) η^(1/D) for η=N^-1/10 rejects grid fraction ≤exp(−3 sqrt(log N)), after summing relevant integers and enlarging one mesh cell. Discrete Abel summation on the complement, with amplitude product C¹ norm ≤exp(CML), gives exp(CML)N^-4/5. The proof is exactly the elementary cutoff/Abel calculation of 8518b447 §2, here with the lower defect replaced by the sparse root-sum bound. Sum ≤6^(ML) branch choices, include the leading contour replacement error exp(CML)N^-1/5. Since ML=(log N)^o(1), the unpaired error in each mixed field moment is ≤exp(−sqrt(log N)), uniformly over allowed moments and all residue classes. Enlarging a harmless constant in the negative exponent or the dimension onset yields this displayed margin.

For interpretation let ξ_(m,l) be **auxiliary independent Steinhaus marks** and, conditional on q uniform on the physical grid, put

    V_m(q)=Σ_(l∈C_m) Atilde_(m,l)(q) ξ_(m,l).

One may absorb the common unit factors by circularity. The exact paired terms of the actual leading moment are exactly the conditional independent-Steinhaus moment of V_m at the same q, because in both sums only branches with equal individual positive and negative occupations remain. We have therefore proved the uniform moment comparison to this explicit auxiliary reference through degree L, with error ≤exp(−sqrt(log N)). This is a result about the actual partial comb, not an independence assumption about its branch phases.

## 4. Independent proper Gaussian limit in the growing dimension

The amplitude maximum of a selected class vanishes exponentially in m, uniformly q and label: using the genuine twist bounds 3·4^(m−1)≤|B|≤8^m,

    max_l Atilde_(m,l)^2 ≤ C 4^-m/(p_m 8^-m)=C 2^m/p_m
                           ≤ C (2/sqrt λ)^m →0.                  (4)

Here p_m=a_(m/2)≥λ^(m/2)/2, with sqrt λ>2. Thus independently sampled class marks have the proper complex Gaussian limit by a uniform Lindeberg comparison. To make the growing-dimension statement explicit, regard vectors as real dimension d=2K and take any real test t0∈R^d with |t0|≤K². Write X=t0·V. Conditional on q, its independent summands are symmetric, centered and each is bounded in absolute value by Atilde_l |(t0)_m|. The elementary cosh bound gives E exp(sX)≤exp(s²|t0|²/2) since every class weight squared sums to one. Hence for our even L, E|X|^L≤(C |t0| sqrt L)^L (Chernoff and integration), uniformly q.

By §3 the moments of t0·W agree with those of X up to order L with error at most (C sqrt K |t0|)^L exp(−sqrt(log N)), after expanding real and imaginary parts; for lower orders take also 1 inside the base of this bound. This is ≤exp(−.9 sqrt(log N)) eventually. Taylor expansion of exp(iX) through order L−1 has real remainder ≤|X|^L/L!. Because L is even the actual Lth absolute moment enjoys the same bound plus the moment error. Thus the characteristic functions of W and V differ, uniformly |t0|≤K², by

    O((C |t0|/sqrt L)^L + exp(−.8 sqrt(log N))) = o(exp(−K²)).

For the comparison of V with product proper standard Gaussian G, use third-order scalar Taylor and replace each independent summand by Atilde_l times the corresponding Gaussian. The means and real covariance of the Steinhaus and proper Gaussian agree. The characteristic-product telescope costs at most

    C Σ_m Σ_l Atilde_l^3 |(t0)_m|³
      ≤ C max_(m,l,q) Atilde_l |t0|³
      ≤ C exp(−c1 sqrt M) K^6

at our test radius by (4), for some c1>0. This bound holds conditional on q and hence after integration, while the Gaussian product reference is independent of q by the squared weight normalization. Combining gives a characteristic-function difference δ_N at radius K² with

    exp(O(K log(2K))) δ_N →0.

To pass to bounded-Lipschitz distance even in the growing dimension, convolve both real distributions with an independent centered real Gaussian of covariance K^-2 I_d. Each convolution changes bounded 1-Lipschitz tests by ≤sqrt(d)/K→0. Fourier inversion of the smooth densities gives a uniform density difference bounded by

    (C K)^d [δ_N + C exp(−c K²)].

Indeed inside |t0|≤K² use δ_N and the integral of the smoothing Gaussian; outside, its normalized tail is the standard d-dimensional Gaussian probability of norm>K, at most 2^(d/2)exp(−K²/4) by Markov on exp(|Z|²/4). Integrating the density difference over the ball of radius K costs at most its containing cube volume (2K)^d, still tending to zero. On the complement, both smoothed distributions have probability O(1/K): matched degree-two moments give E||W||²=K+o(1), the Gaussian reference has mean norm squared K, and smoothing adds d/K². Markov at radius K completes the bounded-Lipschitz convergence. All estimates were uniform in the chosen residue class at each clock.

The mechanism combines the actual nonlinear terminal harmonic, exact native gauge translations, large-prime Pell root-sum rigidity and sparse-clock coprime periodicity. Balanced Gaussian moments are thereby obtained for complete gauge classes, although the full native diagonal still sums an increasing number g_m of these classes whose cross-correlations are not evaluated. This selected-sector boundary is substantive: it would be incorrect to silently sum independent Gaussian class laws without proving cross-class joint control. No claim is made for microscopic spectral universality.
