# Literal arithmetic split-basis singular mixing gap and dense cyclic signed sector

**Stable claim:** BGS-TRACE-1171

**Scope.** Literal U_N=K_N M_N, K_N=exp(iNτ A_N), τ=10^-80, N=41^n, zero boundary. The exact split metaplectic basis of the bare cat from TRACE-1168 is retained. This proves a uniform singular gap for the genuine one-step position transition in this arithmetic basis, not merely a bound on its entries; consequently the dense paths in this basis carry the entire cyclic ramp and a once-counted signed near-rotation neighborhood has the same ramp. The unmarked canonical V_N remains open.

## 1. Exact compression and the small good patch

Use the ordinary Weyls W_u of TRACE-659, for integer labels u (aliases differ by unit phases), with normalized matrix HS inner product. In the exact split basis, the diagonal algebra is precisely the Weyl subspace P_L with L={ (q,p): p=s_n q mod N }, s_n²=2 mod N. For nonzero centered u in L, |u|∞>=sqrt(N/3) by the integer quadratic obstruction. Distinct residue representatives in L have the same torus-distance lower bound. P_0 denotes the rank-one scalar subspace; P'_L=P_L-P_0.

The bare cat permutes L up to phases, so it suffices to bound ||P'_L Ad(K_N) P'_L||. Its representation in the orthonormal coordinate-diagonal matrix units of the split basis is the centered unistochastic matrix of K', namely (|(K')_{xy}|²)-J, J_{xy}=1/N, on the traceless part. Right multiplication by the split bare permutation does not change its norm. Let Q=Ad(K_N).

For integer u and v=u/N, b=-J_s v (J_s is the symplectic matrix J of TRACE-659, not the uniform projection), the exact translation identity is Q W_u=Y_b W_u, Y_b=K_0 K_b^{-1}. The proof of TRACE-659 G3 with just these two intervals gives
Y_b=Op(exp(iN S_b(z)) B_b(z))+O_{2,N}(N^-1),
uniformly in b, with real periodic action S_b, smooth amplitude B_b, |B_b|<=2, and smooth dependence on real b, including periodic seams. Its same short-characteristic estimates give S_b=τ(g(z)-g(z+b))+R_b, ||R_b||_{C^4(z,b)}<=10^40 τ², R_0=0. Indeed the action and its p,z flows undo exactly at b=0, and the two intervals lie within the same four-interval bounds. All fixed derivatives of S_b,B_b are uniformly bounded; the small-τ first derivative estimates from the characteristic construction apply with only two intervals. The ordinary Weyl multiplication law gives
Op(f) W_u = Op(e(u·z) f(z+J_s v/2)).
Consequently
Q W_u=Op(e(u·z) exp(iN T(v,z)) a(v,z))+O_{2,N}(N^-1), (1)
where T(v,z)=S_{-J_s v}(z+J_s v/2), a(v,z)=B_{-J_s v}(z+J_s v/2), and e(x)=exp(2πix). These formulas are in ordinary integer-lift symbols, so allow u+k outside the centered box without discarding alias phases. The functions T,a are smooth for v in any fixed bounded box, as used when k is short.

For centered v≠0 write ρ=|v|∞=|b|∞, h_v(z)=T(v,z)/(τρ). The normalized phase family extends smoothly in the polar parameters (ρ,v/ρ) at ρ=0 by R_0=0 and the corresponding vanishing of g-g_b. The actual Hessian witness TRACE-659 G11 shows that for every centered b≠0 some physical z has |det D_z²[(g(z)-g(z+b))/ρ]|>=10^-8. This was proved there by the exact Fourier coefficients of the (l,2) Hessian determinant for the p degree-one symbol. It persists for h_v by the uniform C^4 R-bound and R_0=0, including the translated midpoint and limiting directions: each normalized error derivative in z through order3 is at most 2·10^40 τ. Thus choose z_v with |det D²h_v(z_v)|>=0.9·10^-8.

Constants needed below can be taken as follows. The native g has sum of absolute Fourier coefficients <2, |k|_1<=10, so each partial derivative of order j has norm <=2·64^j. A normalized displacement difference in a derivative of order j is bounded by 4·64^(j+1), by integration over the centered b segment. Including the negligible R term, ||∇h_v||∞<2·10^4, the Euclidean Hessian operator norm is <3·10^6, and all third partials are <7·10^7. Hence the smallest singular value at z_v exceeds 10^-15. On the Euclidean ball of radius 4r with r=10^-25 about z_v, all matrices D²h_v differ from their value at z_v by <2·10^-16: use the bound for third partials and the size-two matrix norm. These balls are interpreted in a lifted torus chart. Thus the Hessian remains invertible, the gradient injective on this convex ball (difference from the same invertible matrix gives a uniform lower Lipschitz bound), and |det D²h_v|>=4·10^-9 there. The bound on det follows by factoring the witness Hessian and using ||H_0^-1(H-H_0)||<.2. Pick χ_v the translate of one fixed real smooth radial cutoff 0<=χ<=1, equal to 1 in the ball of radius r/2, supported in radius r. Derivatives in z are uniformly bounded, possibly very large but fixed. No smooth choice of z_v as a function of v is needed.

## 2. Controlled removal of the bad patch as an input contraction

Define the torus map
Ξ_v(z)=z+(2π)^-1 ∇_v T(v,z).
It is a smooth diffeomorphism, because ||D_z(Ξ_v-id)||op<=10^10 τ<1/10 by the same short action bound, its derivative and the explicit leading g term. (One can invert the periodic small displacement by contraction in a lift.) Its real Jacobian in absolute value is >=1/2. Put
β_v(y)=1-χ_v(Ξ_v^-1(y)).
All fixed z-derivatives of β_v are bounded uniformly over centered v≠0, since Ξ and its inverse have uniform spatial derivative bounds, χ_v is a fixed translated cutoff. Also
||β_v||_{L²(T²)}² <= 1 - 1/2·π(r/2)^2 <= 1 - 10^-51. (2)
The area bound uses the region where β_v=0, not any cancellation.

Define the rectangular input operator D on the orthonormal W_u, u∈L\{0}, by
D W_u = Op(e(u·z) β_v(z)) = Σ_{k∈Z²} βhat_v(k) W_{u+k}.
Its norm satisfies
||D|| <= sqrt(1-10^-51)+o(1). (3)
Indeed truncate each column at |k|∞<=sqrt(N/3)/3. Different u give disjoint Weyl residue supports, since their modular separation is >=sqrt(N/3); within each such truncated column there are no aliases. The truncated norm equals at most the largest column norm, bounded by (2) and ordinary Parseval. The tail is bounded in operator norm by Σ_{|k|∞>sqrt(N/3)/3} sup_v |βhat_v(k)|=o(1): for each fixed k, W_u↦W_{u+k} is isometric up to alias unit phases, so the coefficient supremum bounds that map. Uniform derivative bounds give arbitrarily fast Fourier decay. This is a true rectangular operator-norm estimate, not a columnwise estimate multiplied by sqrt(N).

The exact unitary Q applied to this input has, columns, the following controlled WKB:
QD W_u = Op(e(u·z) exp(iN T(v,z)) a(v,z) β_v(Ξ_v(z))) + O_{2,N}(N^-1). (4)
For verification, expand each W_{u+k} by (1) at v+k/N. For |k|∞<=sqrt(N), Taylor gives N T(v+k/N,z)=N T(v,z)+∂_v T(v,z)·k+O(|k|²/N), and a(v+k/N,z)=a(v,z)+O(|k|/N), with the same bounds for fixed spatial derivatives of these Taylor remainders. These bounds after multiplying phases are valid for normalized-HS quantization: the scaled Sobolev alias estimate of TRACE-659 G3,
||Op(f)||_{2,N}²<=C Σ_{l}(1+|l|/N)^4 |fhat(l)|²,
bounds a symbol by its L² norm and derivatives through order two scaled by N. Real phase Taylor error, using the integral formula for exponentials, and |u|<=CN, |k|<=sqrt(N), give an O((1+|k|)^C/N) error in this norm. This also accounts for the Op error in (1) uniformly. The remaining phase is e(k·[z+(2π)^-1∂_vT])=e(k·Ξ_v(z)); summing over k with the uniform rapid decay of βhat gives (4). For |k|>sqrt(N), the Q-image of the discarded input tail is bounded by unitarity and Σ|βhat|. The corresponding approximating term has polynomially bounded scaled derivatives in (1+|k|/N), hence its quantization tail is also arbitrarily power-small. All aliases are handled by the exact integer-lift Weyl identities; no phase is declared periodic in v after dropping the alias conventions.

There are only N-1 input columns. Therefore the O(N^-1) errors in (1),(4) have joint normalized-HS-induced operator norm O(N^-1/2), by the ordinary rectangular Frobenius bound in the orthonormal Weyl basis. Since β_v(Ξ_v)=1-χ_v, we have
Q P'_L = QD + G + E, ||E||=O(N^-1/2),
G W_u = Op(e(u·z) exp(iN T(v,z)) a(v,z) χ_v(z)). (5)
In (5), domain is the nonzero split Weyl subspace, so QP'_L denotes restriction. The norm of QD equals ||D|| by exact unitarity, with no symbol approximation to its norm.

## 3. Good part has small full matrix norm on the split lattice

We prove the row/column Schur bounds on P'_L G. The ordinary Fourier coefficient at lift v_out of G W_u is the integral of χ_v a(v,z) exp(iN T(v,z)) e(-d·z), d=v_out-u. Set L_u=Nτρ=τ|u|∞. This tends to infinity uniformly over nonzero u∈L since |u|∞>=sqrt(N/3).

For |d|∞<=R_u=10^5 L_u, the absolute size of the integral is at most 10^7/L_u for all sufficiently large N, uniformly in u and d. Indeed the phase is L_u[h_v(z)-2π (d/L_u)·z], with D²h_v within the invertible patch. The gradient is injective on the larger radius-4r ball. If a stationary point lies in the radius-2r ball, use the uniform two-dimensional stationary-phase formula on that ball with the smooth radius-r supported amplitude: its leading coefficient is at most (2π/L_u)·2 /sqrt(4·10^-9) < 2·10^5/L_u, and the remainder is O(L_u^-2) uniformly. This holds also if the point lies outside the amplitude support (then the leading term vanishes), using a smooth cutoff on the larger chart. If there is no such point, the gradient is uniformly separated from zero on the support: the lower Lipschitz/inverse bound on the radius-4r ball puts a fixed-radius image neighborhood around every point of the radius-r ball inside the image of the radius-2r ball. Nonstationary integration by parts gives O_A(L_u^-A). Uniformity follows either from those bounds or from the compact normalized phase family, with z_v restricted to the closed set of witnesses above and d/L_u in a compact box. Thus the stated constant for the leading bound holds eventually, despite the fixed but tiny radius. For |d|∞>R_u, choose the largest coordinate of d. Since ||∇T||∞<2·10^4 τρ, the derivative of the total phase in that coordinate has modulus >=c|d|∞, and all its higher derivatives are O(|d|∞). Repeated integration by parts gives O_A(|d|∞^-A), uniformly in u,d. This also controls every noncentral Fourier alias.

More explicitly, for W_{v_out} with centered residue label in L, the coefficient of G is the sum over d=v_out-u+Nℓ with unit alias signs. At most one such d has norm <=R_u<N/3. All other terms have the just-given tail bound. The total row and column sum from all large d is o(1): each such |d|>=cτ sqrt(N), noncentral aliases are summably bounded, and there are only N matrix entries per row/column. Choose A>4 with fixed τ and the large-derivative constants; all limits are N→∞.

For any R<N/3 the lattice count in a box of sup radius R is <=2+24 R²/N. Indeed disjoint sup boxes of side sqrt(N/3) around its points fit in the enlarged box, giving (1+2R/s)^2<=2+8R²/s², s=sqrt(N/3). Differences of labels in L are in its lifted lattice, even when the centered representatives wrap. Thus each column's small-d row sum is
<=10^7/L_u (2+24 R_u²/N)
<=2·10^7/(τ|u|∞)+2.4·10^18 τ |u|∞/N.
For a fixed nonzero row v_out, in every small-d contribution |u|∞ and |v_out|∞ differ by at most R_u, by the triangle inequality for torus sup distance (these are centered torus distances to zero). In particular |u|∞ is between |v_out|∞/2 and 2|v_out|∞ and |d|∞<=2·10^5 τ|v_out|∞. The same count now gives a row bound
<=4·10^7/(τ|v_out|∞)+1.92·10^19 τ |v_out|∞/N.
The first term in either bound tends to 0 uniformly. Since centered norm <=N/2, both row and column sup limits are <=10^20 τ. Schur's inequality gives
limsup_N ||P'_L G|| <= 10^20 τ =10^-60. (6)
There is no absolute sum over N stationary-phase columns in the discarded bad part; its norm was controlled before any such sum by (3).

Combining (3),(5),(6) proves
limsup_N ||P'_L Ad(K_N)P'_L|| <= sqrt(1-10^-51)+10^-60
<1-10^-52. (7)
The tiny gap is uniform in N and not an effective onset claim. This establishes a strictly contracting centered split-position transition for the literal map U:
B_N(x,y)=|(W^-1 U_N W)_{xy}|²,  ||B_N-J||op <= 1-10^-52
eventually (the strict inequality in (7) leaves room). The bare permutation itself has no such gap. Unlike a flat-entry estimate alone, this is a complete singular gap on all centered vectors in this exact arithmetic basis.

## 4. Actual dense cyclic ramp

B_N is doubly stochastic. Its constants reduce it, (B_N-J)^m=B_N^m-J, so
|Tr B_N^m-1| <= N ρ_*^m, ρ_*=1-10^-52<1.
Let q_N=max_{xy} B_N(x,y). TRACE-1168 gives q_N<=C_τ N^-2γ for some fixed γ>0. For a cyclic state path x of length m, A(x)=∏ U'_(x_(j+1),x_j), U'=W^-1UW, let d(x) be its least period. The exact once-counted rotational pair sum is D_m=Σ_x d(x)|A(x)|². As in FM-021,
0<=m Tr B_N^m-D_m<=m² N q_N^{m/2}.
Indeed a proper-period word of period ℓ|m, ℓ<=m/2, repeats at least m-ℓ extra factors in squared amplitude, costing q_N^(m-ℓ), and its single-period probability sum is Tr B_N^ℓ<=N. Thus D_m=m+O(m N ρ_*^m+m²N q_N^(m/2)). For any fixed positive compact Heisenberg band weight w, N^-2Σ_m w(m/N)D_m→∫ t w(t)dt. For the canonical w this is exactly 4.

By TRACE-1168, paths with at most εm deviations from the arithmetic bare permutation, for sufficiently small positive ε, have exponentially super-small total absolute amplitude in this band (each factor small, at most N potential outputs for deviations). Their cyclic-diagonal probability mass, multiplied by m, is also negligible, by Σ |A|² <=(Σ|A|)². Thus this cyclic ramp 4 is carried entirely by **dense non-bare state histories**, not the commuting scalar Pell cycles. Full canonical V_N is unchanged o(1) after removal of those sparse paths including all cross terms, as previously proved.

## 5. Once-counted signed near-rotation shell of dense histories

The uniform singular gap also gives actual phase-sensitive suppression of a linear Hamming neighborhood of the cyclic rotation sector, in this split basis. Let x,y be two rooted cyclic paths with signed weight A(x)conj(A(y)), and d_rot(x,y)=min_s #{j:x_j≠y_(j+s)}. Fix a small positive ε with
H(ε)+(1-2ε)logρ_*<0, where H is binary entropy.
Also require ε<1/4 and ε<γ/(1+4γ), with the γ of TRACE-1168. Such ε>0 exists (H(ε)→0). For h=⌊εm⌋, the true once-counted signed sum S_m(h) over all d_rot<=h equals D_m+O(exp(-cN)) uniformly on any fixed positive compact Heisenberg band.

For one alignment (rotate y so aligned), prescribe exactly j>0 mismatch dates. In U'⊗bar U' transfer on both shores, compress each matched vertex to the equality space with embedding E e_x=e_x⊗e_x. A consecutive mismatch run, with exact unequal projections internally, gives a contraction F between common endpoint spaces and annihilates the uniform line on both sides. This is exact unitarity: summing the common endpoint first for fixed internal labels is an inner product of two different rows/columns of U', hence zero. Between mismatch runs, matched-to-matched edges contribute B_N^ℓ. These can be replaced by B_N^ℓ-J (include I-J at ℓ=0), giving trace bound N ρ_*^(m-j-q) <= N ρ_*^(m-2j), where q<=j is the number of mismatch runs. This is a signed contraction, not a stochastic probability of unequal paths. Summing over the <=(m+1)exp(m H(ε)) patterns with 1<=j<=h, and m cyclic alignments, gives exponentially small total by the entropy condition. A zero-mismatch alignment contributes Tr B_N^m.

We justify counting the union once, despite the much weaker pointwise ceiling in this arithmetic basis than in the original physical-coordinate WKB. Two distinct candidate alignments s,t imply x_j=x_(j+s-t) at all but <=2h dates, and the analogous condition for y. For any fixed nonzero displacement d mod m, deleting <=2h directed comparison edges from the additive d cycles leaves at most gcd(m,d)+2h <=m/2+2h equality components. This bound remains valid for two-cycles and duplicates. In the squared path probability, drop the closing edge (<=1), reveal labels in chronological order from 0 to m-1, and whenever an equality component has already appeared, the prescribed next label costs at most q_N. Other next labels are summed with stochastic column sum one. This sequential estimate is valid by backward induction on remaining reveal steps; the first chronological label costs at most N. Hence each fixed deletion mask has squared-mass at most N q_N^(m/2-2h). At most 2^m masks suffice. Given x eligible under (say) the s alignment, there are at most 2^m N^h possible y with <=h mismatches. Therefore, on E_s∩E_t, Σ_(x,y) |A(x)|² <= N·4^m N^h q_N^(m/2-2h), and the same for |A(y)|². By Cauchy–Schwarz this also bounds the absolute signed mass of the intersection. Its exponent of N is bounded by [ε-γ+4γε]m, strictly negative by choice of ε. Summing over m² pairs of distinct alignments (and even an additional m multiplicity factor) is exp(-c'm logN). The once-counted union thus differs from the sum of individual signed alignment totals by only that absolute error. The zero-mismatch rotations are likewise counted once up to the known proper-period exponential error. This proves the stated near-rotation shell suppression, with no selector imposed on an already-small signed sum.

By the full absolute sparse individual-path deletion of TRACE-1168, the same conclusions hold after excluding any pair with one of those sparse paths: in this near-rotation set, the cyclic term's lost mass is negligible, but the direct signed deletion for all cross terms in whole V_N is the earlier theorem. Caution: do NOT infer arbitrary subset deletion from a small complete signed cross term. For the near-rotation shell itself, loss from sparse paths is in absolute units by the following direct bound. Each near-rotation neighbor y of x has |A(y)|<= (C_τ N^-γ)^m by TRACE-1168, and there are at most m 2^m N^h possibilities. The total Σ_sparse x |A(x)|<=N exp(-c_s m logN), with the actual bound N 2^m N^(ε_s m)(C_τ N^-γ)^m, ε_s<γ. Multiplying gives N m 4^m C_τ^(2m) N^[(ε_s+ε-2γ)m], exponentially super-small for ε_s<γ and ε<γ. The symmetric removal of sparse y is identical. This proves that the split cyclic ramp and its positive-fraction near-rotation neighborhood are carried solely by dense non-bare histories. The far, mutually different dense histories can still interfere at Heisenberg scale; their required full signed correction is not evaluated.
