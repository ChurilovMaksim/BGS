# A single true cut attains the optimal operator resolution of projective heat and breaks the entire two-source trace-OU prediction

Let 0<t=t_N≤T<∞ and Nt_N→∞ on odd dimensions. Put P_x=Law(spec(B_t x)) after one independent uniform common rotation, with E B_t=e^{-t/2}I. The spectra are completely observed and their relative angular origin is unknown. Let G_x be the **oriented** whole moving Gaussian trace-product predictor: independent proper-complex coordinates with means e^{-jt/2}p_j(x)/sqrt j and variances 1-e^{-jt}, optionally also an independent circle determinant heat with the correct input determinant. Its barred version uses one common angle. These are models for comparison; when both initial spectra are macroscopically nonuniform we do not impose an unjustified simulator.

For every radius sequence r_N≥0,
```
 sup_{x,y simple, same prescribed det, ||x-y||_op≤r_N} TV(P_x,P_y)→1
                       if and only if                 N r_N/sqrt(t_N)→∞.              (1)
```
The upper statement even holds for unrestricted full-matrix observed heat with arbitrary inputs. In the lower direction one can simultaneously ensure **TV(G_x,G_y)→0 even before erasing the origins**. Consequently the worst possible error of the two-arbitrary-source full-Gaussian TV comparison tends to its maximal value one throughout this window, even at *every fixed positive physical time*, including after the free unitary Brownian spectrum has filled the circle. The required operator displacements can exceed sqrt(t)/N by an arbitrarily slowly diverging factor. On the other hand r_N=o(sqrt(t)/N) implies the supremum of the true distances tends to zero. At bounded nonzero normalized radius only a strict upper bound away from one is asserted here. For a metric on eigenvalue multisets one may also minimize the operator distance over matching orthonormal eigenbases, since class heat is invariant under conjugation.

The genuine observed separating statistic uses **one harmonic higher than the perturbation**: the finite character coefficient of p_1 p_k in heat-applied p_{k+1} carries the displacement into a channel invisible to all uncorrelated OU coordinates. This is not a microscopic BGS counterexample, and it does not affect a comparison of an arbitrary source with the heated clock or Haar.

## 1. Universal true upper bound at bounded normalized radius

For the bi-invariant metric ||H||_g²=N Tr(H²), choose a shortest Hermitian logarithm e^{iH}x=y. The full heat endpoint laws satisfy
```
 D(Law(B_t x)||Law(B_t y)) ≤ N Tr(H²)/(2t).
```
Indeed in the left Brownian SDE form the path B_s e^{i(1-s/t)H}x. It starts at y, ends at B_t x, and has, relative to standard Brownian motion from y, an additional adapted left drift given by conjugating -iH/t by B_s. Its physical norm is exactly ||H||_g/t. Girsanov changes this controlled path to an ordinary Brownian path from y; its deterministic bounded energy integral gives relative entropy at most ||H||_g²/(2t) by data processing. Equivalently feed Brownian driving noise the opposite compensating adapted drift and change measure by its exponential martingale, which is integrable since the norm is deterministic. If ||x-y||_op≤r, the least principal eigenangles satisfy ||H||_op≤(π/2)r. Thus the KL is at most π²N²r²/(8t), also after taking spectra or erasing an angle. Jensen gives affinity≥exp(-D/2), and Cauchy–Schwarz gives TV≤sqrt(1-affinity²): uniformly bounded normalized radii cannot lead to full separation. At normalized radius tending to zero the same bound tends to zero. A bounded subsequence proves necessity in (1) without presuming the normalized radii have a limit.

## 2. A single exact full-matrix heat coefficient

Fix k≥2, n=k+1≤N. If two deterministic starts have identical traces through n except for p_k, the sole term of weight n whose value can differ is the monomial p_1 p_k. Its coefficient in P_t p_n (the normalized unitary heat applied to the n-th unnormalized power sum) is *exactly*
```
 C_{k,N}(t)=-(2/k) exp(-(k+1)t/2) sinh(t k(k+1)/(2N)).                           (2)
```
For a direct verification, the Frobenius hook expansion gives p_n=Σ_{ℓ=0}^{k}(-1)^ℓ s_{(n-ℓ,1^ℓ)}. The group heat multiplies each Schur hook by exp(-nt/2-t n(n-1-2ℓ)/(2N)), the true finite Casimir in these units. The scalar multiplying the (k,1) power-sum in that Schur polynomial is χ_ℓ((k,1))/k. Its character generating polynomial is 1-(-u)^k: taking exterior powers of the standard permutation representation on n letters modulo its constant line, the k-cycle and fixed point give (1-(-u)^k)(1+u)/(1+u). Thus only the two endpoint hooks remain with opposite signs in the Frobenius sum; this is (2). These are the standard symmetric-group character formulas, not a long-time heuristic or a new identity for all heat moments. In particular
```
 |Δ E p_n(B_t x)| ≥ t n e^{-nt/2} |p_1 Δp_k|/N                                  (3)
```
by sinh u≥u. Importantly, the two backgrounds themselves may have large traces at every frequency. In (3) all the other terms cancel as actual polynomials, without any error from a high-dimensional drift expansion.

For every deterministic start the real and imaginary parts of p_n on U(N) are n-Lipschitz in the physical metric. Indeed |d p_n(iHU)|=n|Tr(HU^n)|≤n sqrt(N Tr H²). Coupling starts with the same increments preserves a Lipschitz bound under the heat semigroup. The bracket of the conditional-expectation martingale of a terminal real Lipschitz test is bounded by the squared Lipschitz constant, so each variance is ≤tn². This can equally be seen by the heat semigroup energy identity. Therefore p_n−E p_n=O_P(n sqrt t), uniformly in dimension, order, and deterministic start. The next construction keeps p_1≥cN initially, real. Its heated phase differs from zero by O_P(sqrt(t)/N) because p_1 has exact real mean e^{-t/2}p_1(initial) and variance ≤2t, and t≤T. Hence the exactly rotation-invariant observable
```
 X_n=Re[p_n(B_t x) exp(-in arg p_1(B_t x))]
```
is within O_P(n sqrt t) of Re E p_n(B_t x): the additional recentering cost is ≤nN |arg p_1|. Define X_n arbitrarily when p_1=0. All the source traces in the next section are real, so the real-part mean difference is the full real quantity in (3).

## 3. Actual simple symmetric reservoirs, exact determinant, and all-harmonic TV cost

Assume ω=N r_N/sqrt t→∞. Choose
```
 L=min{sqrt(log(N+1)), (Nt)^{1/4}, log(1+ω)},   k=floor(L/t),    w=kt.
```
Then w∼L→∞, k→∞, k=o(N) and t k²/N=o(1). The latter is not needed for the sinh lower bound but shows the ordinary first-cut regime is sufficient. Put
```
 A=t^{-1/2} w^{1/4},                D=e^{w/2}A.
```
D=o(N): since Nt→∞, t^{-1/2}≤sqrt N eventually and e^{w/2}w^{1/4}=N^{o(1)}. Let m=2k floor(N/(4k)), between N/3 and N/2 for all sufficiently large N. There will be m adjustable eigenangles in k-fold symmetric polygons, the remaining N-m distinct angles in a common symmetric cluster of radius N^{-3} centered at 0. For M=m/(2k) choose M distinct u_l∈[.7,.8], and for each l put two regular k-gons at base angles ±u_l/k, meaning all roots with phases (2πs±u_l)/k, 0≤s<k. Under the second input replace each u_l by u_l+v with a common v∈[0,.1]. Distinctness within and between polygons and from the near-zero cluster holds for every v, including endpoints. Opposite shifts occur in pairs, so determinants agree exactly; if desired a common scalar rotation prescribes their value without affecting either projective true law or any distance of the two oriented predictions taken together.

Every reservoir harmonic not divisible by k is zero for both starts. For j=k the difference is
```
 Δp_k=2k Σ_l [cos(u_l+v)-cos u_l].
```
Its absolute value grows continuously from zero with derivative between two fixed positive constant multiples of m, uniformly up to v=.1. Hence there exists v=O(D/m) such that Δp_k=−D, since D=o(N). For all positive integers l', the cosine Lipschitz bound gives at j=l'k
```
 |Δp_{l'k}|≤m l' v≤C l' D.
```
Thus the full oriented Gaussian KL equals exactly the whitened displacement energy (and plus zero from determinant):
```
 Σ_{j≥1}|Δp_j|²/[j(e^{jt}-1)]
   ≤ (C D²/k) Σ_{l'≥1} l'/(e^{l'w}-1)
   ≤ C D²e^{-w}/k = C A²/k = C/sqrt w →0.                                     (4)
```
No high-frequency alias or underlying large common mean is discarded. The individual eigenangle moves are ≤v/k, whence
```
 ||x-y||_op ≤ C D/(Nk) = C(sqrt t/N) e^{w/2}/w^{3/4} ≤ r_N
```
for all sufficiently large N: w≤log(1+ω) and ω→∞. The inputs have identical p_1≥cN from their common cluster and identical p_n at n=k+1, in particular satisfying all hypotheses of (2). Equations (3) and D=e^{w/2}A give a genuine mean split of size at least c_T n t A=c_T n sqrt(t) w^{1/4}. It dominates both the true noise and the price of reading the one common angle in §2. Thresholding X_n at the midpoint of its two respective unrotated real trace means gives vanishing type-I and type-II errors. This proves true TV→1 even against adaptive phase choices, whereas (4) and Pinsker give TV→0 for the entire oriented predictive pair. The small-op upper bound already proved establishes (1).

The mechanism works strictly above the worst-case collective operator resolution sqrt(t)/N (not the noise scale of one isolated eigenangle), not above an assumed dimension-independent trace pressure. It uses no unproved eigenvalue gap, cut-through-branch selection, parameter-dependent stopping, or uncontrolled continuum family of tests. It does not say all pairs at that resolution are distinguishable; these are sharp **extremal** assertions and constructive obstructions to a general Gaussian coding for two simultaneous arbitrary inputs.
