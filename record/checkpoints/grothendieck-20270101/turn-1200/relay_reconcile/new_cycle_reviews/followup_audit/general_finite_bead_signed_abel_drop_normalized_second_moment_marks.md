# Finite signed Abel-drop criterion for normalized iid positive finite-second marks

**Companion extension, candidate for independent review.** The exact finite signed rank-one Abel-drop estimate, source 59394f41d0e7d45ca4b02d2ce7c1eef5edc88b43615609656a3b77c7adde26a9, holds not only for normalized Dirichlet marks, but for normalized arbitrary iid strictly positive raw marks E_j of mean one and finite second moment. Put S=Σ E_j and e_j=N E_j/S, so actual reflector weights sum N. The level distribution remains arbitrary independent finite real h (equivalently nontrivial independent phase), and multiplicities allowed. No mark negative-log or fourth moment. Constants depend on raw mark law, ν and fixed R0; original inequality and TRACE2412 interface unchanged. Actual native BGS Haar case was already covered; no new native q estimate or full weak stationarity.

## Uniform normalized mark variance

For N≥2 choose δ,p>0 with P(E≥δ)=p. Binomial Chernoff gives P(S<cN)≤e^(-c'N), since at least δ per retained mark. On S≥cN, e_i²≤C E_i²; otherwise e_i≤N. Consequently E e_i²≤C E E_i²+N²e^(-c'N)≤C. Exchangeability and Σe_i=N give E e_i=1, off-diagonal covariance −Var e_i/(N−1), hence the variance of Σ(e_i−1)c_i is ≤CΣ|c_i|² even for complex coefficients (center the vector). N=1 noise is zero. At finite circular field height y use the exact centered cot coefficient in original finite theorem; its improved kernel bound is

    E(|ξ_y|²|X) ≤ C v_y a_N(y),
    a_N(y)=(2π/N)e^(−2πy/N)/sinh(2πy/N) ≤ 1/y.

For y≥N, a_N(y)≤(C/N)e^(−4πy/N). The positive normalization log also has E[(log(S/N))_+²]≤E[(S/N−1)²]=σ²/N, crucial even when raw upper tail is heavy.

## Circular weighted Palm-thinning substitute for mark negative log

The stationary old process with uniform root on length-N circle has N labels, intensity one (repetitions permitted). Lift periodic positions to an ordered array; the average cyclic label gap is exactly one, also with ties. On nonempty Bernoulli retained set B_i=1_{E_i≥δ}, assign each old label to next retained cyclic label y(i) (including itself); use its clockwise lifted displacement L_i∈[0,N). Multiplicity M_{y(i)} equals its consecutive assignment run. Under old Palm (uniform index) and marks, E[L_i;nonempty]≤Σ_{j≥0}(1−p)^(j+1) E^0 gap_j=(1−p)/p, because the number of failed trials before success is bounded by geometric tail and independent of old array. The run M, on nonempty set, is bounded by forward/backward geometric waiting lengths truncated at N; E[log² M;nonempty]≤C. The empty event is treated separately. The periodic Cauchy kernel K_R^N=Σ_{k∈Z}K_R(·+kN), integral over one circle π, satisfies K_R^N(u)/K_R^N(u−L)≤2(1+(L/R)^2) termwise. Normalize a_i=K_R^N(x−x_i)/v_R(x); positive regrouping v_thin=Σ_i K_R^N(x−y(i))/M_y. As in stationary companion adb299ad, weighted negative-log Jensen and finite uniform-root Campbell give

    E[v_R (-log s_raw)_+²;nonempty]≤C,  R≥1,
    s_raw=(Σ E_i K_R^N(x−x_i))/v_R(x),

with no assumption on individual raw mark log. Since max a_i≤(π/N)coth(πR/N)/v_R, effective mass 1/max a_i ≥c v_R min(R,N). Weighted Bernoulli Chernoff yields P(s_raw<δp/2|X)≤exp(−c v_R min(R,N)); the proof is identical exponential mgf with scaled a_i≤1 as in (B) of stationary companion. On empty event all B_i=0 (prob (1−p)^N), use only normalized actual field s=e_i-weighted v/v_R, never logs of raw marks. Since normalized total mass N, `π tanh(πR/N)≤v^m_R,v_R≤π coth(πR/N)`, hence s≥tanh²(πR/N), and L_s≤C log(2+N/R). Its weighted expectation on empty is ≤π C(1−p)^N log(2+N/R). On nonempty use `s=s_raw/(S/N)`, so negative log parts ≤L_raw+(log(S/N))_+.

## Sign-sensitive global drift and weighted integrability of normalization error

For w=F_R=u−iv, d=|w−w0|, A=|w−h|≥ε, t=v a_N(R)/A², the original finite conditional drift Q_h and monotonicity M_h satisfy final-segment estimate M_h≥c d v/A² min(d,A). Conditional second variance gives P_bad=P(|ξ|>A/2|X,h)≤Ct, and E[|ξ|/A;bad]≤Ct by Cauchy. As in stationary adb299ad proof, angular and positive-log/linear terms cost Cdt. Negative log harms only v>π and is multiplied by v−π≤min(d,v). Its bad-event loss log(A/v) costs ≤C d t log(A/v) only if v>π. For d≤A use Young against M_h≥cd²v/A² to lose ≤M_h/4+C (v/A²)log²(A/v)a_N²≤M_h/4+C/R² since v>π. For d>A ratio to M_h ≤C a_N log(A/v)/A≤C/R and absorb. Cdt term absorbed as in stationary proof. On nonempty thinning, L_raw beyond constant |log(δp/2)| occurs with probability ≤exp(−c v min(R,N)); weighted residual harmful v>π by Cauchy and uniform weighted log² gives ≤C exp(−c min(R,N)) (the actual log term is only on bad). Empty event residual ≤C(1−p)^N log(2+N/R).

The extra `(log(S/N))_+` term, conditionally on X,h, gives on bad at most `√(σ²/N)√(C t)` before multiplication by min(d,v). This needs no independence of ξ and S. For d≤A, Young against M_h≥c d² v/A² gives a loss ≤M_h/4+C a_N(R)/N. For d>A relative loss ≤C sqrt(a_N/(Nv))≤C/sqrt(NRπ) since v>π, absorb at large R. Thus no uniform exponential upper tail of S/N has been assumed or needed.

For R≥C0N, all old and marked fields are deterministically within C exp(−2πR/N) of w0 (sum of N centered cot coefficients with positive total weights N), so ξ uniformly tiny and A≥v≥π/2; choose C0 fixed so bad event impossible. Raw/empty residuals described above are needed only R≤C0N, where exp(−c min(R,N))≤exp(−c'R), and (1−p)^N log(2+N/R)≤C exp(−c'R) when R≥1. Thus their unconditional weighted drift loss is exponentially small in R uniformly N. Near singular A≤ε implies v≤ε<π and harmful negative log never appears; Jensen upper log and bounded angle sign as stationary uniform-h proof, using second variance a_N≤1/R. Compact independent ν mass and uniform error now give

    E Q_H ≥ c_ν e_N(R) − C/R² − C a_N(R)/N − C e^(−c'R),
    e_N(R)=E Ψ(|F_R−w0|).

Exact finite signed drift identity and Fourier Abel relation (2),(3) from source 59394f41 depend only normalized sum N, not Dirichlet; arbitrary-phase h centering log via bounded harmonic tests holds as before. Thus E Q_H≤2∫_R∞ ED_y²dy+π q_N(R). Crude bound D_y≤1/y initially yields e_N(R)≤C/R+C q_N(R), since a_N/N≤1/R. Bounded angle variance via finite second noise, half-height Poisson smoothing, then reinsertion give

    e_N(R)≤ C/R² + C a_N(R)/N + C q_N(R)
                 + C∫_R∞ y^(-2) q_N(y/2)dy.

The positive periodic broad-tail lifting and weighted Tonelli in original finite theorem give E L_N(U;4πR0)≤C∫_R0∞(1+log(2+r)) e_N(r)dr. The new normalization term is uniformly integrable: on R0≤r≤N use a_N≤1/r to get O((1+log N)^2/N); on r≥N use a_N≤C/N exp(−4πr/N) to get O((1+log N)/N). Same argument for N<R0 directly. Hence original one-width criterion

    E L_N(U;4πR0)≤ C[1+∫_(R0/2)∞(1+log(2+r)) q_N(r) dr]

holds in this additional general normalized iid finite-second class. No moment of log of raw marks or of h and no count moment/density assumption is introduced. Actual native Haar q_N and bounded weak stationarity remain open; this note is only an extension of general finite rank-one stability.
