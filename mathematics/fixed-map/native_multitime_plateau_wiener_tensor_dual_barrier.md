# An exponential multitime Wiener lower bound for arbitrary correlated universal broad-plateau cutoffs

**Companion to BGS-TRACE-1983.** Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Companion method barrier.** The previous finite plateau inequality lower-bounds the Fourier cost of a scalar cutoff. The following stronger dual-witness argument applies to **any nonfactorized mask on the entire space of residue-difference calendars**; merely correlating the Fourier coefficients across dates cannot remove the exponential cost if the mask is required to preserve every independent inner-aperture sequence and vanish whenever any date exits the allowed outer aperture. It is not a bound for masks constrained only on realizable native dynamical histories, nor a lower bound on the actual broad signed trace.

## 1. Explicit dual witness

Let G be any finite Abelian group; characters take values on the unit circle. Let A⊂G contain 0 and v, and let B be an allowed outer support set with Kv∉B for some integer K≥1. Here K need not be the order of v. Take t=1/(200K²) and define the linear functional on functions of G
\[
                  \ell(f)=\tfrac12(f(0)+f(v))-t f(Kv).
\tag{1}
\]
For every character χ on G,
\[
                    |\ell(\chi)|\le 1-\frac1{400K^2}.
\tag{2}
\]
To prove this choose χ(v)=e^{iθ}, −π≤θ≤π. Multiplying by the unit e^{-iθ/2}, (1) becomes cos(θ/2)−t e^{i(K−1/2)θ}. If |θ|≤1/(2K), cos(θ/2)≥31/32 and cos((K−1/2)θ)≥7/8 by cos u≥1−u²/2. Its squared modulus is
\[
   \cos^2(θ/2)+t^2-2t\cos(θ/2)\cos((K-1/2)θ)\le1-t,
\]
since t≤1/200. Taking the square root bounds it by 1−t/2. Otherwise cos(θ/2)≥0 and ≤cos(1/(4K))≤1−1/(48K²), using cos u≤1−u²/3 for 0≤u≤1/4 (e.g. Taylor with fourth-order remainder). The triangle inequality then gives at most 1−1/(48K²)+1/(200K²)≤1−1/(400K²). Both cases prove (2), uniformly at every finite group modulus, composite or prime, and indeed on the full circle.

## 2. Arbitrary correlated h-calendar cutoff

For h≥1 suppose F:G^h→C is **any** mask, not necessarily a product, satisfying
\[
    F=1\quad\text{on } A^h,\qquad
    F=0\quad\text{if some coordinate lies outside }B.
\tag{3}
\]
Then
\[
           \boxed{\quad
            \|F\|_{\mathcal A(G^h)}
                   \ge (1-1/(400K^2))^{-h}.
                         \quad}
\tag{4}
\]
Use the tensor product of the linear functional (1) as an operator on all functions on G^h, not only product functions. Its expansion is a finite signed sum on {0,v,Kv}^h. Any term containing Kv vanishes by the outer-support rule; all remaining terms have F=1, and their coefficients sum to one. Hence ℓ^{⊗h}(F)=1 exactly. Expand F in the full product character basis, with standard probability-normalized coefficients. Although coefficients of different dates may be arbitrarily correlated, on a single product character χ₁⊗…⊗χ_h the functional factors into ∏ℓ(χ_j), each bounded by (2). Therefore \(1\le(1-1/(400K^2))^h\sum|\widehat F|\), proving (4). In particular there is no assumption of independent-date Fourier expansion or product approximation in this result.

An approximate form is also immediate: if |F−1|≤ε on A^h and |F|≤ε whenever some coordinate lies outside B, then the total variation of the product functional is at most (1+t)^h, and the same evaluation is within ε(1+t)^h of one. Thus
\[
  \|F\|_{\mathcal A(G^h)}
     \ge \big(1-\epsilon(1+t)^h\big)_+
                       (1-1/(400K²))^{-h}.
\tag{5}
\]
The approximate lower bound is useful only at the declared exponential plateau/support precision. No uniform assertion for large ε or all possible approximating masks is implicit. More generally one may use distinct v_j,K_j,t_j on each date, giving product factors (1−1/(400K_j²))^{-1} in (4), and product (1+t_j) replacing (1+t)^h in (5).

## 3. Native interpretation and exact limitation

In the actual proper-period two-block difference fold, use the ordinary difference residue space G=(Z/N)^2. The sufficient inner adapted Green box radius4096τN contains ordinary |v|∞≤2048τN. Any broader cutoff class chosen to be one on this entire box can use r=2048τ for an inner ordinary plateau. Take outer support in an ordinary box of physical radius R<1/4 strictly within the allowed uniqueness region of the fold. A positive first-axis integer vector v with rN/4≤v₁≤rN/2 exists for all sufficiently large N. If K is the first integer with Kv₁>RN, then K≤4R/r+2 and Kv₁/N<N^-1 v₁+R<1/2 (decrease the fixed inner step to ≤N/16 if needed); hence Kv is genuinely outside the allowed outer box, not merely a different lift. Both v and 0 are inside the actual inner plateau. Thus K has a fixed upper bound depending on literal τ, not N or h.

For any **universal calendar mask** satisfying (3) for these inner and outer sets the complete h-date Fourier ℓ¹ norm is ≥exp(c_τ h) by (4), without factorization across dates. At comparable inner/outer broad radii its lower exponent is an absolute positive constant depending on their fixed ratio; for a larger fixed physical outer radius it may be as small as order τ², but remains fixed at τ=10^-80. Consequently a proof based only on multiplying the Fourier ℓ¹ norm of such a mask by the known exact narrow mixed-sign uniform estimate exp(−c'h/log²N) cannot make that upper-bound budget small for h≈N, even if it uses an optimally correlated multitime Fourier representation. This is a lower bound on a norm cost allowed by that strategy, not on the native Sym/Alt trace difference. Exact affine projection gaps and arbitrary deterministic unitary phase multipliers are distinct, as already emphasized in the scalar companion; no claim is made that the narrow affine estimate applies to each Fourier term here.

The true dynamical histories form a proper constrained subset of G^h (integer difference recurrence, seam, and feasibility of actual cut entries). A mask that agrees with the exact indicator only on that subset need not satisfy the universal product plateau/support rules (3); in particular our product dual witnesses need not be realizable as native trajectories. The result does not preclude such an adaptive extension, signed cancellations across phase terms, or a new broad norm/spectral argument. It strengthens the precise method obstruction, not an impossibility of the actual proper-period subgroup cancellation or of full BGS.

**Dependencies.** Existing actual broad difference fold, zero-center signed seam, and scalar plateau Wiener-cost companion; elementary dual Fourier analysis only. Narrow finite checks and Lean certify finite constituents, not native broad dynamics.
