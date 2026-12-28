# The exact missing uniform-integrability condition is one exterior field at one frequency window

**Companion to BGS-TRACE-1884.** Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


Under the annealed weak Sine₂ hypothesis of the rank-one pin theorem, the physical canonical limit is equivalent to the corresponding annealed limit, and to a single ordinary tail condition on an explicit exterior field over the spatial origin T alone. This is sharper than the sufficient upper ceiling (C3). No tail bound for the actual model is proved.

Reuse the native squared-tent sqrt filter φ and X(ξ)=∫φ dξ of (C1). For a fixed cyclic port and T let H(x)=F_N(T+x)−F_N(T), α_x={H(x)}, dH=F'_N(T+x)dx. For each phase s, put u={F_N(T)−s}. The signed number of points between 0 and x is C_u(x)=floor(H(x)+u) (the convention at x<0 is minus the count in (x,0]). This is a right-continuous primitive of the point measure with C_u(0)=0. Its discrepancy from the mean is globally bounded:
\[
 r_u(x)=C_u(x)-H(x)=1_{\{u\ge1-\alpha_x\}}-\alpha_x,\qquad |r_u(x)|\le1 .
\]
This handles integer values of H correctly since u∈[0,1). Define the **single exterior observable**
\[
 Z_N(T)=\int_{\mathbb R}\phi(x)\,dH(x)
 =\int_{\mathbb R}\frac{\phi(x)}N
 \left[1+\sum_{j=1}^{N-1}P_{\bar\zeta_j}(-2\pi(T+x)/N)\right]\,dx .  \tag{D1}
\]
F'_N is bounded for each fixed N, with no bound uniform in N asserted. Integration by parts in the bounded discrepancy (φ tends to zero at both infinities and φ'∈L¹) gives, with absolutely convergent integrals,
\[
 X(\xi_{N,s,T})=Z_N(T)-\int \phi'(x)r_u(x)\,dx,\qquad
 |X(\xi_{N,s,T})-Z_N(T)|\le\|\phi'\|_1 .                             \tag{D2}
\]
This is pointwise for all phases and origins; it does not require independence of the induced u and T. Each original infinite point sum converges absolutely for a fixed finite periodic array since |φ(x)|=O((1+|x|²)^{-1}).

For annealed Haar s independent of T, u is uniform conditional on T. Then E_u r_u(x)=0 and
\[
 \operatorname{Cov}_u(r_u(x),r_u(y))
   =\min(\alpha_x,\alpha_y)-\alpha_x\alpha_y=:J_T(x,y).
\]
Indeed two threshold intervals of a *single* uniform variable are nested. The joint covariance is positive semidefinite and |J|≤1/4. The law of total second moments now gives the exact nonnegative split
\[
 \bar V_N=\mathbb E_T|Z_N(T)|^2+
 \mathbb E_T\iint \phi'(x)\overline{\phi'(y)} J_T(x,y)\,dx\,dy .       \tag{D3}
\]
The second term is nonnegative, at most ||φ'||₁²/4, and cutting both integrals to a fixed radius R has absolute error at most (1/2)||φ'||₁||φ'1_{|x|>R}||₁, uniformly in N. The integrand need not be pointwise nonnegative; its integral is a variance. The positive common-radius winding covariance is not the independent rounding variance. Filtering the Fourier series of F' in (D1) gives E|Z|²=Σ_m w(m/N)|Tr A^m|²/N², the first term of (C3). Thus its nonnegative residual agrees exactly with (C3)'s return sum.

**Equivalence.** Suppose the Haar-phase annealed law converges weakly to unit-intensity Sine₂. The following conditions are equivalent:
1. At the physical pin, V_N(1)→8/3.
2. At every moving pin phase, uniformly, V_N(a)→8/3.
3. The Haar mean \bar V_N→8/3 (equivalently limsup \bar V_N≤8/3).
4. With only T uniform, the variables |Z_N(T)|² are uniformly integrable: lim_{L→∞}sup_N E[|Z_N|² 1_{|Z_N|>L}]=0.

To prove this, at the mixture and at any moving pin the φ-statistic X converges in law to X_S by weak-law pinning and the compact-L¹ cutoff in (C1). The latter has finite expected square 8/3. For nonnegative variables converging in law to an integrable limit, convergence of expectations to that of the limit is equivalent to uniform integrability: truncate by min(t,L) and apply bounded convergence of expectations, then use t 1_{t>2L}≤2(t−L)_+. By (D2), uniform integrability of the squares for ANY pin (including a moving sequence), of the annealed squares, and of the single-field squares are equivalent. Indeed if |X−Z|≤B, on |X|>2B+L one has |Z|>B+L and |X|≤2|Z|; interchange X,Z. Under every such law T has its same uniform marginal. This proves all equivalences; the uniform statement follows by testing arbitrary sequences of phases. Only conditional weak laws and one filtered loss at infinity are involved: full local-count quadratic UI, still less count-word entropy estimates, are not necessary for this equivalence. There is no assertion that (4) follows from weak convergence. For D1, although dH is positive, Z is a **complex oscillatory filtered density** and |Z|² nonnegative. It is not a single hard interval count.

**Random-port common zero pin.** Even if e is random and s-dependent, (D2) applied twice with the realized e, once at s and once at zero, gives |X(ξ_{N,s,e,T})−X(ξ_{N,0,T})|≤2||φ'||₁ pointwise. The auxiliary T is independent of the sampled pair, and the zero-pin configuration is the same U_N for all e. If the full mixture converges weakly to Sine₂ and the phases meet the common-pin theorem's mass requirement, the same equivalence of uniform integrability implies \bar V_N→8/3 iff V_N(1)→8/3. It need not imply every individual e has the limiting law. A single port-independent field Z is only asserted above for deterministic e; the physical X_N,0 itself gives a common field in the random-port case.
