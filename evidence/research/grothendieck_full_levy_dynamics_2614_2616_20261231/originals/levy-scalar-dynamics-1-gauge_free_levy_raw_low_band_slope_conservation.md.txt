# Exact raw low-frequency form-factor slope conservation under finite microscopic cot-level Lévy flow

For any finite deterministic unitary, including the original native U_N, define normalized traces q_m=N^−1 Tr U^m. Let P_t^N be the auxiliary actual central rank-one cot-level Lévy semigroup. Write

    A_m(t)=P_t^N |q_m|²(U_N),   S_N(t,η)=Σ_{1≤m≤ηN} A_m(t).

For all N≥2, all η,t>0 and every starting spectrum we prove

    exp(−4πtη) S_N(0,η) ≤ S_N(t,η)
                       ≤ S_N(0,η)+π e² t η².              (1)

Consequently the extended raw low-band slope
B(t)=limsup_{η↓0} η^−1 limsup_N S_N(t,η) is **exactly invariant for each fixed microscopic Lévy time**, even when infinite or with escaped pair/intensity defects. The result also applies along any chosen dimension subsequence and to time t=t(η) after the dimension-first limit if ηt(η)→0. If only ηt(η) is bounded it gives equivalence of finiteness of the two slopes. This is an exact quadratic-entropy consequence, not a proof of finite native B or a replacement of the physical spectrum.

## 1. Holomorphic trace decay and nonnegative jump production

For ζ=e^{iφ}, write R_{v,ζ}=I+(ζ−1) vv* for a normalized Haar probe v and angular reflection. For fixed U,v, p_m(R_{v,ζ}U)=Tr(R_{v,ζ}U)^m is a polynomial Σ_{k=0}^m a_k ζ^k. Under the symmetric cot measure dφ/(2sin²(φ/2)), the PV integral of ζ^k−1 is −2π k for k≥0: the imaginary part is odd and the real integral is the elementary Fejér geometric-series identity. The derivative at ζ=1 gives

    Σ k a_k = m Tr(vv* U^m),

by differentiating the product and using cyclic trace. Averaging v, E vv*=I/N, gives the exact

    J_N p_m = −2π (m/N) p_m.

No representation-theoretic decomposition is needed, and all powers are positive integer. The generator product rule therefore yields

    J_N |q_m|² = −4π (m/N)|q_m|²
          + E_v ∫_R |q_m(R_{v,z}U)−q_m(U)|² dz.

The nonnegative integral is ordinary and finite: at fixed N,m the smooth finite trace variation is O(1/|z|) as reflected phase approaches zero. The two linear terms use the symmetric PV. Averaging at time t and applying the finite semigroup differentiation justified by the symmetric truncation construction, we get

    A_m'(t)=−4π (m/N) A_m(t)+P_m(t),                      (2)

where P_m(t)≥0 is the flow average of the displayed jump square. Thus Duhamel gives the exact A_m(t)=exp(−4πmt/N) A_m(0)+∫_0^t exp(−4πm(t−s)/N)P_m(s)ds.

## 2. Positive production at small clocks from the quadratic Poisson jump identity

For h>0 the finite normalized positive Cauchy density at uniform origin X has the exact Fourier expansion

    X_h(U;X)=1+2 Re Σ_{m≥1} e^−hm/N q_m(U)e^(2π i m X),

up to the harmless common sign convention. Fix a rank-one reflection (same v,z for every origin before averaging). Both spectra have unit first intensity, so ΔX_h has no constant mode. Fourier Parseval yields exactly

    E_X |Δ X_h|²=2 Σ_{m≥1} e^−2hm/N |Δ q_m|².

All nonnegative terms can be integrated and flow-averaged by Tonelli; the rank-one update commutes with the common origin rotation, and no origin-dependent probe is introduced. On the other hand the exact quadratic cot-level residue identity of the generator source gives at each origin and Haar mark, after its harmless real gauge translation,

    ∫_R |Δ X_h|² dz= 2π |∂_h H_v|²/b,

where b=Re H_v(h)>0. It follows directly by integrating the squared rational density increment (odd cross term vanishes). The exact finite per-label derivative bound |∂_h H_v|≤b/h and E_X b=1 imply

    2 Σ_{m≥1} e^−2hm/N P_m(t)
        = E_{flow,X,v} ∫ |Δ X_h|² dz
        ≤ 2π/h²                                        (3)

for every N,t,h, with no second count moment assumption (all identities here are finite). This is the quadratic entropy production underlying the broad Laplace theorem, now kept as its complete positive Fourier sum. Choosing h=1/η gives

    Σ_{1≤m≤ηN} P_m(t) ≤ π e² η².                        (4)

Indeed the positive exponential weights on this low band are at least e^−2. Repetitions, empty low bands and any starting unitary are admitted.

## 3. Exact conservation law

Sum the Duhamel identity from (2) over m≤ηN. Lower bound the decay factor by exp(−4πtη) and discard the nonnegative production. Upper bound the factor by one and apply (4) inside the time integral. This is exactly (1).

Divide by η, take dimension limsup and then η→0 in the required order. At each fixed t the lower multiplicative factor tends to one and the upper additional error is πe² tη→0, proving equality of B(t),B(0) as extended nonnegative quantities. The same proof works with times depending on η as stated. In particular a finite nonzero microscopic rank-one Lévy age cannot eliminate an initially infinite raw zero-frequency slope; the large-time pointwise bounded scalar ratio relaxation is therefore compatible with hidden pair moment defects not controlled by weak laws.

This provides a precise connection between the broad entropy transport, the raw positive form-factor slope, and the same-density scalar relaxation mechanism. It does not show that the actual native initial B is finite (or zero), solve the signed compact interior residual, evaluate J2, or infer unbounded pair uniform integrability from bounded scalar convergence.
