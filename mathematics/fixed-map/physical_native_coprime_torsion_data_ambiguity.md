# Long-blank data ambiguity, including minimal blanks and cyclic-invariant colour data

Registered scope: **BGS-TRACE-949**.

This is a finite **comparison** construction at the stated upper arithmetic clock for every sufficiently large tower dimension. It uses the [blank support convention](physical_native_long_blank_torsion_ceiling.md). It neither retunes nor changes the literal fixed-τ operator, and is not a counterexample to its universality. It separates what bare blank correlations, subgroup class means, a Bloch supremum bound, and elementary cyclic/colour constraints can establish about a missing Bloch coefficient. Blanks here concern a **single bare displacement orbit** under the powers of L. They are not an arbitrary, simultaneously classified pair mask with independent source/target reroots.

## 1. Normalizations and generic long-blank obstruction

Let G = Fix L^m, D = |G|, H = (1/N) Z^2 / Z^2 ⊆ G at the upper arithmetic clocks, h = |H| = N^2, K = H^⊥ ⊆ Ĝ and ℓ = |K| = D/h. For a vector b on G set
  b-hat(χ) = Σ_x b(x) overline(χ(x)),
  B(χ) = |b-hat(χ)|^2,
  C(v) = Σ_x b(x+v) overline(b(x)) = D^(-1) Σ_χ B(χ) χ(v).
For a character ψ of H, the class mean ℓ^(-1) Σ_{χ|H=ψ} B(χ) equals Σ_{v∈H} C(v) overline(ψ(v)). Thus C|H = δ_0 is equivalent to all class means exactly one. A nonnegative B is the squared Fourier modulus of a genuine vector by inverse transforming its nonnegative square root.

For any symmetric E ⊆ G of density p = |E|/D = o(h^(-1)), start with B_0 == 1, A_0 = h/2, and perturb
  ΔB(χ) = A_0 1_{χ=1} - A_0/(ℓ-1) 1_{K\{1}}(χ).
Its inverse Fourier transform is λ_0 1_{G\H}, λ_0 = A_0 ℓ/[D(ℓ-1)], by summing the annihilator characters. Delete that change on E\H: equivalently, subtract λ_0 Σ_{v∈E\H} overline(χ(v)) from each ΔB(χ). The correction is real by symmetry, and its pointwise size is ≤ A_0 ℓ p/(ℓ-1) = o(1). The resulting B_1 = 1 + corrected ΔB lies in [0,h] for large N, all class means exactly one, with C_1 = C_0 on E∪H, but B_1(1) = h/2+1-o(1) and B_0(1) = 1. The usual all-origin bare blank of length >(3+ε) log_λ N has p = O(N^(-2-ε)) by the strip estimate, for fixed ε>0.

An elementary variant works with any E of density p < 1/2 if the common observations need not be exactly δ_0. Use the same corrected ΔB (each restriction sum zero), d_± = (±ΔB)_+, and r_ψ = ℓ^(-1) Σ_{χ|H=ψ} d_-(χ). Then B_0 = 1-r_ψ+d_- and B_1 = 1-r_ψ+d_+ at each class. Parseval for the normalized Fourier transform of 1_{E\H} gives r_ψ ≤ A_0/(ℓ-1) + λ_0 D sqrt(p/ℓ) = o(1) uniformly. At the trivial mode the difference lies in [h/4+o(h), h/2], and other mode changes have magnitude ≤ A_0/(ℓ-1) + λ_0 D p ≤ h/3 eventually. Thus cap and means and exact common E∪H data hold. The common C_0 differs from δ_0 uniformly by ≤2 max r_ψ, but no claim is made about an absolute sum of those errors on E. This is dataset-wide nonidentifiability and does not say that an arbitrary prescribed data record is ambiguous.

## 2. Exact minimal-blank comparison on an infinite subsequence

Take L = [[3,-4],[-2,3]], λ = 3+2 sqrt(2), and λ^r = a_r+b_r sqrt(2). Then L^r = [[a_r,-2b_r],[-b_r,a_r]], a_(2r)-1 = 4 b_r^2 and b_(2r) = 2 a_r b_r. In this section use r = 41^a, M_a = b_r/2 (odd), n_a = ceil(log_(41)(2M_a)), N = 41^(n_a), and m = 60*41^(n_a-1) (the admitted upper clock j=12, m/N=60/41). For large a, 2M_a ≤ N < 82M_a, n_a-1 ≥ a, and the n_a increase without bound. L^2 is I modulo 4 and L^5 is I modulo 41 (direct integer multiplication), so b_r is 2 modulo 4 (r odd) and is 2 modulo 41 (r is 1 modulo 5). Thus M_a is odd and coprime to 41. The two displayed doubling formulas imply 2M_a=b_r divides every entry of L^(2r)-I. Since 2r divides m, G contains the grid (1/(2M_a)) Z^2/Z^2, including H'= (1/M_a) Z^2/Z^2. The known upper-clock congruence also gives H=(1/N)Z^2/Z^2 ⊆ G; H intersects the 2M_a grid trivially.

Use the centered no-carry blank of length T = 2 ceil(log_λ(4N)), and permit all origins on a single bare displacement orbit. The midpoint estimate from the long-blank ceiling gives norm ≤ 2 λ^(-T/2) < 1/N for its centered lift. No nonzero point on the 2M_a grid can meet this, since every bare origin stays nonzero on that grid, whose shortest nonzero torus vector has norm 1/(2M_a) ≥ 1/N. The same exclusion applies to the symmetric E = {0} plus all such blank labels (and longer blanks). Consequently b_0=δ_0 and b_1=1_H'/M_a are already exact examples: C_0=δ_0 and C_1=1_H', hence match exactly on E∪H, B_0=1 and B_1=M_a^2 1_(H')^⊥ with cap N^2 and all class means 1, but B_1(1)≥N^2/82^2.

## 3. Replace both vectors by flat, exact cyclic-invariant norm chirps

Identify integer coordinates with O=Z[sqrt(2)], so L acts by multiplication by λ^-1. Under v ↦ (L^m-I)v, G is isomorphic to O/(A) with A=λ^-m-1. Let m=2u, M=2 b_u. Then A= -M sqrt(2) λ^-u, so its ideal is M sqrt(2) O. H' becomes (A/M_a)O/(A) and the quotient G/H' identifies with O/((M/M_a) sqrt(2)). Both indices d=M and d=M/M_a are even (M_a odd and divides M, or use b_r|b_u since r divides u). On Q_d=O/(d sqrt(2)) the coordinates are q modulo 2d and p modulo d. The function
  Z_d(q,p)=exp(pi i (q^2-2p^2)/(2d))
is well-defined because q→q+2d changes the exponent in units pi i by 2q+2d, and p→p+d changes it by -2p-d, both even. It is invariant under multiplication by λ^-1, since q^2-2p^2 is the norm. Its shift ratio by (r,s) is
  Z_d(q+r,p+s) overline(Z_d(q,p))
    = Z_d(r,s) exp(2 pi i (qr-2ps)/(2d)).
This last character of (q,p) is trivial exactly when the shift is zero in Q_d. Hence the normalized chirp has perfect autocorrelation. Put b_0(x)=D^(-1/2) Z_M(x) and b_1(x)=D^(-1/2) Z_(M/M_a)(x+H'). Both have exactly flat modulus and exact b_i(Lx)=b_i(x); their C and B are precisely those in section 2.

## 4. All sixteen ordered winding-colour data

The actual bare-root colour is c(x)=(L^m-I)x modulo 2, i.e. (q,p) modulo 2 in the O/(A) identification. It is onto, and H' has odd order so lies in its kernel. The colour map on both Q_d is (q,p) modulo 2, with kernel 2Q_d. For ordered colours α,β define
  C_{α,β}(v) = Σ_{x:c(x)=α, c(x+v)=β} b(x+v) overline(b(x)).
The summation is empty unless β=α+c(v); otherwise the norm-chirp shift ratio sums a character over a colour coset. By the perfect pairing just computed, the annihilator of 2Q_d is Q_d[2]: a shift pairing trivially with 2x is exactly a shift killed by 2. Thus baseline C_{α,β} is supported in G[2], and boosted C_{α,β} in the preimage H'+G[2], the (1/(2M_a)) grid. This follows either from oddness of |H'| or from orders: that grid maps to quotient 2-torsion and has the full preimage size 4 |H'|. Section 2 excludes all its nonzero elements from E and H. At v=0 both give exactly δ_{α,β}/4. Thus ALL sixteen signed observed functions on E∪H agree exactly, even with flat moduli and cyclic-invariant b. The full trivial Bloch intensities still differ by order N^2 under the same pointwise cap. No statement about physical β action, all clocks simultaneously, independently rerooted joint-pair data, or natural phase-space mask.

## 5.  Remove the subsequence: exact comparator at every large N=41^n, upper clock j=12

Set m=60*41^(n-1), H_0=log(lambda). For a>=1 and c a positive divisor of 60 other than 5 define d=41^a c and the centred cyclotomic integer
  F_(a,c) = lambda^(-phi(d)/2) Phi_d(lambda).
The half-degree is an integer; reciprocity and conjugation lambda->lambda^-1 leave this algebraic integer fixed, so F_(a,c) is an ordinary integer, positive at lambda>1. It is odd: lambda=3+2 sqrt(2)=1 mod 2 in O, and Phi_d(1) is odd for these d (it equals the prime for prime powers and 1 otherwise, and d has a factor 41). It is also prime to 41. Indeed O/41 has split coordinates sqrt(2)=+/-17, where lambda takes values 37 and 10; both have exact order 5. The polynomial identity Phi_(41^a c) mod 41 = Phi_c^(40*41^(a-1)) holds for 41 not dividing c, so neither value is a zero for c != 5 (cyclotomic roots retain exact order c in this characteristic). The centring unit does not alter divisibility.

The elementary Möbius product gives
  log F_(a,c) = (phi(d)/2) H_0 + sum_(e|d) mu(d/e) log(1-lambda^-e)
               = 20 H_0*41^(a-1)*phi(c) + O(lambda^(-41^(a-1))).
Indeed, any nonzero summand has 41-adic exponent a or a-1 in e, and the number of such summands is bounded uniformly in a for each c. The sum of the absolute errors over all a>=1 and allowed c is a finite fixed E_0. The sorted phi(c), with c|60 and c!=5, are
  [1,1,2,2,2,4,4,8,8,8,16].
They sum to 56 and their subset sums fill the integers [0,56] (each next number is at most 1 plus the sum of the preceding numbers). Thus for any nonnegative integer t with at most n-1 base-41 digits, select a subset of the c at each a<=n-1 whose weights equal the a-th digit; the resulting product R of F_(a,c) has log R=20 H_0 t+O(E_0). The factors correspond to distinct d|m, and the full cyclotomic product for lambda^m-1 shows R divides lambda^m-1 in O (the removed monomials are units). It is odd and prime to 41.

Choose t=floor((log(N/2)-E_0)/(20 H_0)). For large n its base-41 digit length is O(log n)<n, and the selected R satisfies
  (N/2) exp(-20 H_0-2E_0) <= R <= N/2.
Since 2 divides A=lambda^-m-1 in O and R is odd, 2R divides A. Thus G contains the (1/(2R)) torus grid, coprime to H_N, and the midpoint exclusion applies exactly as before. Set H' to its odd R-subgrid. Use the same norm chirps for G and G/H', and the same sixteen colour formulas. Both comparisons are exactly cyclic invariant and flat, match precisely on E and H_N for every colour, and obey all full compatible-character pointwise caps and exact class means, but B_1(1)=R^2 >= (1/4) exp(-40 H_0-4E_0) N^2 whereas B_0(1)=1. Thus the finite obstruction works for every sufficiently large tower dimension at the fixed admissible time ratio 60/41. This does not impose a common native unitary across clocks, and no claim is made for independent pair masks.
