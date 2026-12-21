# Exact projective phase independence on the native 41-power tower

**BGS-TRACE-1005.** Let \(N=41^n\), \(n\ge1\), and use the exact zero-character map \(U_N=e^{iN10^{-80}A_N}M_N\). If its eigenvalues are \(\lambda_1,\dots,\lambda_N\), then
\[
  \prod_{j=1}^N\lambda_j^{u_j}\in\overline{\mathbb Q}^{\times},\quad u_j\in\mathbb Z
  \quad\Longleftrightarrow\quad u_1=\dots=u_N .
\]
The reverse implication holds because \(A_N\) is centered and \(M_N\) has algebraic entries. For the forward implication we strengthen the bounded-support result of [TRACE-826](physical_native_41_late_clock_gaussian_plateau.md) without a support or coefficient-size restriction. This result gives no time-to-equidistribute estimate and does not address approximate resonances.

## 1. The residue map is injective

The discriminant residue of TRACE-826 §4 on the rank cut \(q\) is determined by the value at \(x=\bar\zeta^q\) of
\[
 R(x)=-16\,x^{56}(x-1)\big/\big[(x^{28}-1)^4(x^4+1)^4\big]
\]
over \(\overline{\mathbb F}_5\). On the nontrivial 41-primary roots both the numerator and denominator are nonzero. We show that \(R\) is injective on that set.

For a proposed collision take \(t\) of maximal order \(41^n\) and \(s=t^q\ne1,t\). Put \(H=41^{n-1}\) and \(\omega=t^H\). The order of 5 modulo 41 is 20 and \(5^{20}\equiv1+7\cdot41\pmod{41^2}\). Prime-power lifting gives order \(20H\) modulo \(41^n\), so over \(\mathbb F_{5^{20}}=\mathbb F_5(\omega)\) the minimal polynomial of \(t\) is \(X^H-\omega\).

Write \(R=A/B\) and let \(P(X,Y)=A(X)B(Y)-A(Y)B(X)\). Both coordinate degrees are at most 128. Group the monomials of \(P\) by \(i+qj\bmod H\). If \(P(t,s)=0\), each residue group vanishes at \((t,s)\) individually by the minimal polynomial. For \(n\ge4\), \(H\ge 68921>2\cdot128^2\). The pairwise exponent differences within the groups lie in a single lattice \(a+qb\equiv0\bmod H\); the determinant of any two such differences is divisible by \(H\) and smaller than \(H\) in absolute value. They span a vector space of rank at most one. Choose a nonzero integral \((u,v)\) perpendicular to it. Then the powers of \(Z\) in \(P(tZ^u,sZ^v)\) agree within each already-vanishing group, making that Laurent polynomial identically zero. Accordingly \(R(tZ^u)=R(sZ^v)\).

Neither exponent can vanish, since otherwise one side is constant and the other is nonconstant. The zero orders of \(R\) at zero and infinity are 56 and 71, respectively. If the exponents have opposite signs, comparison of both orders gives \(56|u|=71|v|\) and \(71|u|=56|v|\), which are incompatible. If the signs agree, the order at zero gives \(u=v\). Substitution by the same nonzero power is injective on rational functions, so \(R(tX)=R(sX)\). The unique order-three pole of \(R\) is at 1: the factor \(x-1\) cancels one factor there, and all other poles are order four because the distinct roots of the two indicated denominator factors are simple and disjoint. The unique order-three poles of \(R(tX)\) and \(R(sX)\) give \(t=s\), a contradiction.

For \(n=1,2,3\) the [standalone replay](../../computations/verification/replay_native_projective_phase_independence.py) checks all \(q=2,\dots,41^n-1\) for each of the two Frobenius orbits of primitive 41st roots. It reduces the coefficients of each residue group modulo the corresponding degree-20 factor of \(\Phi_{41}\) over \(\mathbb F_5\); these factors are irreducible since the order of 5 is 20. A single-term residue group is already nonzero and needs no factor reduction. The counts are \(39,1679,68919\) compared exponents per factor, of which \(39,80,80\), respectively, require checks beyond singleton groups. The replay verifies the factorization and all comparisons with no numerical arithmetic.

## 2. Wall characters distinguish all pairs

The torus transfer, generic-wall pairing, and complex-scale separation are the **existing** inputs in TRACE-826 §§3–5: the true kick has no rationally collinear triples, so a generic wall has disjoint tied scale groups of size two. Use its limiting local discriminant for each such pair and the product-of-transpositions interpretation of loops about the nonzero limiting branchpoints (§5.2). The optional common power map is finite étale over \(\mathbb C^\times\); taking its common pullback does not identify distinct branch locations or change the transposition at any lift of a small local loop.

Within a pair, the branchpoints form two root clouds with the matching of close doublets in TRACE-826 §5.3. Each point has a unique opposite-cloud partner with relative 5-adic distance of valuation \(1+v_5(D_0)>1/4\). Other points of either cloud have relative distance of valuation at most \(1/4\); the normalizing \(D_0\) is common to the wall. The two roots for each phase exponent are distinct and simple. If two pairs had identical branchpoint sets, take a point and its close partner in the first pair. These are also points of the second, and the same closeness requires them to be its close partners. The normalized leading residue of their relative displacement has square \(-R(\bar\zeta^q)\). Squaring removes orientation, so the two distinct rank cuts would give equal \(R\)-values, contrary to §1. This uses equality of algebraic branchpoint locations, not approximate proximity in the complex coordinate.

Let \(G\) be the finite abelian monodromy image of the wall loops on its pair labels. For each pair \(e\), its swap character \(\chi_e\) is nontrivial: a loop about one incident location swaps that pair. Distinct pairs have distinct characters, because equality on every loop would identify their branchpoint sets. The characters need not be independent as generators of the character group, and \(G\) need not contain an isolated single transposition.

## 3. Character projection and reversal

By TRACE-826 §5.2, the literal nonzero algebraic coupling transfers the proposed multiplicative equation to the secular branches on the phase torus with the same algebraic constant. Continue this equation to a wall chamber. For all \(g\in G\) the equation with exponent vector \(g u\) has the same right side. Multiply these identities with exponents \(\chi_e(g)\). The constant factors cancel because \(\sum_g\chi_e(g)=0\). Orthogonality of nontrivial distinct characters gives, for \(e=\{a,b\}\),
\[
 \sum_{g\in G}\chi_e(g)g u
    =\frac{|G|}{2}(u_a-u_b)(e_a-e_b).
\]
Indeed pair sums and unpaired coordinates are trivial-character directions, and the antisymmetric line of each other pair carries its distinct character. Thus if \(u_a\ne u_b\), a nonzero power of the branch ratio is identically 1; distinct toric orders in either adjacent generic chamber exclude this. The equality is obtained for every tied pair.

Follow the generic path to the opposite chamber in TRACE-826 §5.4. The coefficients in rank order do not change at a swap of equal coefficients. Each adjacent cut exchanges at least once, since its top set changes to the reversed top set. Hence consecutive coefficients are all equal. This completes the proof.

## 4. Consequences and limits

The Weyl character criterion implies that at every fixed \(N\) the integer powers of the ratios \((\lambda_1/\lambda_N,\dots,\lambda_{N-1}/\lambda_N)\) have the full projective Haar Cesàro law. Thus global-phase-invariant continuous late averages are exactly independent-phase averages at finite \(N\). No rate follows.

For \(W=\operatorname{Ad}_{U_N\otimes U_N}\), a phase is algebraic iff its signed charge vector vanishes; that phase is 1. The rank of the stationary projector is exactly \(N+4\binom{N}{2}=2N^2-N\), with no exceptional unpaired quartet. The exact ordered single-gap multiplet for labels \(a\ne b\) has multiplicity \(4(N-2)+2+2=4N-4\), counting the common spectator and the two cases where it equals an endpoint. Different signed charges never have an identical ratio, but approximate charges and cancellation in the literal Heisenberg window remain unconstrained.
