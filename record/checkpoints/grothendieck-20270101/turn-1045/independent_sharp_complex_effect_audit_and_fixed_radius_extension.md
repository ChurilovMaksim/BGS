# Independent audit of general sharp complex positive-effect factor norm, and fixed-radius extension

Reviewed exact root source `publications_root/general_sharp_complex_positive_effect_signed_pattern_envelope.md` at SHA256 beginning e5728992 (full checksum record by root). **PASS all stated mathematics:** reduction A*E=B P, B positive contraction, t²≤a≤t, perpendicular inner-product bound, 2×2 extremal attainment, complex norm formula and exact w=1 curve, r≤1 signed generating coefficient maximum and leading saving.

Details: for f=x+y unit, normalization x/u=e gives a=<e,Be> real, t=||Be||. Positivity B²≤B and Cauchy imply t²≤a≤t; since Pe=e, ||(I−P)Be||²≤t²−a². After expanding ||(I−wBP)f||², bound the sign-variable cross term by 2|w|u v sqrt(t²−a²); the resulting Rayleigh matrix has both diagonal and offdiagonal bounds correctly signed. For converse choose B=[[a,b],[b,c]], b=sqrt(t²−a²), and c in [b²/a, 1−b²/(1−a)] (endpoints a=0,1 diagonal). Interval nonempty iff b²≤a(1−a) equivalent t²≤a; Schur positivity gives 0≤B≤I. A=I and P=e₁ projection realizes exact Rayleigh matrix up to an offdiagonal unit phase. For Re w≥0 the first diagonal and positive offdiagonal magnitude decrease with a, so maximizing at a=t² is valid. For w=1 derivative of squared norm function 1−t²/2+t√(4−3t²)/2 is −t+(2−3t²)/√(4−3t²), with unique interior root t=1/√3; squaring also produces t²=1 but violates sign and is not an extra root. Exact saturation 2/√3 and expansion 1+ε/2−3ε²/8+O(ε³) follow. On |z|=R≤1, w=1−z has Re≥0, |w|²−2Re w=R²−1 independent angle, maximizing remaining offdiagonal at z=−R is valid. For fixed R the small-t expansion is uniform t≤ε, so sup over t gives same leading coefficient by evaluation at t=ε and an upper bound using t≤ε. Cauchy bound D r^−k∏ V(r^{k_j},ε_j) uses the entire exact signed polynomial, not a triangle over individual occurrence terms. If max ε_j→0, Σ ε_j²=o(Σ ε_j), giving stated exponential ratio improvement for same fixed radius. No extension to arbitrary family of overlapping occurrences inferred.

## New leading coefficient for all fixed R>0 (including R>1)

Keep the same exact finite norm formula. Write a=t u, u∈[t,1]. For fixed w, bounded on any fixed-R circle, the Hermitian matrix of the squared norm equals I+t M_w(u)+O_R(t²), where M has first diagonal −2 Re(w)u, second diagonal zero, offdiagonal |w|sqrt(1−u²). Thus its largest eigenvalue is uniformly

    1+t f_w(u)+O_R(t²),
    f_w(u)=−Re(w)u + sqrt(|w|²−(Im w)²u²),  0≤u≤1.

If Re w≥0, the maximum equals |w| at u=0. Although a=t u with u=0 is not feasible for positive t, u=t is feasible and changes this maximum by O_R(t), so the leading coefficient is attained. If Re w<0, put A=−Re w>0, C=|Im w|. Then f_w(u)=A u+sqrt(A²+C²−C² u²) and its maximum is 2A for A≥C (endpoint u=1), or (A²+C²)/C for 0<A<C (attained u=A/C). For C=0 use the first case. These elementary derivative formulas follow from solving f'_w=0. We only need the circle supremum and it is obtained at endpoints z=±R; thus no loss of uniformity near a possible u=A/C→0 is needed.

For |z|=R with w=1−z, if R≤1 only the first case exists and gives ≤1+R. For R>1 and Re w<0 put x=cos θ>1/R, A=R x−1, C=R sqrt(1−x²). When A≥C, fmax=2A≤2(R−1). In the second branch the value is

    (1+R²−2R x)/(R sqrt(1−x²)),

and x lies between 1/R and the unique x_0∈(1/R,1) solving A=C (A increasing, C decreasing). Its derivative has sign ((R²+1)x−2R), denominator positive, so there is no interior strict maximum. At x=1/R its value is sqrt(R²−1)<1+R, and at x=x_0 it is 2A≤2(R−1). Both candidate global maxima 1+R and 2(R−1) are attained at z=−R and z=R respectively (u=t feasible in the former case, u=1 in the latter). Therefore

    V(R,ε)=1+½ max(1+R,2R−2) ε+O_R(ε²)     for each fixed R>0.

At R=3 the competing first-order branches meet. Against the optimal sharp miss plus absolute hit bound U_1(ε)+Rε=1+(1/2+R)ε+O(ε²), the actual signed coefficient first-order saving is min(R/2,3/2) ε for every fixed R>0. For a heterogeneous array of small ε_j with fixed R and max ε_j→0, the same product ratio improvement follows as in the original root proof. This strengthens the leading asymptotic outside the unit circle but is explicitly NOT a growing-radius uniform estimate or a native high-hit cancellation theorem. Exact finite optimum for general R remains the original two-variable optimization; only leading asymptotic optimized here.
