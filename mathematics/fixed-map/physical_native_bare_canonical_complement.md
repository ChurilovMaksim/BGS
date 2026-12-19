# Exact bare W6 long-encounter contrast on the 41-adic tower

Registered scope: **BGS-TRACE-899**.

Comparison in the actual bare metaplectic family at τ=0, not a result or counterexample about literal τ=10^-80. Keep the same odd dimensions N=41^n, canonical clocks 5N/4≤m≤7N/4, squared tent w(t)=16(1−4|t−3/2|)_+², and same natural long-encounter mark shape on the bare (now physical) phase space. Then the marked canonical contribution is 4+o(1), as at literal τ, but the **bare** complementary contribution is asymptotic to 128531136/7245215 ≈17.740141, positive and not −4/3. At literal τ the entire bare radical of displacements, excluding zero, is already killed in termwise absolute sum. Neither fact bounds the signed nonradical physical complement.

## 1. Exact bare coefficients and natural D

Write L=((3,−4),(−2,3)), λ=3+2√2, G_m=Fix(L^m) on the torus, H_m=|G_m|=λ^m+λ^(−m)−2. Bare exact rooted amplitudes are β_x=H_m^(−1/2)c_(N,m)χ_N(x), |c_(N,m)|=1, with χ(x)=(−1)^(N n_q n_p)e(N det(n,x)/2), n=(L^m−I)x computed on a lift, e(t)=exp(2πit). Use mathematics/fixed-map/physical_arithmetic_radical_suppression_20261204.md §3. Its polarization is χ(x+v)/(χ(x)χ(v))=e(N det((L^m−I)x,v)). The winding half-sign cancels the extra integral/half-integer cross. The pairing without N is perfect on G_m because winding vectors of all lifts cover Z². Average over x. On K_m=G_m[N], χ restricts to an even character of the odd-order group and is identically 1; therefore exactly

Σ_x β_x overline(β_(x+v)) = 1_{v∈K_m}.

Let k_N=K_(a,N)/K_(a,N)(0), the same normalized positive periodized phase-space Gaussian, so 0≤k_N≤1, k_N(0)=1 and at each fixed torus distance δ>0, sup_(||z||≥δ) k_N(z)≤C_δ exp(−c_δN). Let I be a contiguous cyclic interval of length m−g, g=(log N)/(log λ)+O(1). Since the bare map is linear, D(x,y)=D_0(v)=∏_(t∈I) k_N(L^t v), v=y−x. Choose δ<1/8; centered lifts with both endpoint norms ≤δ satisfy zero integral carry. For any nonzero v in K_m, if all observed norms are ≤δ then the observed evolution is homogeneous. Stable projection propagated from the first observed date and unstable projection back from the last give middle norm O(λ^(-(m−g−2)/2))<1/N. But L^t v is a nonzero N-grid point, contradiction. Thus D_0(v)≤Ce^(−cN) whenever v∈K_m∖{0}. Since |K_m|≤N²,

Σ_(x,y) β_x overline(β_y) D(x,y)=1+O(N²e^(−cN))

uniformly for m∼N. This is a true oscillatory identity through the bare quadratic bicharacter, not an absolute pair exclusion.

## 2. Union over independent roots

Set D_j(x,y)=D(x,L^j y) and W=1−∏_(j mod m)(1−D_j), W_s=(W+W^T)/2. Cyclic coefficient invariance gives the last §1 estimate for each D_j. Centered carry words d_t=u_(t+1)−Lu_t have a fixed finite alphabet of size A and determine v∈G_m injectively by homogeneous periodic uniqueness. Among the m−g−1 edges with both endpoints observed, r nonzero carries force ≥r/2 distinct observed dates of norm >δ. The g+1 other carries are unrestricted. Thus Σ_v D_0(v)≤A^(g+1)(1+A e^(−cN))^m=poly(N), and the all-observed-δ-close set S has |S|≤A^(g+1). For j≠k, if either relative displacement not in S, its factor D≤Ce^(−cN); after summing |β_x β_y|=H_m^−1, the other factor gives a bound 2Ce^(−cN)Σ_v D_0(v). If both displacements belong to S, each chosen pair (v,u) satisfies (L^(k−j)−I)L^j y=u−v. Its fibre on G_m is bounded by |Fix L^gcd(m,k−j)|≤C λ^(m/2) (Bézout, with invertible L), and x is determined. This gives another bound C|S|² λ^(−m/2). Bonferroni 0≤ΣD_j−W≤Σ_(j<k) D_jD_k gives Σ_(x,y)β_x overline(β_y) W_s(x,y)=m+o(1) uniformly in the band, also after the clock sum. Thus the canonical mark is 4+o(1), since ∫t w(t)dt=4. W_s=1 pointwise on same-orbit roots, exactly as with the nonlinear mark.

## 3. Exact bare plateau

Summing the quadratic identity gives |Tr M_N^m|²=|K_m|=|ker(L^m−I mod N)|. At 41, sqrt2=17, so L has eigenvalues −4 and 10, both of order 5. If 5∤m, |K_m|=1. Further L^5=((3363,−4756),(−2378,3363)); (L^5−I)/41 is invertible mod 41 (diagonal 82, off-diagonal −116 and −58). Matrix binomial induction: if B=I+41^s C where s≥1 and C invertible mod 41, B^41=I+41^(s+1)C' with C'≡C mod 41; for 41∤k, B^k−I has same valuation and leading C'≡k C. Consequently if 5|m, |K_m|=41^(2 min(n,1+v_41(m))). Exact supported full revivals are m=5·41^(n−1)·j for j=11,12,13,14; the corresponding weights alone sum to 35648/1681.

Write S_r=Σ_j w(5j/41^(r+1)), r≥0. The shells r=n−(1+v_41(m))>0 require 41∤j, and the full-revival shell r=0 does not. Thus

V_N^0 = S_0 + Σ_(r=1)^(n−1) 41^(−2r)(S_r−S_(r−1)) + O(N^−1).

The final remainder is all 5∤m. Put Q=41^(r+1)=20u+1. The lower and upper grids inside [5/4,7/4] each have u points. Their distances to the appropriate boundary in integer k-coordinate form j+3/4 and j+7/20, j=0,…,u−1. Summing both quadratic arrays gives S_r=(8/15)(Q−52/Q+51/Q²). The limiting geometric series therefore equals

(1−41^−2)(8/15)[41/(1−41^−1) − (52/41)/(1−41^−3) + (51/41²)/(1−41^−4)]
=157511996/7245215.

Subtract the physically analogous geometric +4 to get the bare complementary 128531136/7245215. This is not a conjectured value at nonzero τ.

## 4. What is actually removed at literal fixed τ

Use again mathematics/fixed-map/physical_arithmetic_radical_suppression_20261204.md, now its (1) at τ=10^-80: the quantity bounded is **termwise absolute** W(v)=Σ_x |β_x β_(x+v)|, with Σ_(v∈G_m[N]∖{0})W(v)≤C N² exp(−cτ m/log(2N)). Retain arbitrary 0≤1−W_s≤1 without changing the bound. Identity v=0 is removed pointwise by W_s=1. Indeed §§1–2 already allow all displacement orders ≤exp(c_(A,τ) m/log m) after full root saturation and arbitrary subsets, with O(m^−A) total absolute size. Thus the bare revival mechanism is absent in the physical complement; its full signed nonradical contribution remains open.

## Finite arithmetic controls

In V8, modular binary powering of L for n=2,…,12, e=0,…,n−2, and k∈{1,2,11,40,42,83} checked exactly 396 cases: all entries L^(5·41^e·k)−I divisible by 41^(e+1), determinant of the divided block nonzero mod 41. For Q=41,1681,68921, direct integer sum over 5u+1≤j≤7u of 16[Q−2|10j−3Q|]² gives 35648, 2533342336, 174603696432064, respectively; the numerator identity is 15 times each equals 8(Q³−52Q+51). Rational evaluation of the convergent series gives 157511996/7245215, and difference from 4 is 128531136/7245215. The analytic tail and natural Gaussian proof are above, not inferred from finite arithmetic.
