# Actual closed translated-kick Weyl gauge bridge: full complex Gaussian and phase-robust independent segments

**Companion to BGS-TRACE-1968.** Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Extension of the native closed-gauge bridge.** We upgrade its radial Gaussian law to the genuine centered circular complex Gaussian law of the *actual* chronological translated-kick product, after the exact correlated Weyl scalar phase has been removed. No approximation or independence for that scalar is assumed. The mechanism is more general: a balanced design supplies phase-robust matrix-coefficient contraction in every fixed nonzero central-charge representation; conditional independence of successive arithmetic bridge segments amplifies this merely polynomial single-segment bound to a vanishing full trace bound. This is an actual auxiliary bridge ensemble, not the zero-gauge deterministic U_N^d.

## 1. Balanced coefficient control is robust under an arbitrary scalar phase

Use R_{p,q}(X)=X^⊗p⊗bar X^⊗q for fixed p,q≥0, p≠q, on \(\mathscr H=(\mathbb C^N)^{\otimes p}\otimes(\overline{\mathbb C^N})^{\otimes q}\). Assume N>|p−q| and write r=p+q. Every irreducible unitary constituent of this representation of U(N) has dimension at least N. Here is an elementary torus argument without a classification or dimension formula. The diagonal unitary subgroup has simultaneous orthogonal weight spaces with integer weight vectors n∈Z^N (explicitly tensor weights), and every such vector has total charge Σ_i n_i=p−q. Any nonzero irreducible invariant subspace has at least one nonzero weight space by diagonalizing the compact commuting torus action. Its weight is not a constant integer vector, because its sum is a nonzero integer of absolute value <N. Permutation matrices in U(N) preserve the subspace and permute the weight coordinates, producing mutually orthogonal nonzero spaces of all permuted weights. For any one value of the nonconstant vector, its multiplicity k is between 1 and N−1, giving at least binom(N,k)≥N different permuted vectors. (This elementary binomial inequality follows by symmetry and monotonicity up to N/2.) This proves the claimed dimension bound, including multiplicities of irreducible constituents.

Let X be any random unitary such that the balanced moment operator of order r differs from Haar by at most ε in operator norm:
\[
        \|\mathbb E R_{r,r}(X)-\Pi_{r,r}\|_{op}\le\varepsilon .\tag{1}
\]
For any unit vectors u,v in \(\mathscr H\) and any unit-modulus random scalar ζ (possibly depending arbitrarily on X and additional variables), we claim
\[
       |\mathbb E[\zeta\langle v,R_{p,q}(X)u\rangle]|\le\sqrt{N^{-1}+\varepsilon} .\tag{2}
\]
Indeed Haar Schur orthogonality bounds the Haar expectation of the squared modulus of this coefficient by 1/N. For explicit multiplicity handling write the representation as the orthogonal sum over inequivalent irreducibles H_α⊗C^{m_α}; write the vector components u_α,v_α as arrays U_α,V_α of dimensions dim H_α by m_α. The Haar coefficient square integrates to Σ_α ||U_α V_α*||_{HS}²/dim H_α by irreducible matrix-coefficient orthogonality and cancellation between inequivalent irreducibles. Using ||U_α V_α*||_{HS}≤||u_α|| ||v_α|| and the above dimension lower gives at most N^{-1}Σ_α||u_α||²||v_α||²≤1/N. Schur orthogonality here also follows directly by averaging rank-one operators between irreducible spaces: the average intertwines, so is zero between inequivalent spaces, and in an irreducible space is scalar with its trace divided by the dimension. The averaged operator is therefore explicitly the stated one, without an unproved orthogonality assertion.

The square coefficient of X is a matrix coefficient between unit tensor squares of R_{p,q}(X)⊗overline{R_{p,q}(X)}, which is exactly R_{r,r}(X) after fixed permutation of tensor legs. Therefore (1) bounds its expectation by 1/N+ε. Scalar Cauchy–Schwarz (or Jensen) proves (2), and taking supremum over u,v yields
\[
          \boxed{\|\mathbb E[\zeta R_{p,q}(X)]\|_{op}\le\sqrt{N^{-1}+\varepsilon}.}\tag{3}
\]
No approximate Haar result for the unbalanced representation was needed. This bound is valid even if ζ depends on the entire randomness of this one experiment. It is an operator bound, not a trace-law conclusion for a single arbitrary global scalar rephasing.

## 2. Arbitrary endpoints: phase-robust contraction of each arithmetic bridge segment

Keep the literal odd-dimensional native map and closed arithmetic bridge of [native closed weyl gauge translated kick bridge](https://github.com/ChurilovMaksim/BGS/blob/main/mathematics/fixed-map/native_closed_weyl_gauge_translated_kick_bridge.md) (TRACE1967; archived source SHA-256 8b2d79b1…). Consider any segment of length l≥2 whose initial and final gauge positions A,B are prescribed, not necessarily zero. The segment marks b are uniform on the fiber of the surjective two-coordinate endpoint map \(\sum_{t=0}^{l-1} C^{l-1-t}v_0 b_t=B-C^l A\), since its last two columns form a modular basis at odd N. Its actual original marked product Y_{A,B} is the experiment of TRACE1939 with exactly two scalar congruence constraints. The balanced moment operator of order r therefore obeys
\[
 \|\mathbb E[R_{r,r}(Y_{A,B})\mid A,B]-\Pi_{r,r}\|\le
           C_r N^2\exp[-c_r\lfloor(l-1)/2\rfloor/(\log N)^2].\tag{4}
\]
This is the operator norm bound (no rank factor). It is uniform over all endpoints, over composite odd N and the location of the segment, since the base map is fixed. The exact segment telescope of the closed-gauge theorem (valid also with arbitrary initial gauge, before imposing total closure) is
\[
              \widetilde Y_{A,B}=\Gamma_{A,B}^{-1} W_B^*Y_{A,B}W_A .\tag{5}
\]
The scalar is the product of the exact Weyl cocycle phases along this segment. Balanced moment operators ignore that scalar. Multiplication by the deterministic endpoint unitaries W_B^*,W_A preserves the Haar balanced projector: it is fixed by all R_{r,r}(W), on either side. Thus (4) also holds for the actual translated segment \(\widetilde Y_{A,B}\), with the same error. It would also hold for the endpoint-conjugated original product even before the random phase stripping.

Fix p≠q and r=p+q. Choose A_r>0 large enough and \(L_N=\lceil A_r(\log N)^3\rceil\), such that (4) is at most 1/N whenever l≥L_N, for all sufficiently large N. Applying (3), conditionally on arbitrary fixed endpoints, gives
\[
 \boxed{\ \|\mathbb E[\zeta_{A,B} R_{p,q}(\widetilde Y_{A,B})\mid A,B]\|_{op}
                         \le\sqrt{2/N}\quad(l\ge L_N)\ ,}\tag{6}
\]
where ζ_{A,B} is any unit-modulus measurable function of this segment's bridge and fixed endpoints. In particular it allows the exact physical segment with ζ=1, or any choice of cocycle phase to keep or strip. There is no assumption of independence between its scalar and its matrix. For shorter segments use the trivial norm bound one.

## 3. Closed bridge with original sparse anchors: full complex law

Start with the exact native bridge from 0 to 0 at time d and arbitrary deterministic prescribed gauge anchors at \(0=t_0<t_1<\dots<t_k=d\), all original interval lengths ≥2. Assume \(d/(\log N)^3\to\infty\) and \(k=o(d/(\log N)^3)\), as in the radial theorem. Within each original interval of length l partition into floor(l/L_N) disjoint consecutive segments of length L_N and a final remainder of length less than L_N (omit zero remainders). All newly imposed boundary gauge positions are random when not already anchored. Condition on their complete realized list in addition to the original anchors. Original path law is a Markov bridge; as proved in the closed-gauge theorem, conditional on any admissible boundary list, the segment bridges on disjoint time intervals are independent, with their prescribed endpoints. If a remainder has length one, its transition is either compatible or absent; we condition only on realized boundary lists, and use only its trivial norm bound. The segments of length L_N all have surjective endpoint maps regardless of the endpoints; no hidden conditional-probability penalty for this refinement is paid, since the final result will be averaged over the refined endpoints and the bound is uniform for each list.

Let M be the number of segments of length L_N. Then
\[
                 M=\sum_{j=1}^k\left\lfloor\frac{t_j-t_{j-1}}{L_N}\right\rfloor\ge d/L_N-k\to\infty .\tag{7}
\]
For each admissible refined list, the expectation of the representation of the chronological product is the ordered product of the segment expectations, by (conditional) independence and exact multiplicativity of R_{p,q}. The same holds if each segment is given a scalar unit rephasing depending on that segment path and the refined endpoint list only, since after conditioning those weights still belong to separate independent intervals. In particular the *physical translated product* uses the actual local segment telescope, with no extra phases needed. The uniform bound (6) on all long segments and norm-one remainder bounds yield the full conditional and unconditional estimates
\[
 \begin{split}
 \|\mathbb E R_{p,q}(\widetilde Y_a)\mid\text{original anchors}\|_{op}
 &\le (2/N)^{M/2},\\
 \left|\mathbb E\left[(\operatorname{Tr}\widetilde Y_a)^p
                  \overline{(\operatorname{Tr}\widetilde Y_a)}^q\mid\text{original anchors}\right]\right|
 &\le N^{p+q}(2/N)^{M/2}=o(1),\qquad p\ne q. \tag{8}
 \end{split}
\]
Use conditional expectation and the norm triangle on the endpoint list, then the exact representation trace identity and dimension N^{p+q}. Because M→∞ this beats every fixed power of N along each allowed sequence, uniformly over actual original anchor values and schedules (for quantitative error retain M or its lower in (7)). The exponent A_r depends only on fixed p,q; no simultaneously-growing-order claim. The case p=q=r has the exact previous trace intensity moments r!+o(1) from the balanced design of the overall bridge, because Weyl scalar stripping preserves each realization's modulus. Segment scalar rephasing also leaves that modulus fixed.

Hence all fixed mixed complex moments of the *ungauged translated-kick chronology* converge to \(\mathbf1_{p=q}p!\), for every exact closed native arithmetic bridge with the indicated sparse deterministic anchors. Tightness follows from the second moment and UI of each fixed polynomial from higher even radial moments. Any weak subsequential limit has exactly the standard centered circular Gaussian mixed moments, hence all real projection moments of that Gaussian. For completeness, Gaussian even moments give an everywhere convergent absolute exponential series for each real projection via Cauchy, and determine its characteristic function by the power series, so every real projection has the Gaussian law; this identifies the two-dimensional limit by the characteristic function. Therefore the full complex trace converges weakly to the standard circular complex Gaussian, not just its radius, with the same uniform interpretation as TRACE1939 along arbitrary allowed sequences of anchor experiments.

This also proves a robust more general statement for concatenations of independent conditional balanced-design segments (up to arbitrary scalar phases separable by segments), with the same dimension-based suppression, independently of gauge coordinates. It does not show robustness under *one arbitrary scalar depending on all segments together*, since that would invalidate the product factorization; indeed rephasing the final nonzero trace to a nonnegative real number preserves the balanced radial law and destroys circularity. Nor is the closed bridge's deterministic zero path captured: it has tiny conditional probability and full sparse-anchor ensemble law still cannot imply the unmarked pin, as the exact tube exclusion of the preceding bridge theorem demonstrates. No BGS/Sine₂ claim.

**Dependencies.** Actual TRACE1939 balanced affine-conditioned operator-norm bound, prior all-order Haar projector identification, reviewed carry native closed Weyl gauge telescope/Markov bridge theorem (archival source SHA-256 8b2d79b1c44deff6097d8232d9febc18a2e52c7a7660236a67f9559b8a1d0fe8). The fixed nonzero-charge irreducible dimension bound, phase-robust coefficient estimate, intermediate refined-anchor product conditioning and full mixed law are proved here. Numerical and Lean controls cover narrow finite representation-weight and conditioning inequalities only, not the prior native analytic design or BGS.
