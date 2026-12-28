# Actual closed translated-kick bridge: uniform exact Weyl cocycle phase and Gaussian law conditioned on every phase fiber

**Registry:** BGS-TRACE-1976. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Native strengthening of the closed gauge bridge.** We identify its exact correlated Weyl scalar as a local quadratic chain in independent scalar bridge coordinates, prove exponential Fourier suppression of every nonzero harmonic uniformly on sparse anchored bridges over every odd composite modulus, and combine the arbitrary-dimensional stable spectator theorem to condition the actual complex trace law on **any exact value or subset of the cocycle phase**. In particular this removes even a fully specified quadratic phase constraint, not merely additional affine mark constraints. It still does not determine the deterministic zero-gauge chronological word.

## 1. Exact independent bridge coordinates and local scalar phase

Retain the native modular Weyl system, symplectic label C of the bare M_N, v=v_0, N odd. The controllability columns (v,Cv) have unit determinant up to ±2 or ±4 in the native conventions, so they are a basis over Z/N. Also C has trace 6 and determinant 1, so C²=6C−I. Write gauge coordinates \(a_t=x_t v+y_t Cv\). The exact recursion \(a_{t+1}=Ca_t+b_t v\) is therefore
\[
 x_{t+1}=-y_t+b_t,\qquad y_{t+1}=x_t+6y_t,
 \qquad b_t=y_{t+2}-6y_{t+1}+y_t .                                \tag{1}
\]
For t=d use the last coordinate relation as the definition \(y_{d+1}=x_d+6y_d\). Closure and initial gauge zero are exactly y_0=y_1=y_d=y_{d+1}=0. Conversely choosing arbitrary y_2,…,y_{d−1} and these boundary values determines all x_t=y_{t+1}−6y_t and b_t by (1), and gives the prescribed closed gauge. Thus it is a bijection of the closed mark fiber with (Z/N)^{d−2}, without divisibility assumptions. An anchor \(a_t=X v+Y Cv\) fixes precisely y_t=Y and y_{t+1}=X+6Y. Original anchor times 0=t_0<…<t_k=d with gaps≥2 fix disjoint coordinate pairs, the inner ones within y_2,…,y_{d−1}, leaving d−2k free scalar coordinates. They are exactly independent uniform given all original anchors, because the closed mark fiber was uniform and the coordinate correspondence is bijective. Nonzero anchors are fully permitted.

Let \(\omega_0=\omega(v,Cv)\), a unit modulo N by the same basis condition. The exact Weyl scalar from the prior bridge identity is \(\Gamma=\prod_{t<d}e_N[-\omega(Ca_t,b_tv)/2]\). Since Ca_t=−y_t v+y_{t+1}Cv, its exponent is \(\omega_0\sum_{t<d}y_{t+1} b_t/2\), using the modular inverse of two for odd N. Inserting (1), summing the adjacent products twice and using y_1=y_d=0 gives the exact formula
\[
             \boxed{\Gamma=e_N\left(\omega_0\left[\sum_{i=2}^{d-2}y_i y_{i+1}
                                       -3\sum_{i=2}^{d-1}y_i^2\right]\right).}     \tag{2}
\]
No approximate scalar or continuous Weyl phase is used. It is an Nth root of unity for every closed bridge at odd N.

## 2. Composite-modulus Gauss bound gives uniform distribution of every exact phase

Partition the interior integer indices 2,…,d−1 into consecutive triples; from each complete triple tentatively choose its first two neighboring coordinates, leaving the third unchosen. Discard any chosen pair that contains a coordinate previously fixed by one of the k−1 internal anchors. This leaves M disjoint adjacent free pairs, with at least one unchosen coordinate between pairs and
\[
                   M\ge\max(0,\lfloor(d-2)/3\rfloor-2(k-1)).       \tag{3}
\]
Condition on all remaining free coordinates (and on the original anchors). The remaining chosen pairs are independent uniform on (Z/N)^2. In (2) no cross term joins two chosen different pairs; the local exponent for one pair (x,y) is \(\omega_0 xy-3\omega_0(x^2+y^2)+L_x x+L_y y\) plus a constant. The integer linear coefficients can be arbitrary due to all the conditioned neighboring values.

For any integer harmonic ℓ nonzero modulo N, more generally any pair polynomial ax²+c y²+u xy+e x+f y with u a unit, let S=E_{x,y}e_N(ℓ[ax²+c y²+u xy+e x+f y]) under independent uniform x,y. Scalar Cauchy on the y-variable cancels its own unit-modulus factor and yields
\[
 \begin{split}
 |S|^2&\le\mathbb E_y\left|\mathbb E_x e_N(\ell[ax²+u xy+e x])\right|^2\\
 &=N^{-2}\sum_{x,x'} e_N(\ell[a(x²-x'²)+e(x-x')])
                       \mathbf1_{N\mid\ell u(x-x')}\\
 &\le\gcd(\ell,N)/N .                                             \tag{4}
 \end{split}
\]
The last bound is exact finite orthogonality and counting: each x has gcd(ℓ,N) possible x' because u is a unit. For nonzero ℓ modulo an odd N, gcd(ℓ,N)/N≤1/3 (the proper index is at least 3). This requires no nondegenerate quadratic determinant or Gauss formula over a prime field. Multiplying the independent pair averages conditional on all other coordinates and then averaging back proves
\[
            |\mathbb E[\Gamma^\ell\mid\text{anchors}]|\le3^{-M/2},
                         \qquad \ell\not\equiv0\pmod N .          \tag{5}
\]
All constants and the pair budget are uniform in arbitrary anchor values and placed times. Inverting the finite Fourier transform on the Nth roots of unity yields for every residue h
\[
 \boxed{\Pr(\Gamma=e_N(h)\mid\text{anchors})=N^{-1}(1+O(N3^{-M/2})).}\tag{6}
\]
If d/log³N→∞ and k=o(d/log³N), as in the actual bridge theorem, M≥c d for all sufficiently large N, and the relative error tends to zero exponentially in d (absorbing polynomial N). Thus every exact phase value is admissible eventually and all phase subsets have probability (1+o(1)) times cardinality/N, uniformly. The uniform N-root law also converges weakly to continuous Haar. This phase decorrelation statement is purely arithmetic; it does not rely on any actual nonlinear trace moments or the small coupling.

## 3. Exact-phase conditioned actual complex Gaussian and uniform harmonic decoupling

Use the stable actual affine gap with arbitrary-dimensional bare spectators, exact source SHA 5c38bfeb22fdf56bfbec566f1c78591b30eb89ae64d79ca8a74ef7b8d3c01445. The original prescribed bridge anchors are a surjective family of 2k scalar affine congruences as before. On total closure Y_b=Γ\(\widetilde Y_a\), and the bare simultaneously marked path is exactly \(Y_b^0=\Gamma M_N^d\). For any integer ℓ (including growing with N) select the bare spectator R_{s,t} with s=ℓ_+, t=(−ℓ)_+. This spectator meets the arbitrary-dimensional scalar-commutator hypothesis exactly, irrespective of how large |ℓ| is. Choose any deterministic unit u in that spectator space and v=R_{s,t}(M_N^d)u. Then
\[
                  \langle v,R_{s,t}(Y_b^0)u\rangle=\Gamma^\ell       \tag{7}
\]
with the convention that the inner product is linear in its second slot. This step uses a unit matrix coefficient, not a bare trace/dimension bound (so neither a denominator nor a growing-order rank factor appears).

Slice the operator-valued conditional decoupling of that theorem with these two spectator vectors. For fixed actual p,q with p+q≥1 it gives, uniformly over **all** ℓ and anchor choices,
\[
 \begin{array}{ll}
 p=q=r:&\displaystyle
  \left\|\mathbb E[\Gamma^\ell R_{r,r}(Y_b)\mid\text{anchors}]
             -\Pi_r\mathbb E[\Gamma^\ell\mid\text{anchors}]\right\|
        \le N^{2k}e^{-c_r\lfloor(d-1)/2\rfloor/(\log N)^2},\\
 p\ne q:&\displaystyle
  \left\|\mathbb E[\Gamma^\ell R_{p,q}(Y_b)\mid\text{anchors}]\right\|
        \le N^{2k}\rho_{p,q}^{\lfloor(d-1)/2\rfloor} .
 \end{array}                                                       \tag{8}
\]
Π_r is the actual Haar rank-r! projector. Actual translated products satisfy R_{p,q}(\(\widetilde Y_a\))=Γ^{q−p}R_{p,q}(Y_b), hence simply replace ℓ by ℓ+q−p in (8) (when balanced the shift is zero). The same estimates hold in the translated chronology. In particular these are uniform high-frequency decoupling estimates for the *actual* correlated cocycle phase, not just fixed polynomial frequencies or continuous smooth phase masks.

For any bounded function f on the exact N-root phase grid, its finite Fourier coefficients (uniform counting probability normalization) satisfy \(\sum_\ell|\widehat f(\ell)|\le\sqrt N\|f\|_\infty\) by Parseval and Cauchy. Thus (8) gives the same operator-moment decoupling with weight f(Γ), multiplying the error only by this finite Fourier norm. For any phase subset E of size m_E≥1, the indicator has sharper \(\sum_\ell|\widehat{1_E}(\ell)|\le\sqrt{m_E}\). By (6), Pr(Γ∈E|anchors)≥m_E/(2N) eventually uniformly, so conditioning on that event costs at most 2N/√m_E≤2N additionally in (8). This holds for any choice of E, including selected from the exact modulus/anchor experiment data, as long as it defines a deterministic subset of Γ values, not a mask depending on another realized variable. In particular conditioning on a single exact Γ value is allowed. No rare nonlinear phase-fiber approximation by affine constraints is used.

Taking actual trace of (8) with its safe dimension N^{p+q} and Haar rank r! proves for either X=Y_b or X=\(\widetilde Y_a\)
\[
 \boxed{\mathbb E[(\operatorname{Tr}X)^p\overline{(\operatorname{Tr}X)}^q
             \mid\text{anchors},\Gamma\in E]
       =\mathbf1_{p=q}p!+o(1)}                                      \tag{9}
\]
uniformly for every nonempty exact phase subset E, at d/log³N→∞ and k=o(d/log³N). Quantitative errors are at most 2 N^{2k+p+q+1} times the balanced exp(−c_r floor((d−1)/2)/log²N) or unbalanced ρ_{p,q}^{floor((d−1)/2)}. The all-zero order is trivially exact. Tightness, higher radial moment UI, and Gaussian mixed moment determinacy are the same as the prior full complex bridge theorem, hence weak standard circular complex Gaussian convergence along **every** sequence of exact cocycle events E and affine anchor experiments satisfying these bounds. In particular jointly (Tr X,Γ) converge to independent standard circular complex Gaussian and uniform circle Haar: (6) gives the phase marginal, and the uniform conditional trace law for singleton phase values implies independence for arbitrary bounded continuous product tests (or use (8) and fixed Fourier harmonics with Gaussian moment uniqueness). This is full phase conditioning, even if E changes with N and is one actual allowed modular phase label.

The exact scalar-free translated product is the genuine literal kick at displaced gauges, and (9) is no arbitrary external rephasing transfer. Nevertheless the bridge path a≡0 has already tiny probability N^{-(d−2k)} under zero anchors, and even imposing Γ=1 raises it by only a factor ≈N. Conditioning on a complete gauge history not on the single quadratic scalar is still entirely outside (9). The deterministic unmarked word U_N^d, its raw signed fixed-pin cancellation, 8/3 and BGS/Sine₂ remain open. No growing actual tensor-order law or total-variation claim about the continuous trace distribution.

**Dependencies.** Exact carry closed Weyl gauge bridge native scalar/anchor identities SHA8b2d79b1c44deff6097d8232d9febc18a2e52c7a7660236a67f9559b8a1d0fe8; actual stable arbitrary-dimensional spectator theorem SHA5c38bfeb22fdf56bfbec566f1c78591b30eb89ae64d79ca8a74ef7b8d3c01445; reviewed full complex bridge moment and Gaussian uniqueness. New contributions (1)–(7) are exact local scalar and composite-modulus orthogonality/conditioning identities; (8)–(9) transfer the stable operator theorem via a dimension-free spectator coefficient. Narrow finite/Lean controls concern only these arithmetic and finite matrix-coefficient constituents.
