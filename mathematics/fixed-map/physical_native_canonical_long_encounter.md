# The natural long-encounter union supplies exactly the canonical diagonal portion

Registered scope: **BGS-TRACE-897**.

Fix any compact positive macroscopic clock band a₀N≤m≤b₀N; use odd N and the literal fixed map. Let I be a contiguous date interval with free gap g=(log N)/log λ+O(1). Use the exact physical rooted orbital coefficients β(x) and the smooth Planck product of the natural critical observation theorem. After division by K_(a,N)(0)^|I| set D(x,y) equal to the normalized natural weight, so 0≤D≤1 and D(x,x)=1 exactly. For each relative origin j∈{0,…,m−1}, put D_j(x,y)=D(x,F^j y) and
`H(x,y)=1−∏_(j=0)^(m−1)(1−D_j(x,y)),   W(x,y)=(H(x,y)+H(y,x))/2`.
Thus W is an exact symmetric real multiplier in [0,1] of the *unrestricted* physical pair expansion. This defines a portion of the canonical sum; the complementary multiplier 1−W is exact and disjoint as an algebraic splitting, not a second counting of rotations.

For each j, cyclic rerooting y↦F^j y permutes the actual roots and preserves the exact coefficient including its winding sign. By the critical natural theorem and the normalization factor 1+o(1), the signed sum with D_j is 1+o(1), uniformly in j and m in the stated macroscopic band. We must justify replacing the sum of these marks by their union, because the number of terms is m.

## Absolute negligibility of overlapping origins

Pointwise, the elementary Bonferroni inequalities give 0≤Σ_j D_j−H≤Σ_(j<k) D_jD_k. At a fixed relative origin call a pair central when max distance across I is ≤N^(-1/2+ε), with ε the fixed small parameter of the critical theorem. If either of two origins is noncentral, split its Gaussian exponent into halves at a worst date. Then its product with the other mark, which is ≤1, is at most C exp(−cN^(2ε)) times the original natural product with half strength for that origin. The absolute weighted mass of this latter product is polynomial in N on the critical band, by the Planck absolute upper bound and exact rerooting. The total over at most m² pairs of origins is therefore negligible in absolute mass.

For two central origins j≠k, use the fixed winding-displacement census for the critical observation. In the bare root label z, both L^j z(y)−z(x) and L^k z(y)−z(x) belong to a predetermined set of at most poly(N) displacement classes. Their difference forces
`(L^(k−j)−I)L^j z(y)=c_k−c_j`
with c_j,c_k in that finite set. Restricted to Fix L^m the fibre of this equation, if nonempty, has size at most |Fix L^gcd(k−j,m)|. Indeed the kernel requires both periods; invertibility and Bézout give the gcd condition exactly. The proper gcd is at most m/2, so the exact rooted determinant count is Cλ^(m/2). For each such choice of y and c_j the base label x is unique. Thus the number of central-pair instances for all j,k is at most poly(N) λ^(m/2). The W6 modulus bound b(x)b(y)≤C λ^-m exp(2ηm), where η=.000201, makes their total exponentially small at m comparable to N. This counts actual physical admissible pairs, not a model or a numerical subset.

The whole absolute Bonferroni error is o(1) uniformly in m on the band. Hence the signed H portion is m+o(m) and the symmetric W portion is its real part, again m+o(m).

## Truly distinct orbits and canonical normalization

For any rooted rotation y=F^d x on the same physical unrooted orbit, some D_j(x,y)=1 exactly and so W=1 exactly. The coefficient product then equals b(x)^2. Primitive periods consequently contribute m times their total squared mass, m(1+o(1)). The number of rooted imprimitive points is at most Σ_(d|m,d<m)|Fix L^d|≤Cm λ^(m/2); with the exact modulus and at most m rotations per root their total is exponentially small. Subtracting these exact same-orbit contributions, the signed W subtotal from **genuinely distinct physical orbits** is o(m) uniformly, even though the multiplier includes all near cyclic origins.

For any bounded Riemann-integrable clock weight supported in a compact subinterval of positive t, the N^-2 normalized W contribution therefore tends to ∫t w(t)dt. For the actual canonical weight w(t)=16(1−4|t−1.5|)_+², supported in [5/4,7/4], it equals 4, with no small-clock issue. The signed distinct-orbit contribution in this marked part tends to zero. Since W+(1−W)=1 exactly, the original canonical limit 8/3 would now require proving that the complementary signed portion tends to −4/3. No estimate for that complement is inferred from this result.
