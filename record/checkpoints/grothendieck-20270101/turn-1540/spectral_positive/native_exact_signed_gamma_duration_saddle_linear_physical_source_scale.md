# Signed gamma-duration transform at a fixed small fraction of the full physical source-count scale

**Status.** This is an analytic extension of 13931805, not a result on the whole unmatched hierarchy. It proves real positive relative saddle asymptotics for exact signed direct durations even when aggregate analytic pressure dimension D is a small fixed fraction of W=m/d, rather than D=o(sqrt W). It uses the two-sided analytic interpolant, NOT positive definiteness of its Fourier kernel. The fixed literal direct physical application follows with all endpoint densities retained and with sufficiently small choice of chart fraction. It does not extend the quantum induced dense mark estimates.

## 1. Exact signed transform and a uniform tilted saddle

Let m,d be positive integers, W=m/d→∞, with W/d→0 (the literal d=ceil(N^(2/3)/4), m∼N satisfies this). Consider the exact direct free duration factor of 13931805,

    f(k)=m^(1-k) Γ(m-(d-1)k)/Γ(m-dk+1),

and a holomorphic real-on-real logarithm h=h_D on a fixed disk |z|≤r with uniform bound C, an evaluation t∈[a,b]⊂(0,r), and D→∞. Parameters in h may vary, provided these bounds, reality and fixed margins are uniform. Put R(z)=exp(D h(z)); write G=R−1 and let a_k=[z^k]G for k≥1, assuming h(0)=0. Choose K=ceil(A D) with fixed sufficiently large A, and suppose D/W≤κ for sufficiently small fixed κ depending on A,C,a,b,r. Then Kd<m, eventually. We show a relative signed saddle formula for

    T=1+Σ_(k=1)^K a_k t^k f(k).                                  (1)

Define F(x)=x log(1−x) for real x near 0; F''<−c<0 there. Uniformly for complex |z|≤δ W, the digamma estimate in 13931805 gives

    log f(z)=W F(z/W)−log(1−z/W)+O((|z|+1)^2/m).                (2)

The error is O(W/d)=o(1) throughout the disk; Cauchy gives corresponding fixed-order derivative estimates on smaller disks. The exact negative integer continuation is retained; f(0)=1 and f(x)>0 for real |x|≤δW. Fix a small δ with real strict concavity of F on [−2δ,2δ]. Put q=D/W. There is a unique real solution x=O(q) to

    s=F'(x),   u=t e^s,   x=q (u∂_u) h(u).                     (3)

Indeed the right side maps [−C_1 q,C_1 q] into itself for constants C_1 large and q small, with derivative O(q) by fixed disk Cauchy and F' bounded near zero. Banach contraction applies. In particular |x|<δ/4 and u stays in a fixed smaller positive evaluation interval. Write B=−F''(x)>c and b_h=(u∂_u)^2 h(u), a bounded real number. For κ small, 1+q B b_h>c.

We prove the following uniformly, including h whose derivatives do not converge:

    T = ((1−x)^−1 / sqrt(1+q B b_h))
        · exp[ W(F(x)−s x)+ D h(u)] · (1+o(1)).                (4)

In particular the exact signed transform is eventually positive. Its logarithmic pressure differs from D h(t) by O(D²/W)+O(1), since x,s=O(q), F(x)=O(x²), h(u)−h(t)=O(q), and the displayed prefactor is bounded above and below. This applies even when individual coefficients of R have both signs, and also at x<0; negative interpolation values are only a Fourier construction.

## 2. Tilted finite analytic kernel, tail and saddle Gaussian

Use half-integer M≈δ W with δ slightly decreased if necessary, polynomial taper P(z)=[1−(z/M)^(2L)]², L=ceil W, and finite A(n)=1_{|n|<M} f(n)P(n), as in 13931805. Set

    K_s(θ)=Σ_n A(n)e^(−s n−i nθ), θ∈[−π,π].

This is the Fourier kernel displaced by θ→θ−i s. For the finite Laurent sum the exact coefficient extraction is valid on every displaced horizontal angle circle:

    ∫ R(u e^(iθ)) K_s(θ)dθ/(2π)=Σ_(n≥0) [z^n]R ·t^n A(n).

The terms at n<0 have no matching holomorphic degree and hence vanish; u=t e^s cancels e^(−s n) exactly. No inverse f or formal infinite-degree shift is involved.

Let n*=W x and M_*=W(F(x)−s x). At real y∈[−M,M], by strict concavity and (2),

    log f(y)−s y ≤ M_*−c(y−n*)²/W+C.

For complex y+iη, |η|≤κ_0W, analyticity and real first derivative of F give the uniform modulus bound with added Cη²/W, including the bounded −log term and o(1) remainder of (2). The taper on this rectangle obeys |P(y+iη)|≤4 exp(Cη²/W), since |(y+iη)/M|^(2L)≤exp(L η²/M²) when |y|≤M. At the vertical endpoints y=±M the enhanced bound Cη² exp(Cη²/W) follows by integrating the derivative of (±1+iη/M)^(2L); L/M=O(1). Since |n*|≤M/2, both sides retain exp(M_*−cW). Shift the continuous tapered Fourier integral by imaginary height −sgn ξ min(ε W|ξ|,ε_0 W), just as 13931805, now for f(y)e^(−s y)P(y). The horizontal Gaussian centered at n* integrates to C sqrt W; its Fourier gain is exp[−c W min(ξ²,|ξ|)]. The vertical double zero gives C exp(M_*−cW)(1+|ξ|)^−3, by integrating |η|² e^(−|ξ||η|) for large ξ, with bounded frequencies treated by absorbing polynomial W factors. The extension by zero is C¹, so twice integration by parts gives absolute Poisson aliases. Summing them yields

    |K_s(θ)| ≤ C exp(M_*)[sqrt W exp(−c W θ²)+exp(−cW)].       (5)

All constants uniform for q≤κ. This is the tilted contour bound; estimating the displaced kernel by absolute unshifted Fourier coefficients would not give (5).

For every fixed real z, the ordinary real lattice Laplace sum (step 1/sqrt W) applied at θ=z/sqrt W gives

    e^(−M_*) W^(−1/2) e^(i n* θ) K_s(θ)
       = (1−x)^−1 sqrt(2π/B) exp(−z²/(2B))+o(1),            (6)

uniformly on bounded z. Indeed n=n*+sqrt W j has exponent W(F(n/W)−s n/W)=M_*−B j²/2+O(|j|³/sqrt W) on bounded j; (2) gives the prefactor (1−x)^−1, taper tends to 1 uniformly there, and strict concavity gives the uniform Gaussian tail. The lattice offset of n* is immaterial for the Riemann sum. The integral of the resulting real Gaussian with Fourier phase e^(−ijz) gives the displayed formula. Bounds and asymptotic are uniform under the compact x,B ranges; no probability model for the native spectrum is used.

Real analyticity of h on the real interval yields

    Re[h(u e^(iθ))−h(u)] ≤ C θ², |θ|≤π,

by Taylor along the unit circle (first derivative purely imaginary, second derivative uniformly bounded). Thus (5), multiplied by |R(u e^(iθ))/R(u)|≤exp(CD θ²), supplies an integrable Gaussian on θ=z/sqrt W when κ is small; its uniform exponential remainder is harmless by Cκπ²<c/2. Expansion on bounded z gives

    R(u e^(iθ))/R(u) · e^(−i n*θ) = exp(−q b_h z²/2)+o(1),

because (3) cancels the exact first-order phase D (u∂_u)h(u)=n*. Multiplying with (6), integrating and changing variable z=sqrt W θ proves (4) for the tapered convolution: the Gaussian variance factor integrates to 1/sqrt(1+q B b_h). The errors are relative to exp(M_*+D h(u)), uniformly even for negative values of h(u), by the normalized estimates just proved.

Finally return to the exact truncated transform (1). For n≤K, K/M≤2Aκ/δ<1/2; taper error is bounded by exp(−cW log(δ/(Aκ))) and f(n)≤C. For n>K the circle Cauchy bound is C exp(CD)(b/r_0)^n for a fixed b<r_0<r; f(n)P(n) on the real taper interval is uniformly bounded (or zero), and only nonnegative n enter. Choose A sufficiently large to beat any fixed exp(−C_*D), then κ sufficiently small for the first error to do the same, noting |M_*+D h(u)|≤C_*D uniformly. The constant term is preserved exactly by f(0)=P(0)=1. Hence both replacements have o(1) relative error to the positive saddle expression. This proves (4) for the exact physical coefficients. In particular (4) remains valid at q tending to zero, no lower bound on D/sqrt W is needed.

## 3. Actual fixed-fraction direct free-source compensation

Use actual literal unmarked open-flight transfer 1403c484, exact endpoint densities and connector pressure laws as 13931805 §4. Let W_min=min_{m in canonical band}m/d∼N^(1/3). Choose a fixed small ε>0 and actual core fine chart group of dimension D₊=ε W_min(1+o1) (rounding negligible, many more charts available from return-free packing with T=O(log R)). Add disjoint coarse microthin chart tag group with D5=L0 p^(-3)D₊(1+o1) as before. Both use original actual connectors, exact duration-independent Gibbs endpoint densities, and actual unaltered primitive phases. Permit all independent source durations with lower length d, total source counts K=ceil(A D₊) with A fixed large depending on log bounds including tag group; ε chosen small after A,L0,p. Physical source/finite-shadow/endpoint transfer errors are exp(−c sqrt N+O(K log N))=o(1) even at this fixed fraction of W (the absolute chart/duration/schedule entropy is inside O(KlogN)). No polynomial endpoint-density error is multiplied by the large selected unsigned throughput.

For Beta a∈[0,1] and evaluation t=m/N use h_{N,a}(z)=D₊^-1 log[H₊(z(1−a))/H₊(−za)] or the same with the entire tag exponential. Both logarithms are holomorphic, real-on-real, vanish at zero, and uniformly bounded on a fixed disk radius >b. The tag is exactly Z5 z^5((1−a)^5+a^5)/5 in the log, not a phase-dependent selection. For the untagged field, h_{N,a}(t)→h_p(t(1−a))−h_p(−ta) uniformly, with h_p(z)=−pz−log(1−pz); at a=0 this exceeds a positive constant uniformly on the canonical band, hence so on a fixed neighborhood of 0. For the tagged field, its real pressure is ≤−c<0 uniformly over the entire Beta interval and canonical band by the fixed L0 choice, as 13931805. In (4) the pressure correction O(D₊²/W) is O(ε D₊); choose ε small enough that it is at most half these fixed positive/negative margins. The exact signed transform is eventually positive uniformly for both fields at each a, with untagged magnitude ≥exp(c'D₊) on the positive fixed neighborhood, tagged magnitude ≤exp(−c'D₊) everywhere. Thus integrating over a gives the original untagged direct transformed R ≥exp(c''D₊), and combined tagged transformed R=o(1), absolute. Subtract the preserved constant 1 to obtain the direct G response. The zero-tag physical sublibrary in the combined library is the same untagged library with the common K cutoff, and all nonzero-tag classes are disjoint by intrinsic relative cycle chart color. As in 13931805 the true rooted two-cycle duration output introduces precisely t w(t), not the full triangle w(t). Therefore

    W₊ ≥ exp(c N^(1/3)),
    W_combined = −∫ w(t)t dt+o(1)=−4+o(1),
    W_nonzero tag=−W₊−4+o(1).

This explicit actual direct signed compensation uses a small but fixed positive fraction of the allowed source-count scale K≈W, rather than a subpower of W. It is still an intentionally selected family, not saturation of all chart colors/relative types at the physical cutoff. A full two-variable reflected-triangle saddle requires additional uniform low-j and finite cutoff cancellation control; the theorem here is only the unmarked direct two-single-cycle library. No claim is made for marked induced traces or for exhaustion of W6/J₂.
