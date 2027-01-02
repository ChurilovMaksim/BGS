# Exact even-clock four-coset Gauss product and the true paired nonlinear action at the critical arithmetic scale

**Native finite interface, not a nonlinear trace bound.** S=((3,4),(2,3)), N=41^n, m=2t with t nearest log_lambda N. Put A=S^t, G_-=ker(A-I), G_+=ker(A+I) on the torus, D_± their cardinalities, and G=G_{2t}. Then G has four affine cosets of G_-+G_+, each represented four-to-one by pairs x∈G_-,y∈G_+. On each coset the exact bare odd quadratic refinement Q_{2t} splits into independent bare quadratics of x,y and linear characters; the literal nonlinear action is the coupled symmetric potential displayed below (in particular the balanced C^b representative from 3a49460b may be used unchanged). The prime 41 torsion is confined to the G_- factor with at most logarithmic growth of its elementary divisors. This yields exact strong bare product Gauss cancellation. It does NOT prove that cancellation survives the actual joint nonlinear mark or the actual Gibbs/vertical factors.

## 1. Complete root group, four cosets and parity
The intersection G_-∩G_+ consists exactly of two-torsion fixed by A, hence all four two-torsion points since S≡I mod2. D_-D_+=|det(A²-I)|=|G|. Thus sum map from product to G has kernel4, image index4. Every root is represented with equal multiplicity by four affine cosets. Representatives can be any genuine c∈G in each coset; no omission or weighting by period occurs. D_±≈lambda^t≈N.

In TRACE1250 notation write Q_h(z)=1/2[omega(z,(S^h-I)z)-n_q n_p] mod1, n=(S^h-I)z integral on a real lift. For x∈G_-,y∈G_+, put n_-=(A-I)x,n_+=(A+I)y. Cross polarization gives
\[
 Q_{2t}(x+y)-Q_{2t}(x)-Q_{2t}(y)=\omega(x,(A^2-I)y) =\omega((A^{-1}-I)x,n_+)\in Z.
\]
Thus exact orthogonality of the two factors, not merely a two-primary sign remainder. Direct expansion gives
\[
 Q_{2t}(x)=2Q_t(x)\pmod1,\qquad Q_{2t}(y)=-\omega(y,n_+)\pmod1.
\]
For the first, n_{2t}=(A+I)n_- even, and (A^-1-I)x=-A^-1 n_- integral. The extra half term involving omega(A^-1 n_-,n_-) is integer because A^-1≡I mod2. For the second n_{2t}=(A-I)n_+ even and (A^-1-I)y=-2y+A^-1 n_+; same even pairing. Thus the literal odd half-sign is retained and cancels these extra integer terms exactly. For affine c, cross terms are characters omega(c,(A²-I)(x+y)) and Q_{2t}(c) is a constant. No unverified phase separation of the actual nonlinear component.

## 2. Prime-specific rank and exact Gauss powers
S modulo 41 has order5, by direct powers (none of orders1..4 equals I); S^5-I=41 B, B=[[82,116],[58,82]] with det B=-4 a 41-adic unit. Hence A+I is invertible mod41 because A has odd order modulo41 (if (A+I)v=0 then A^5v=v=(-1)^5v implies v=0). If 5 does not divide t, A-I is invertible mod41 as well because S^t−I has same kernel as S−I by Bezout in the order-five cyclic group, and det(S−I)=-4 a unit. If t=5 ell, binomial expansion (I+41B)^ell shows A-I=41^{1+v41(t)}B_t with B_t invertible mod41: first expand powers 41^s inductively, where (I+41^j C)^41-I divided by 41^{j+1} is C mod41 for j≥1; then remaining exponent prime to41 multiplies leading term by a unit. Both elementary divisors of A-I thus have the same 41-adic valuation.

For a finite quadratic refinement on an abelian group with polar character B(x,y), the squared magnitude of a Gauss sum with any linear character equals |group| times the sum over its polar radical of the corresponding translated-phase character; the latter character either trivial or sums to zero. This follows by differencing and finite orthogonality, and remains true for degeneracy. On G_- the quadratic multiplier is 2N Q_t, its underlying polar pairing omega(x,(A-I)x') perfect (TRACE1250), so radical G_-[2N]. On G_+ the polar of Q_{2t}|_{G_+} is
 omega(y,(A²-I)y')=omega((A^-1-I)y,(A+I)y')=−2 omega(y,(A+I)y') mod1.
The pairing with (A+I)y' perfect by the same symplectic integer-lattice duality (A^-1+I is equivalent under A^-1), so N-multiplied radical G_+[2N]. Since A≡I mod2 both groups have full four two-torsion points. The resulting radical sizes are 4e0² and 4, respectively, where e0=1 if 5 does not divide t, and e0=41^{min(n,1+v41(t))} otherwise. In particular e0<=max(1,41t). Each complete half Gauss sum has magnitude 0 or sqrt(D_± rad_±), including affine character shifts; their product divided by sqrt(D_-D_+) ≤4e0, at most O(logN) at t~log_lambda N. With the four cosets and equal multiplicity this remains O(logN) for the normalized complete BARE trace (in fact direct full Gauss sharper constants). No positivity of nonlinear weights is invoked.

## 3. Exact paired nonlinear phase, preserving both physical times
For each affine representative c choose compatible real lifts b=(c+Ac)/2,h=(c-Ac)/2, so c+x+y=b+x+h+y and A(c+x+y)=b+x-h-y mod lattice. For V equal to the exact stationary potential H1 or any cohomologous representative (including balanced C^b of 3a49460b), the full exact period action correction is
\[
 \sum_{j=0}^{t-1} [V(S^j(b+x+h+y))+V(S^j(b+x-h-y))].
\]
This follows simply by splitting the literal 2t Birkhoff word; no approximation of H or deck phase. For each Fourier mode k the paired summand is exactly
\[
 2\widehat V(k)\,e(k\cdot S^j(b+x))\cos(2\pi k\cdot S^j(h+y)),
\]
in finite Fourier approximations and in the uniformly convergent balanced decomposition. Therefore the nonlinear mark is the exponential of a genuine coupled bilinear trigonometric phase in the two half labels. It does not factor into independent Gauss weights, nor does y→−y remove the coupling. The actual p_h modulus and θ_h/W6 remainder retain their own exact factors; only the V cohomology class was replaced.

The raw double sum on each coset has D_-D_+≈N² terms and normalized half-density ≈1/N (with actual pressure control; individual rate only near λ). To infer o(sqrt N) from a crude matrix Cauchy bound for the unit-phase coupling M(x,y), one would need ||M||=o(sqrt N), since both vectors of bare chirps have Euclidean lengths ≍sqrt N. This is impossible generically even for the M itself: ||M||_F≈N and rank≤min(D_-,D_+)≈N implies ||M||≥c sqrt N. Thus a proof at the critical scale must exploit the specific arithmetic chirp directions (or signed sum over the actual slip/hinge) rather than generic bilinear norm. Actual V_bal near-C² regularity alone does not ensure stationary-phase control on the critical discrete half-grid: semiclassical prefactor N multiplies the phase, including long-time Fourier harmonics, and real derivative bounds do not imply separation modulo integer lattice aliases. This is the remaining substantive coupled cancellation problem, not an actual negative result for the physical mark.
