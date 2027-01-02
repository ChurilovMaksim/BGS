# Actual soft induced occupation: exponential signed off-mean strip erasure by classical pressure

**Native theorem candidate.** Use exactly the literal U_N, actual AW positive soft aperture C=AW(g), its moving ball and buffered half-transition plateau as in 9cb55550. Write a=Tr C/N, r=aN (true effective rank), B=C(I−C), F_m(w)=Tr([(I−C)+wC]U)^m. Fix a sufficiently small absolute gamma>0, e.g. gamma=1/10. Then uniformly m∼N, 0≤k≤m,
    |[w^k]F_m(w)| ≤ C sqrt(N/a) exp[−(log N)^gamma |k−am|/m].
In particular for every fixed eps>0 and |k−am|≥eps a m, the active signed induced coefficient
    |[z^m]Tr S(z)^k| ≤ C (k/r) sqrt(r) exp[−eps a (log N)^gamma]
for k≥1, by the exact soft Schur coefficient relation. This is a genuine o(sqrt(r)) signed bound outside the relative occupation strip when k~r, substantially stronger than the natural scale cap. It does NOT give o(sqrt(r)) inside the central strip or evaluate J2.

## 1. Polar contour, fixed short similarity and ordinary symbol comparison

Use h=1/N, L=floor(c logN) with c fixed sufficiently small for actual logarithmic Egorov (all finite symbol derivative orders below). Set lambda0=(log N)^gamma, choose u=±lambda0/m (also allow u=0), and write w=e^{u+iθ}. Let J=O(logN) be the actual physical two-sided soft damping block of 9cb55550. Fix large constant K and theta2²=K J lambda0/m. Then theta2→0, and inside |θ|≤theta2, D_w=I+(w−1)C invertible. Its exact normal polar factor is K_w=e^{-H_w}V_w, V_w unitary and ||V_w−U||≤C(|u|+|θ|). Uniform scalar Taylor on c∈[0,1] of log(1+c(e^ζ−1)) at ζ=u+iθ yields
    H_w = −u C +(θ²−u²)B/2 + O_op((|u|+|θ|)^3).
(The coefficient B=c(1−c) is exact.) On this contour m[u²+(|u|+|θ|)^3]=o(1), so H_w=−uC+θ²B/2+o_op(1/m). It is selfadjoint but may be signed when u>0; positivity of H is unnecessary in the next similarity.

Apply the same finite coboundary similarity as in 9cb55550 §3 (c3d1e08e): for bounded selfadjoint H of this small norm and unitary V, choose W as the real triangular sum of V^t H V^-t making H+W−V W V^-1=H_L. Then ||W||=O(L||H||) and expanding exp(W), exp(−H) and exp(−V W V^-1) through first order gives
    e^{-W} (e^{-H}V) e^W = e^{-H_L}V + O(L²||H||²)
with W sign taken according to the displayed coboundary. This proof works for signed H and uses only actual matrix norms. Since m L²(u+θ²)²=o(1), singular value perturbation and multiplicative eigenvalue majorization as in 9cb yield
    |F_m(w)| ≤ (1+o1) Tr exp(−m H_{w,L}).
Both exp factors have smallest singular value ≥exp(−C(|u|+θ²))≥1−o(1); hence additive perturbation costs multiplicative exp(o(1)) after m powers even when some H eigenvalues are negative. Exact similarity preserves trace and eigenvalues.

Replace conjugations by V_w in H_{w,L} with U: elementary unitary telescoping error multiplied by m is O(m L(|u|+θ²)(|u|+|θ|))=o(1) even at θ2. Define C_L=L^-1 Σ_{t<L} U^t C U^-t; B_L analogous, positive. Thus
    |F_m(w)| ≤ (1+o1) Tr exp(m u C_L−mθ² B_L/2).
Put λ=min(mθ²,lambda0); since B_L≥0, eigenvalue ordering allows replacement of mθ² by λ in this upper bound. Ordinary actual Egorov/AW product comparison at T=L (same verified logarithmic fractions of 62959c7c and 9cb) gives
    C_L=AW(g_L)+O(N^-c1),
    B_L=AW(b_L)+O(N^-c1),
where g_L=L^-1 Σ_{t<L} g∘F^-t and b_L similarly for b=g(1−g). The direction F^-t is from U^t conjugation, immaterial for invariant-volume average. Derivatives of g,b are fixed polylog before iteration, and c in L chosen to retain fixed polynomial bound on errors. Since m|u|,λ≤lambda0, trace exponential eigenvalue comparison incurs exp[o(1)] only.

For the exact normalized AW continuous tight frame, convexity gives finite-dimensional Berezin–Lieb inequality Tr exp(AW(f))/N≤∫ exp(f) da for real f: if ψ_j is eigenbasis of AW(f), the eigenvalue is expectation of f under the normalized positive coherent density |⟨ψ_j,v_x⟩|² dmeasure; apply scalar Jensen, sum using completeness. If the torus AW uses discrete normalized frame, apply identical Jensen to the discrete mean, then replace it by area for the smooth scalar exp(f), whose fixed derivatives are N^o(1) (exp(O(lambda0))=N^o(1)) after selecting c in L smaller for the required derivative order. More precisely f uses g_L,b_L with fixed derivatives N^{C c} polylog and alias estimates by Fourier decay of order >2; at most a fixed polynomial N^{C'c} cost times N^-s and choose c. The alias error is polynomial N^-c2, relative negligible since exp(f)≥exp(−C lambda0)=N^-o(1). Thus
    |F_m(w)| ≤ C N ∫ exp[(m u)g_L−(λ/2)b_L] da.

## 2. Actual finite-window Gibbs moment bound

Set H=(m u g−λ b/2)/L a real physical Hölder potential. All moving plateau families here have uniformly bounded sup and first derivative ≤log^D N for fixed D; choose fixed small α>0 so their C^α seminorms ≤log^ε N by interpolation, with 2gamma+2eps<1. The actual Markov symbolic coding is fixed Hölder; after composition choose the symbolic Hölder exponent accordingly. Thus H norm ≤C lambda0 log^eps/L=o(1), and L||H||²=O(log^{2gamma+2eps−1}N)=o(1).

We record the exact finite-window Gibbs moment input, not a periodic partition substitution. For the actual mixing finite Markov coding of invariant area with fixed Hölder Gibbs potential f, replace f by its normalized one-sided future-cohomologous potential (transfer L_f1=1) and H by its future-cohomologous representative H_+; the latter replacement costs factor exp(O(||H||_α)) in every orbit sum by the usual summable stable-history Hölder series. The same bounded cohomology and spectral transfer perturbation are the maintained weighted_periodic_equidistribution.md inputs. In normalized invariant symbolic probability, shift invariance and transfer duality give
    ∫ exp(S_L H_+) dμ = ∫ L_{f+H_+}^L 1 dμ.
On a fixed sufficiently small real Hölder ball about f, isolated positive simple leading eigenvalue is exp(P(f+H_+)−P(f)), uniform spectral gap and bounded spectral projection/complement powers. Therefore the right side is ≤C exp[L (P(f+H)-P(f))], with fixed C. Pullback to the physical coding preserves area expectation; negative-date sums have the same law by stationarity. Analytic pressure Taylor at fixed f gives derivative ∫H da and quadratic error C||H||². All pressure normalization and measure conventions are unchanged; no claim of independence of long trajectories. It follows
    ∫ exp[(m u)g_L−(λ/2)b_L] da
      ≤ C exp[m u ∫g da − (λ/2)∫b da +o(1)].
Actual half plateau gives ∫b≥c a, while ∫g differs from exact a by N^-1+o1 (or arbitrary-power alias) and m|u|≤lambda0. Thus inside theta2 uniformly
    |F_m(e^{u+iθ})|≤C N exp[m u a − c a min(mθ²,lambda0)].

## 3. Outer arc and signed Cauchy coefficient

For |θ|≥theta2, the actual unit-circle two-sided damping gives ||K_{e^{iθ}}^J||≤1−c θ² (decrease c on principal angles). The radial factor changes one step by O(|u|) and its norm is at most exp(|u|); J-fold telescope gives O(J|u| exp(J|u|))=O(J lambda0/m). Choose K large enough that this correction is at most cθ²/2, uniformly across outer arc. Thus outer trace bound is C N exp(−c' m θ²/J), including bounded incomplete block exp(J|u|)=1+o1. Cauchy absolute integral along circle radius exp(u) includes factor exp(−u k). On outer arc this is ≤exp(lambda0) for all 0≤k≤m, while exp[−c' m theta2²/(2J)]≤exp(−D lambda0) for arbitrarily large fixed D by choosing K. Hence outer integral after Cauchy is O(N sqrt(J/m) exp(−D lambda0)), negligible relative to sqrt(N/a) exp(−lambda0 |k/m−a|), even for maximum displacement.

Inside theta2, integrate exp(−ca min(mθ²,lambda0)). The uncapped Gaussian integral is O((ma)^−1/2). Capped tail at θ≥sqrt(lambda0/m) has integral ≤C theta2 exp(−ca lambda0), negligible relative (ma)^−1/2 because a is inverse iterated-log squared and a lambda0≫loglogN. Thus
    |[w^k]F_m(w)|≤C sqrt(N/a) exp[u(am−k)].
Choose u=lambda0/m for k≥am, u=−lambda0/m for k≤am. This proves asserted signed exponential off-mean cap for every k. For exact central k it reproduces 9cb55550 cap, and for k∼r outside any fixed relative strip yields o(sqrt(r)) after the Schur coefficient multiplier. No statement about adding literal W6 hard marks.

## Scope

The spatial pressure step uses actual native classical dynamics and positive AW trace convexity to improve the contour cap without exceptional HS fraction. It is an upper bound, not a signed normalized Gaussian ratio: at w=1 it gives only |Tr U^m|≤CN. Central occupation coefficients k=am+O(m/lambda0) remain unestimated at natural cancellation scale; summing coherent central k across the clock is precisely the unresolved form factor. The explicit soft cyclic clustered comparator has exact binomial coefficient peak at k≈am and satisfies even stronger tails, so this improvement cannot alone imply J2. Genuine native closed-word phase information is still required.
