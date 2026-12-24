# Portable exact repeated-character triangle rigidity for every prime p≥5

**Registry:** BGS-TRACE-1248.


This is an abstract finite Fourier and exact repeat theorem; it isolates the geometry/algebra behind the actual isolated period-three class. It does not assert existence of such a complete action class for generic quantized maps.

Let G and G' be finite abelian groups, with G included in G'. Let a,b∈G^ and a',b'∈G'^ have exact prime order p≥5 and be independent over F_p at each level. Assume for a fixed integer k≥2 that a'|_G=a^k and b'|_G=b^k. Let the original three-term inverse character sums be u=c χ₀(1+a+b), u'=c'χ₀'(1+a'+b'), where c,c' are unit complex numbers and χ₀,χ₀' are characters. Suppose competing coefficient vectors on each level have exactly three distinct character labels and all three coefficients have modulus one, with inverse sums v and v'. Assume pointwise modulus equality |v|=|u| and |v'|=|u'|. Remove common scalar phases by normalizing ratios at the identity, and assume the resulting unit multiplier r=(v/u)/(v(0)/u(0)), r'=(v'/u')/(v'(0)/u'(0)) obeys the exact repeat compatibility r'|_G=r^k.

Then r itself is a character of G.

Proof.

1. The sums 1+a+b and 1+a'+b' are nowhere zero: the sum of three unit complex numbers including 1 can be zero only at the two nontrivial cubic roots of unity, incompatible with order p≥5. Thus all ratios are defined. Also v(0),v'(0) are nonzero by modulus equality.

2. Fourier expansion of |u|² has constant term 3 and exactly six nonzero difference labels, each coefficient 1. They are ±a, ±b, ±(a−b) in the additive character group after translating away χ₀. Independence guarantees these are distinct. Since v has exactly three distinct unit coefficients, it has six ordered distinct pairs. For each of these six required labels the modulus equality forces at least one pair from the competitor. Therefore every required label occurs exactly once, and no other nonzero label occurs. Its coefficient is exactly 1, so the corresponding ordered coefficient product is 1. Every pair is included, forcing all three output coefficients equal. The same reasoning applies on G'.

3. For support rigidity, choose one output label and translate it to zero. The other two are differences belonging to the explicit set D={±a,±b,±(a−b)}, hence belong to the embedded F_p² subgroup. Identify a=(1,0), b=(0,1). The normalized possible vertices range over the six integer vectors D₀={(1,0),(0,1),(-1,0),(0,-1),(1,-1),(-1,1)}. Their mutual difference must lie in D modulo p. Each coordinate of their difference lies in [-2,2], so comparing with a coordinate in [-1,1] yields discrepancy at most3<p. Consequently modular equality is actual equality as integer vectors. The 12 allowed ordered pairs are the adjacent vertices of the six-cycle in the following order (cyclic indices):

       (1,0), (0,1), (-1,1), (-1,0), (0,-1), (1,-1).

   These and only these have difference in D₀: subtracting the coordinates verifies each neighboring pair, while every nonneighbor pair has a coordinate of magnitude 2 or has both coordinates with same nonzero sign. The six unordered pairs yield exactly the translates of the reference triangle {0,a,b} containing zero and those of its inversion containing zero. Thus the output support is a translate of the original support or its inversion. This does not require enumeration over growing p.

4. Since its three coefficients are equal, the normalized multiplier r is either a character χ or

       χ R(a,b),     R(a,b)=(1+conj(a)+conj(b))/(1+a+b).

   Normalization at the group identity cancels the common scalar, and R(1,1)=1. The same two alternatives hold for r' on G'.

5. If reflection holds at the first level, independence of a,b implies that the map X↦(a(X),b(X)) has image the whole μ_p², so choose X with a(X)=1, b(X)=z primitive p. (The image is a vector subspace; failure of surjectivity gives a nonzero annihilating relation contradicting independence.) Then R(a,b)(X)=R_p(z)=(2+z^(-1))/(2+z). The repeat law and the character evaluations being roots of unity force either R_p(z)^k or R_p(z)^k/R_p(z^k) to be a root of unity, according to whether the second-level alternative is translation or reflection. Both are impossible by the prime-reduction lemma in the prime-reduction lemma below. Thus the first-level support must be translated, so r is a character.

This proof holds in every finite abelian character group with the stated complete three-label sector and exact repeat compatibility. It requires neither initial rationality of the unit multipliers nor special arithmetic of the ambient map; only the finite Fourier structure and the repeat law. Contextual application to the actual BGS isolated length-three twist class uses p=7 and k=2, exact K=1 cap/Parseval and Lindemann–Weierstrass to establish the hypotheses. It still does not establish the full physical spectral statistic or mean action isolation for general systems.

The ordinary mathematical proof is given above; a full Lean formalization of this all-prime Fourier/repeat theorem has not yet been done. Isolated Lean modules prepare exact finite triangle classification at p=7, unit sum alignment, and the actual p=7 prime-reduction obstruction; kernel status is recorded separately. No external review or novelty priority is claimed.

# Appendix: Prime-reduction obstruction for reflected triangular quotients at every prime p≥5 and every repeat k≥2

Let p≥5 be prime, z a primitive p-th root of unity in C, and put

    R(z)=(2+z^(-1))/(2+z).

Then R(z) is not a root of unity. More strongly, for every integer k≥2, the quotient R(z)^k/R(z^k) is not a root of unity.

Proof. All denominators in these quotients are nonzero in C by |z|=1. Since p is odd, the prime cyclotomic polynomial has value

    A = Phi_p(−2) = (2^p+1)/3 > 1.

This integer is odd because 3A=2^p+1 is odd. Moreover −2≡1 modulo 3, so A≡p modulo 3, which is nonzero. Take any prime divisor ell of A; necessarily ell≠2,3. Irreducibility and monicity of Phi_p (irreducibility follows by Eisenstein for Phi_p(X+1)) give the well-defined ring map

    f : Z[z] → F_ell,    P(z) ↦ P(−2) mod ell.

For a prime p, Phi_p(X)=(X^p−1)/(X−1). Hence r=f(z)=−2 has r^p=1 in the target field. The element r is not 1 since ell≠3, so its order is exactly p. In particular r is invertible. The numerator 2+z^(−1) reduces to 2−1/2=3/2, nonzero, and the denominator 2+z reduces to zero. Thus no equality (2+z^(−1))^m=(2+z)^m is possible for any m≥1; clearing denominators proves R(z) is not a root of unity.

For k≥2, write

    Q_k = R(z)^k/R(z^k)
        = (2+z^(−1))^k (2+z^k) /
          [(2+z)^k (2+z^(−k))].

All four parenthesized factors are in the integer cyclotomic ring (negative powers reduce modulo p). If k is not congruent to 1 modulo p, then r^k≠r=−2, so 2+r^k is nonzero. Thus the numerator maps to (3/2)^k(2+r^k)≠0, whereas the denominator maps to zero. Raising any purported root-of-unity equality to its positive order would again contradict the field reduction.

If k≡1 mod p, then z^k=z and Q_k=R(z)^(k−1). As k−1>0, a root-of-unity relation for Q_k would imply one for R(z), already excluded. This proves the claim for all k.

Interpretation. In any exact primitive-repeat scheme where a reflected triangle quotient at one return would, upon a k-fold repeat, force either R(z)^k or R(z)^k/R(z^k) to be a root of unity for a primitive p-character value z, this rules out the reflected branch for every k≥2 and every prime p≥5. The proof is not specific to p=7 or to doubling; it is a portable obstruction based on a single finite residue field detecting a pole. It does not establish the separate action-class, character duality or autocorrelation hypotheses needed to reach such a reflected quotient in an actual quantum map.

The special p=7,k=2 case uses ell=43 and is the subject of the candidate [NativeSevenReflectionReduction](../../formalization/Bgs/NativeSevenReflectionReduction.lean). The all-prime all-repeat extension here is a complete ordinary mathematical proof; it has not yet been fully formalized in Lean; the field reduction and repeat split were independently audited. No priority claim.
