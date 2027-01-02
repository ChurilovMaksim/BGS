# The literal ordinary Wick phase belongs to the Zygmund class

Addendum to f2f4157e §1–2. No additional dynamics input beyond the exact physical Jacobi kernel (2), and the actual C^1 bundles with log-Lipschitz derivative established in 655d7612. This is stronger than log-Lipschitz phase regularity, but does not itself evaluate a signed spectral sum.

Let ω(t)=t(1+log(1/t)) for 0<t≤1, extended by a bounded comparable modulus at finite chart scale. Factor each fixed-index Wick product with second edge j≥1 into
W_j(x)=R_j(x)^{-k} A_j(x), k∈{1,2,3}, R_j=R_{0,j},
where A_j is a product of finitely many uniformly C^{1,ω} local factors at x and F^j x (absorbing bounded endpoint offsets into the fixed one-edge functions). Indeed (2) treats each off-anchor Green factor as R_j^{-1} times endpoint factors; remaining diagonal/within-edge Green factors are local C^{1,ω} functions of the true normalized slopes and the generating-function coefficients. Both q projections, Wronskian jump and each one-step denominator are uniformly bounded away from zero. The first local tensor at the anchor is fixed, the second is evaluated at F^j x. Terms with j≤1 have direct uniform C^1 bound. For j≤-1 replace F by F^-1 and use the exact stable-inverse expansion, identical below.

Fix a small straight segment of radius s around x. Exact symplectic covariance gives |D log R_j|≤C R_j, hence |D R_j^{-1}|≤C. For indices with sR_j(x)≤c sufficiently small this implies R_j(z)≈R_j(x) for all z on the segment. Since R_t(x)≤5^{-(j-t)}R_j(x) for t≤j, the same comparison holds at every earlier date. The exact chain rule of 655d7612 gives ||D²F^t(z)||≤C R_t(z)^2; therefore, with R_t abbreviated at x,
dist(F^tz,F^tx)≤C R_t s, and ||DF^t(z)−DF^t(x)||≤C R_t² s.
For a fixed C^{1,ω} coefficient a:
|D(a∘F^t)(z)−D(a∘F^t)(x)|≤C R_t ω(C sR_t).
This follows from the chain rule, the coefficient's derivative modulus and the preceding first-derivative difference; absorb fixed constants into C, since ω(CsR_t)≤C'ω(sR_t) on this small segment. Applying to log r_1 and summing t gives
|D log R_j(z)−D log R_j(x)|≤C R_j ω(sR_j).
Indeed Σ_{t<j}R_t≤CR_j and ω is increasing at small arguments.
The coefficient product A_j consequently has sup C, |DA_j|≤C R_j, |A_j(z)−A_j(x)|≤CsR_j, and gradient difference ≤C R_j ω(sR_j). Differentiating W_j=R_j^{-k}A_j and using comparability of R_j, the relative change of its inverse power is O(sR_j); the gradient difference bound becomes
|DW_j(z)−DW_j(x)|≤C R_j^{1-k}ω(sR_j)≤Cω(sR_j).
Thus |W_j(x+v)+W_j(x-v)−2W_j(x)|≤Csω(sR_j), |v|=s, by integrating the difference of the two gradients from x to the endpoints.

Let j* be the last index with sR_j(x)≤c. The one-step expansion has a uniform upper bound, so sR_j*(x) is also bounded below by a fixed positive constant when j*≥1. For j≤j*, sR_j≤c 5^{-(j*−j)}, therefore Σ_{j≤j*}ω(sR_j)≤C. For the later tail, the comparison at j* gives R_j*(x±v)≈R_j*(x)≈1/s; geometric growth for each of the three base points bounds Σ_{j>j*}(|W_j(x+v)|+|W_j(x-v)|+2|W_j(x)|)≤Cs. Large s can be handled directly by the uniform absolute sum. All finitely many Wick tensor contractions have uniform constants, so their sum v obeys the actual Zygmund estimate |v(x+v_0)+v(x-v_0)−2v(x)|≤C|v_0| on genuine physical torus lifts. No log factor is necessary in the second difference.

This exact representative remains cohomologous to the physical first ground scalar by 7b8/fdcc; thus replacing it in actual past/future switch operators is legitimate whenever the prior telescoping coboundary identity is valid. In a bounded C^{1} chart whose derivative is log-Lipschitz, the Zygmund estimate is preserved by composition: the image of the two displaced points differs from exact symmetry about the image center by O(s²log(1/s)), and the already established log-Lip bound on v absorbs this to o(s). Product with C^{1} local amplitudes retains the estimate by the product second difference. This helps the half-wavelength difference estimates but still requires treatment of genuine hard faces and u-dependent low frequencies in the physical calendar. No claim of unweighted zero-character critical cancellation is made.
