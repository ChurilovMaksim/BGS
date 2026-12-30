# Exact all-rank occupation-gauge information obstruction (working proof; nonnative)

30 December 2026, EKB. This is a comparator for the *measured-to-unmeasured inference*, **not a counterexample to the literal kicked cat, not a result about its W6 orbit library, and not a numbered claim**. The all-rank measured occupation theorem equates refreshed-mask moments to finite CUE; the original common-origin power traces have a different target.

## 1. Statement

For every prime p>7 with p≡1 (mod 3), construct two unitary matrices V_{p,1} and V_{p,3} in the same position basis, with:

- identical exact Q_k(I,J)=|det V_{I,J}|² for **every** rank 0≤k≤p and every pair of subsets I,J of that rank; hence every monitored trace, gap, or statistic made only from the Q_k is identical;
- every one-body transition probability exactly 1/p, so the actual all-rank measured mixing theorem applies to both (no gap hypothesis is missing);
- identical determinant −1 and identical complex positive power traces Tr V_{p,1}^m=Tr V_{p,3}^m=1 for all 1≤m<(p−1)/3;
- opposite canonical unmeasured asymptotics. Using the original canonical w(t)=16(1−4|t−3/2|)_+² and V_p(A)=p⁻² Σ_{m≥1}w(m/p)|Tr A^m|²,

  V_p(V_{p,1})→0,   V_p(V_{p,3})→32/9 > 8/3.

The dimensions run through an infinite sequence. Indeed, if the primes p≡1 mod3 were the finite list p_i, choose n=3∏p_i. Any prime q dividing n²+n+1 is neither 3 nor a p_i; n has exact multiplicative order 3 modulo q (if n=1 mod q then q divides 3), hence q≡1 mod3, a contradiction.

All comparisons use one common position basis and exactly the same all-rank Q matrices, not just comparable singular gaps. The same complex prefix includes every fixed and logarithmic clock and a positive linear fraction of Heisenberg time. They do not have the literal native short-trace values in general.

## 2. Exact chirp-Fourier matrices and Weyl return

Let e_p(x)=exp(2πix/p), g be a primitive root of F_p*, and F(x,y)=p^{-1/2} e_p(xy). For s=1,3 set λ=g^s, r=(p−1)/s, t=−(λ+λ^{-1}) mod p, and define U_s=D_t F, D_t(x)=e_p(t x²/2), in modular half notation. The raw Weyl operator is T(a,b)u(x)=e_p(b(x+a/2))u(x+a). Direct finite reindexing gives

 F T(a,b)F*=T(b,−a),   D_t T(a,b)D_t*=T(a,b−ta).

Consequently U_s T(v) U_s*=T(S_t v), S_t=((0,1),(−1,−t)), det S_t=1 and tr S_t=λ+λ^{-1}. The eigenvalues λ,λ^{-1} are distinct for both s when p>7; their common order is r. Therefore S_t^m−I is invertible unless r|m, in which event S_t^m=I. The raw Weyls are an orthonormal matrix basis (normalized Hilbert–Schmidt); their adjoint permutation is exact, with no phase. Its ordinary supertrace is |Tr U_s^m|², giving

 |Tr U_s^m|² = #ker_Fp(S_t^m−I) = 1 if r∤m, p² if r|m.       (1)

U_s^r is scalar by either Weyl irreducibility or equality in the unitary trace bound. Thus its eigenvalues lie in a translate of the r-grid. Let c_a be their multiplicities. Finite Parseval over m mod r gives

 r Σ c_a² = p² + (r−1),   Σ c_a=p=sr+1.

Hence Σ(c_a−s)²=1 and Σ(c_a−s)=1. Exactly one c_a=s+1 and all others s. This proves the grid multiplicity without a choice of metaplectic scalar. The extra-site unit eigenvalue is exactly Tr U_s: the s uniform copies of the r-grid have trace zero (r>1). Define V_{p,s}=U_s/(Tr U_s), legitimate since |Tr U_s|=1. The extra site is now 1. Its complex trace is p if r|m, and 1 otherwise. Its determinant is (∏_{a=0}^{r−1}e^{2πia/r})^s=(−1)^{s(r−1)}=−1 for s=1,3, because r is even for these odd s and p≡1 mod3.

Finally both U_s and V_{p,s} have the same normalized Fourier matrix times a unitary diagonal on the left. For all I,J, det V_{I,J} is det F_{I,J} multiplied by the product of those row phases, unit magnitude; thus all Q_k equal exactly. In particular P=J. This also proves identical Q_k for arbitrary m powers of the **measured transfer Q_k**, not for the fresh compression of Ad(∧^k V^m).

## 3. Exact canonical asymptotics

For s=1, r=p−1. For large p no multiple of r lies in [5p/4,7p/4]. By (1), V_p(V_{p,1}) is at most 16×O(p)/p²=O(1/p).

For s=3, r=(p−1)/3. For p>16 precisely 4r and 5r lie in [5p/4,7p/4]. All other clocks contribute O(1/p) combined; the two exact scalar clocks contribute w(4r/p)+w(5r/p). By Lipschitz continuity this converges to w(4/3)+w(5/3)=2·16/9=32/9, with O(1/p) error. These are the original squared-tent conventions, not another weight.

For comparison s=2 gives limiting 16 from the single scalar clock 3(p−1)/2, but its rotated determinant is +1; the s=3 construction is stronger in exactly matching determinant. At p=7 the s=3 choice has repeated eigenvalue −1 and is not split diagonalizable, hence it is excluded; it serves as an explicit finite failure control. No all-prime maximal-order conjecture enters: λ is chosen inside each finite field, not by reducing one fixed integer matrix.

## 4. Representation-theoretic obstruction in the unmeasured surplus

This algebraic observation is separate from the comparator. For a unitary with eigenvalues e^{iθ_i}, write Z_i=e^{imθ_i}. Set S_h=Σ_{P∩Q=∅, |P|=|Q|=h} Z_P \bar Z_Q; in particular S_1=|Tr U^m|²−N. In the equal-rank exterior character ∧^k H⊗conj(∧^k H), a torus weight with h plus and h minus signs has multiplicity binom(N−2h,k−h), by choosing the common intersection of the two occupation subsets. In the difference character R_l=(∧^l H⊗conj(∧^l H))−(∧^{l−1} H⊗conj(∧^{l−1} H)) for l≤N/2, its multiplicity is d_{l,h}=binom(N−2h,l−h)−binom(N−2h,l−1−h). This difference character can also be interpreted via particle-hole and the global spin decomposition, but no irreducibility or representation classification is needed for the Fourier obstruction below. Thus χ_l=d_{l,0}+Σ_{h=1}^l d_{l,h}S_h with d_{l,0}=binom(N,l)−binom(N,l−1), precisely the diagonal occupation harmonic dimension; d_{l,l}=1. The pure fixed-power Haar post-Heisenberg reference is the zero-eigen-torus-weight multiplicity, in rank one N−1 after removing the scalar. The monitored zero-coordinate-weight compression has trace tending zero on each nontrivial harmonic layer, not that multiplicity.

Distinct S_h are independent Fourier orbit sums on the eigenvalue torus; a rank-only linear alternating projection canceling all h≥2 must have highest rank coefficient zero and then recursively all rank≥2 coefficients zero. To cancel all nonzero h also forces rank 1 coefficient zero. Global common scalar origin already acts trivially on these balanced weights; it cannot select individual coordinate or eigenvalue torus zero weights. This algebra does not identify physical W6 nonradical primitive deviations with spectral torus weights. No purely representation-theoretic alternating projection here evaluates the actual unmatched primitive sector.

## 5. Checks and scope

The adjacent replay uses exact cyclotomic arithmetic in Z[X]/(Φ_p(X)), with arrays indexed modulo p and equality tested modulo the all-ones vector, for p=7,13,19,31. It verifies all complex powers through r, exact scalar return after rotation, squared trace intensities, exact Newton determinant, computed rational canonical values, and the p=7 repeated-root failure control. Exact row-phase equality of all ranks follows from the proof; enumerating all large minors is unnecessary. A separate local numerical check of the same four primes also confirmed the full eigenvalue multiplicities and sampled minors in every rank.

This comparator demonstrates that the newly proved monitored all-rank Q_k data, determinant, and even exact common long complex prefix do not in themselves determine the unmeasured canonical power test. It is not a physical fixed-map counterexample, does not transfer native matched W6 data onto these comparators, and does not settle BGS or J₂.
