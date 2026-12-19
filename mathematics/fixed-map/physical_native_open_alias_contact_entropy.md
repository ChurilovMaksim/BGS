# Open alias lattice gives the natural long-block contact entropy

Registered scope: **BGS-TRACE-891**.

Let I be a contiguous cyclic observation block of the actual phase orbit, and reserve its complementary gap of length g=m−|I|. Inside that gap choose a contiguous free block B of b≥1 dates leaving buffers of R dates on both sides. Use the existing exact unrestricted physical W6 coefficients, with the per-twist cover identification. The common initial twist r is kept fixed. Let A=−4H0=6I−P−P^-1 be the positive integer bare cyclic Hessian with the scale factor four, and let A_B be its open tridiagonal principal block in B. Its determinant satisfies D_b=6D_(b−1)−D_(b−2), D_0=1,D_1=6, hence
`D_b=(λ^(b+1)−λ^(−b−1))/(λ−λ^-1) ≍ λ^b`.

Take integer representatives u_B in the fundamental parallelepiped A_B[−1/2,1/2)^b. Their sup norm is at most four. Extend each by zero outside B. The representatives inject into the full cyclic alias group. Indeed if u−u'=A v for integer v, ||v||∞≤2 using the inverse ∞ norm ≤1/4 and the bound eight on the difference. Outside B the integer equation 6v_j=v_(j−1)+v_(j+1) then forces v_j=0, since the right side is at most four in modulus. The original vectors therefore differed by A_B v_B and were the same open representative. For *each* first alias k this constructs D_b distinct neighbors k+u; at most 4m can lie on the same unrooted physical orbit as k.

At each date in I their exact chord base coordinates x_t(k) and x_t(k+u) differ modulo the physical torus by at most Cρ^(dist(t,B)−1). This follows from the same bounded Green inverse for the segment mean Hessian (the alias perturbation bound four costs only a fixed factor) and the uniform chord derivative. The sum of squared displacement over t∈I is at most Cρ^(2R), since there are at most two sites at each distance from B. Define the unmodified positive smooth contact
`D_N(k,k')=∏_(t in I) Σ_(ell in Z²) exp(−π N |x_t(k)−x_t(k')+ell|²)`.
Taking only the nearest representative term in each factor gives D_N≥exp(−CNρ^(2R)), bounded uniformly below for R≥(log N)/(2|logρ|)+O(1). This positive lower bound does not require estimating derivatives of the observation or replacing it by a cut-off.

Write η=.000201, a uniform bound on |a_h| from the exact W4 scalar vicinity. Inside B the difference of real log moduli contributes at most 2η per date. Outside B Hölder locality and the exponential geometric tail give a summable O(1), uniformly in b,m,N,r. The transverse log costs O(.22^m). Thus
`|β(k+u)|/|β(k)|≥exp(−2η b−C)`.
Summing over k and the open representatives, and then over twists if desired, gives the natural raw absolute pair mass
`Σ_(k,k') D_N(k,k') |β(k)β(k')| ≥ c (D_b−4m)_+ exp(−2η b) Σ_k|β(k)|²`
when removing same physical unrooted orbit pairs, and the same statement with D_b if keeping them. The physical square normalization is bounded above and below by the established weighted periodic law; summing the twists changes only fixed multiplicities. Each ordered rooted physical pair in this cover selection has at most 16 lift copies, an immaterial constant for the lower bound. If b≫log m, the exponential lower bound after removing same-orbit pairs is c exp[(logλ−2η)b]. There is no artificial exp(−εm) loss.

A buffered active block can provide only O(b/log N) independent spaced-square moves for the proved smooth-test transfer. Its certified relative loss exp(−c b/log N), applied against the natural absolute mass above, cannot on its own establish a vanishing absolute signed score: the factor in that particular upper bound decays too slowly even compared with the lower bound on the positive baseline. This is a scale gap in the method, not a signed lower bound, and does not preclude stronger cancellation under the actual natural pair weighting. No canonical trace claim follows.
