# Two unknown heated sources: the unchanged full trace-OU comparator fails at every positive time, and maximally at every diverging microscopic age below macroscopic time

Let P_{t,x} be the complete spectrum of genuine normalized unitary B_t x (E B_t=e^{-t/2}I) after a single independent common rotation. Let G_{t,x} be the phase-hidden moving spectral prediction with independent proper-complex trace noises of variance v_j=1-e^{-jt} and means e^{-jt/2}p_j(x)e^{ijΘ}/sqrt j for one uniform Θ; p_j(x)=Tr x^j. For oriented laws retain the input phase, and in the OU predictor retain the usual independent determinant-circle heat from det(x). The two experiments below have identical initial determinant. Thus its comparison is unchanged by that additional component. Dimension N can range through all odd integers.

1. For **every** fixed t>0 there exist simple deterministic x_N,y_N with any prescribed common determinant whose distance in operator norm is O_t(1/N) and whose complete whitened initial displacement tends in l² to a single nonzero first mode up to their common phase. Nevertheless
```
 liminf TV(P_{t,x_N},P_{t,y_N}) > lim TV(G_{t,x_N},G_{t,y_N}).
```
The right side equals the limit of even the oriented Gaussian distance. This is a true positive gap, not just failure of one fit to a higher moment.
2. For **every** t_N↓0 with Nt_N→∞ there exist explicit simple spectra with any prescribed common determinant such that their full *oriented* trace-OU and determinant predictions have TV→0, whereas TV(P_{t_N,x_N},P_{t_N,y_N})→1 under the true heat even after optimal common output rotations of either law. The means of both sources are macroscopic; no contradiction with the all-source result comparing each separately **to Haar or the heated regular clock**. This maximal discrepancy holds along the actual specified joint time sequence, not iterated limits. Characterization of arbitrary pairs is not merely obtained by subtracting their damped trace vectors. Neither construction is a counterexample for the unheated native BGS map.

## 1. Simple nearby sources and control of the *entire* displaced trace vector

Use a common block of N-m distinct unit-circle eigenangles in a symmetric interval of radius N^{-3} about zero, plus the m midpoint clock angles θ_k=2π(k+1/2)/m, 0≤k<m. In the second source replace each θ_k by θ_k-(2d/m)sin θ_k, d>0. This preserves the determinant *exactly*, since Σ sin θ_k=0, and preserves simplicity and separation from the common cluster for m→∞, d bounded. The derivative of the angular change is between 1±2d/m. Rotate both matrices together if any prescribed determinant is required; the unchanged-heat projective problem is unaffected, and the difference of the Gaussian means gains only known componentwise phases. Choose diagonal matrices in this labeling; ||x-y||_op≤2d/m.

Write Δp_j=p_j(y)-p_j(x). Taylor expansion with |exp(iu)-1-iu|≤u²/2 gives, for every j≥1,
```
 Δp_j=d j [a_{j-1}-a_{j+1}]+r_j,       a_k=m^{-1}Σ exp(ikθ_l),
 |r_j|≤2j²d²/m,    a_k=0 unless m|k, in which case a_k=(-1)^{k/m}.                 (1)
```
In particular Δp_1=d+O(d²/m), real by the reflection symmetry. For fixed t,d and m→∞ the full whitened vector Δp_j e^{-jt/2}/sqrt(jv_j) tends in l² to the first coordinate d e^{-t/2}/sqrt(v_1). The aliases in (1) live at km±1 and their polynomial weights have exponential tails. At fixed t, the remainder has squared norm O_t(d⁴/m²).

For varying 0<t≤1 with mt→∞ the same decomposition yields the explicit uniform bound
```
 Σ_{j≥1} e^{-jt}|Δp_j|²/(jv_j)
    ≤ C [d²/t+d²m exp(-mt)+d⁴/(m²t⁴)].                                        (2)
```
At km±1, v_j≥1/2 eventually, and summing (km+1)e^{-kmt+t} costs O(m e^{-mt}). For the quadratic remainder, Σj³/(e^{jt}-1)≤C/t⁴ by splitting j≤1/t, where 1/(e^{jt}-1)≤1/(jt), and dyadic ranges or an exponential geometric bound above. This treats every true harmonic, not just a finite band. For equal Gaussian covariances the oriented KL equals the sum on the left of (2) exactly. The same-time determinant components coincide, and hiding the common angle cannot enlarge TV.

## 2. A first radial harmonic whose true fluctuation is *not* standard proper OU noise

Write T_j(u)=Tr[(B_u x)^j], m_j=T_j/N. Genuine matrix Itô gives
```
 dT_1=-(1/2)T_1 du+dM_1,     d[M_1,bar M_1]=du,     d[M_1,M_1]=-m_2 du,
 dm_2=-(m_2+m_1²)du + dM_2/N,     d[M_2,bar M_2]=4du.
```
These follow by contracting dB=i dH B-Bdu/2 with E[dH_{ab}dH_{cd}]=δ_ad δ_bc du/N. Put Z=T_1(t)-e^{-t/2}p_1(x). Exactly E|Z|²=v_1, and its real terminal martingale has bracket
```
 (1/2)∫₀ᵗ e^{-(t-u)}[1-Re m_2(u)]du.                                           (3)
```
Take first fixed t>0, c=1/(1+t²), and m=floor((1-c)N), d fixed and positive. The first two initial normalized moments of both arrays tend to c. Doob's inequality after the two integrating factors, |m_j|≤1, and triangular induction give uniformly in probability on [0,t]
```
 m_1(u)→ c e^{-u/2},           m_2(u)→e^{-u}(c-u c²).
```
Consequently the true real noise tends in law to a centered real normal of variance
```
 σ²=(1/2)[v_1-e^{-t}(tc-t²c²/2)] < v_1/2.                                     (4)
```
Its positivity follows from (3) and c<1. For completeness, applying the complex exponential martingale to the real part gives E exp(iξ Re Z + ξ² bracket/2)=1, and (3) is uniformly bounded and converges in probability to σ². This yields the Gaussian characteristic function without asserting that conditioning on a random bracket gives a normal law. Formula (3) is also the first-mode instance of the general source-dependent Gaussian path theorem (source 5987602d…), not a new general CLT.

The first input trace is positive real and asymptotic to cN; the second exceeds it by d+o(1). Since E|Z|²≤1, the rotation-invariant modulus satisfies |T_1(t)|=e^{-t/2}p_1(x)+Re Z+o_P(1), under either respective input. In general for positive a, 0≤|a+z|-a-Re z≤4|z|²/a (separate |z|≤a/2). Threshold between the two centers. This gives
```
 liminf TV(P_{t,x},P_{t,y}) ≥ 2Φ(d e^{-t/2}/(2σ))-1.
```
Two proper-complex Gaussian product laws of equal covariance and whitened displacement norm r have oriented TV 2Φ(r/sqrt 2)-1 by the real linear likelihood. The full common-phase Gaussian TV is at most that value; it actually tends to the same value because its first unwhitened mean is macroscopic, and its first modulus sees the common radial displacement using variance v_1/2. Thus the Gaussian limiting TV is exactly 2Φ(d e^{-t/2}/sqrt(2v_1))-1. The strict comparison follows by (4) and 0<tc≤1/2. One physical fluctuation detects *more* than the whole proposed Gaussian experiment allows, even before hiding phase in the latter.

## 3. Complete discrepancy throughout every mesoscopic physical-time regime

Let t=t_N↓0, Nt→∞. Put m=floor(sqrt(N/t)), ε=t+m/N, d=sqrt(t) ε^{1/4}. Then m/N→0, mt→∞, d²/t=sqrt ε→0. All three terms of (2) tend to zero: the alias term is (d²/t)(mt)e^{-mt}, and d⁴/(m²t⁴)=(d²/t)²/(mt)². Hence the full oriented OU predictions become indistinguishable by Pinsker, also if the common phase is erased.

For the genuine spectra initially 1-Re m_2(0)≤2m/N+O(N^{-6}) under either source, simply by the size of the unchanged central cluster. The true two-mode drift and |m_j|≤1 give |E m_2(u)-m_2(0)|≤2u. From (3),
```
 E(Re Z)² ≤ C t(t+m/N+N^{-6})=O(t ε)=o(d²).
```
The modulus linearization error is O_P(t/N)=o_P(d), since the deterministic first center is asymptotic to N and E|Z|²≤t. The two centers differ by e^{-t/2}(d+O(d²/m))=(1+o(1))d. A midpoint threshold of the *first true trace modulus alone* therefore has false positive and false negative probabilities tending to zero. This proves true TV→1 even for arbitrarily adaptive common rotations (the statistic is exactly invariant), while the oriented full predictive TV→0. No unspecified stochastic error after a stopping time or inaccessible microscopic eigenvalue gap is used.

**Interpretation.** The defective large mean at first frequency by itself is not enough to diagnose the pair: both starts have essentially the same macroscopic trace profile and same determinant. It is the true phase-dependent *second* free moment in (3) that sharply suppresses radial noise in comparison with the homogeneous OU covariance. Using a source-dependent nonlinear mean/covariance for a finite set of trace observables is a different experiment; this counterexample does not rule that out.
