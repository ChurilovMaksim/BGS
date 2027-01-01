# A Heisenberg-scale weighted Stinespring router for arbitrary matrix multiplicity algebras, with dominant-source elimination of bad physical blocks

**Conditional exact-algebra inverse; no endogenous rounding asserted.** Given the SAME selected hard/soft native Lie covariance on an exact full globally traceless unital star algebra, not a flat projection and not a separately postulated approximate compact model, its genuine winding Hellinger cost forces physical block routing at a quantitative rate. The new dominant-source estimate improves the subpower discarded mass of the companion intrinsic-gap theorem to the full Heisenberg-scale cost. It then yields a single dominant tensor factor pair and exceptional dimension N^o(1), so the arbitrary-coprime amplified Bott test excludes every such exact-algebra candidate of polynomial rank between N^epsilon and N^(2-epsilon). The mathematical missing step is the exact or sufficiently quantitative algebra support identification of the actual tangent packet. In particular this source does not prove that the paired native survivor is impossible.

## 1. Data and exact scope

Use ordinary Frobenius norm F for internal matrices, normalized physical norm ||X||_{2,N}=||X||_F/sqrt(N), and normalized trace tr_N. Let

    H=direct_sum_j(C^{a_j} tensor C^{b_j}), n_j=a_j b_j,
    A=direct_sum_j(M_{a_j} tensor I_{b_j}), sum_j n_j=N,
    A'=direct_sum_j(I_{a_j} tensor M_{b_j}).

Assume the real support V of the selected covariance is EXACTLY Herm_0(A), with its single global identity removed; d=dim V=sum_j a_j²-1. Let Q be its trace-one soft covariance, Q_h its hard covariance. Assume, for fixed epsilon>0, ζ>0,

    N^epsilon <= d <= N^{2-ζ},   w=(log N)^.9,

and the covariance hypotheses of the companion
`../native_covariance/general_intrinsic_multiplicity_algebra_good_block_gap_bootstrap.md`
SHA256 `e5861338421f84376496e5a617db5b496ab545d7fea0125a17e61a3f6a5771d7` §§1–2. In particular:
- physical soft sqrt-moment closeness ||sqrt(S)-I||_{2,N}² <= N^-1+o(1), S=E_Q X²;
- hard lower eigenvalue e^-w/d, hard S_h upper e^o(w);
- soft upper eigenvalue e^(2w)/d and a core E⊂V with omitted rank m<=d e^(-(B-1-o(1))w), and soft lower e^(-C_B w)/d on E, for a sufficiently large B>60.

The exact same soft covariance has genuine normalized winding Hellinger cost

    h = E_{U~ν} ||Ad_U sqrt(Q) Ad_U* - sqrt(Q)||_F²
      <= N^-1+o(1).                                      (1)

Here ν is a symmetric actual word law with subpower-positive weights on (i) the broad raw winding square (with the genuine inflation of TRACE2135); (ii) an actual one-copy design or one-copy gap branch sufficient for the arbitrarily accurate refinement in §5; (iii) the actual fixed trace anchor and averaged amplified anchor band in §6. The original source may take all weights fixed positive. Nothing depends on having a spectral gap on the full higher tensor representation. The fixed matrix support A stays unchanged for ALL these actual words at this base. For conditional finite inequalities below no winding assumption at all is needed.

The companion theorem gives good central blocks G, bad fraction p_b superpolylog-small, and κ=e^-O_B(w)=N^-o(1) such that, for every j,j'∈G and rectangular internal matrix Y,

    E_Q ||X_j Y-Y X_{j'}||_F²
       >= κ ||Y-1_{j=j'} tr_{a_j}(Y) I||_F².              (2)

Here actual Hermitian draw X|_j=X_j⊗I_{b_j}; when j=j' the scalar subtraction is defined, and when j≠j' the right-hand side is ||Y||_F². This is the companion physical gap applied to individual spectator matrix units. Its good blocks are those with the spectrum of S_j in [1/2,2] and local missing-core trace m_j<=e^-40w a_j². These conditions will be used to eliminate the initial discarded rank.

The hard/soft assumptions and hence (2) are conditional on this exact support. They are NOT statements that arbitrary approximate Lie spaces must resemble a star algebra. The finite router §§2–4 needs only (2) for the stated subset and is separately valid for any Hermitian covariance supported in A.

## 2. Weighted Kraus leakage: exact identities, including bad-source mass

Fix any physical U∈U(N). Write its block U_ij in spectator slices U_ij^{αβ} of size a_i×a_j. Set K_{ij,s}=b_i^(-1/2) U_ij^{αβ}, with combined s=(α,β), target spectator α and source spectator β. The trace-preserving conditional expectation onto A gives internal output

    T_i(X)=sum_{j,s} K_{ij,s} X_j K_{ij,s}*.

From unitarity, row and weighted column completeness are exactly

    sum_{j,s} K_{ij,s} K_{ij,s}* = I_{a_i},
    sum_{i,s} b_i K_{ij,s}* K_{ij,s}=b_j I_{a_j}.          (3)

Define L_U=E_Q ||(I-E_A) U X U*||_{2,N}². Since E_A is orthogonal in HS, weighted variance expansion and (3) give

    L_U = (1/N) sum_{i,j,s} b_i E_Q ||K_{ij,s} X_j -
                             T_i(X) K_{ij,s}||_F².       (4)

Indeed the first squared summand integrates to tr_N X², the last to tr_N T(X)², and the cross term is minus twice the latter trace. For any two Kraus matrices K=K_{ij,s}, K'=K_{ij',s'} with the same target i, put E_K=K X_j-T_i K. Hermiticity is important:

    X_j K* K' -K* K' X_{j'} = E_K* K' - K* E_{K'}.

The sum over ALL source pairs of the squared Frobenius norm is at most 4 times the sum over K of ||E_K||_F², by squared triangle and row completeness. Multiplication by b_i/N and summation gives the uniform bound

    (1/N)sum_{i,j,j',s,s'} b_i E_Q
        ||X_j K* K' -K* K' X_{j'}||_F² <= 4 L_U.          (5)

The same bound holds on any subset of these nonnegative terms.

Let m_{ij}=||U_ij||_F², with respective row and column sums n_i,n_j. Let π_{ij} be the reduced purity of the normalized reshuffled vector U_ij/sqrt(m_{ij}), grouping its internal a_i a_j versus spectator b_i b_j indices, and set π=0 for m=0. Thus the squared Gram Frobenius norm of the Kraus family for this cell is m_{ij}² π_{ij}/b_i².

Apply (2) in (5) for good source pairs only. Their total weighted scalar-subtracted Gram sum is <=4L_U/κ. For all sources, the complete weighted scalar-subtracted Gram sum is exactly

    D_U = 1 - (1/N) sum_{ij} m_{ij}² π_{ij}/(a_j b_i).     (6)

Indeed for each fixed target i the total ||K* K'||_F² sum equals Tr(I_{a_i}²)=a_i by (3). Scalar terms arise only from the same source j and their sum within cell is sum_{s,s'} |Tr K_s* K_s'|²/a_j, giving (6). Every scalar-subtracted summand is nonnegative.

The total missed contribution from bad j or bad j' is <=2p_b, **not** 2p_b/κ. To see it, omit the scalar subtractions to upper bound those terms. For fixed K with bad source j, summing over all K' in its target gives ||K||_F² by row completeness. Weighted column completeness then gives sum_{i,s} b_i||K_{ij,s}||_F²=b_j a_j=n_j. Charge each incidence of a bad source once on either side. Consequently

    0 <= D_U <= 4L_U/κ + 2p_b.                            (7)

This uses neither identical internal dimensions nor identical multiplicities; both weights in (3) are essential.

## 3. Bidirectional Gini collision and actual central dominance

Define for each nonzero cell

    z_1 = m_{ij} π_{ij}/(a_j b_i),
    z_2 = m_{ij} π_{ij}/(a_i b_j).

Both are <=1. For z_1, the positive Gram matrix of this cell's Kraus family has largest eigenvalue <=a_j: for any unit vector of coefficients, the corresponding linear combination of K_s has op norm <=1 by row completeness (Cauchy on its action adjoint on an arbitrary vector), and rank <=a_j. The sum of squared Gram eigenvalues is at most a_j times their sum m_{ij}/b_i. This proves the claimed bound; use U* for z_2. The purity π for U* is unchanged after exchanging i,j because the reshuffled vector changes by conjugation and factorwise index permutation.

Put e=max(1-z_1,1-z_2). Then

    m>=mπ >= (1-e)max(a_j b_i,a_i b_j)
             >=(1-e)sqrt(n_i n_j).

Since m<=min(n_i,n_j), it follows that both m/n_i and m/n_j are >=(1-e)². Hence the conditional mean of their two deficits is <=2e <=2((1-z_1)+(1-z_2)). Summing over cells with weights m/N and using (6) for U and U* gives

    g_U := 1 -(1/(2N))sum_{ij} m_{ij}²(1/n_i+1/n_j)
         <= 2(D_U+D_{U*}).                              (8)

This is exactly the bidirectional collision deficit in TRACE2135, `mathematics/fixed-map/native_ragged_bidirectional_block_collision.md`; its positive lower bound for substantial central partitions is on the raw inflated actual law, not on all arbitrary unitaries.

Equation (1) controls the weighted leakage since sqrt(Q) has range V⊂A:

    L_U = ||(I-P_A) Ad_U sqrt(Q)||_F²
         <= ||Ad_U sqrt(Q) Ad_U* - sqrt(Q)||_F².           (9)

Together with symmetry of ν, (7),(8) give E_ν g <= O(h/κ+p_b), superpolylog small. Restrict to the actual inflated broad square branch (weight fixed or subpower with reciprocal polylog bound when using this step; alternatively require p_b times its reciprocal superpolylog small). TRACE2135 then implies the maximum central atom tends to 1. In fact for each fixed ε'>0, a maximum <=1−ε' along infinitely many N would violate its lower bound c_{ε'}(log N)^-P. For all sufficiently large N there is a dominant block 0 with n_0/N>3/4. The central dominance inference has not yet used any small power bound on p_b.

## 4. Dominant block automatically good; all bad blocks have strictly smaller internal size

Use the actual companion conditions of §1, and its Casimir upper consequence

    a_i/b_i <= e^(3w)d/N,

valid even on bad blocks. (The globally traceless dominant scalar exception is impossible by the physical sqrt-moment bound, as in the companion §2.) As a_i<=sqrt(d+1)<=N^{1-ζ/2+o(1)}, the physical multiplicity b_0>=N^{ζ/2-o(1)}; an S_0 eigenvalue outside [1/2,2] would repeat b_0 times, contradicting the total bad eigenvalue multiplicity N^o(1) from the soft sqrt-moment bound. Thus S_0 is good. The companion soft upper covariance estimate then gives a_0/b_0>=e^-3w d/N and hence

    a_0² = n_0(a_0/b_0) >= (3/4)e^-3w d.                 (10)

The local missing-core mass m_0 <= m <=d exp(-(B-1-o(1))w) is therefore <= e^-40w a_0² for sufficiently large N. Block 0 belongs to G.

In fact every bad block i satisfies a_i<a_0/2. If a_i>=a_0/2, (10) again shows m_i<=e^-40w a_i². And the hard ratio bound gives

    b_i >= a_i N e^-3w/d
         >= c N e^(-4.5w)/sqrt(d)
         >= N^{ζ/2-o(1)}.

This forbids an S_i bad eigenvalue exactly as for block 0. Both good-block conditions hold, proving the contrapositive. This uses full global traceless A and the specified good-block construction; no general arbitrary "good set" could justify this conclusion.

## 5. Dominant-source repair achieves physical codimension N^o(1)

There is now a sharp bad-mass bound using ONLY the intrinsic same-source gap of block 0, not any gap on a bad block or target. Fix target i, and retain in (5) only Kraus pairs from source 0. Let M_i=sum_s K_{i0,s} K_{i0,s}*. Their ordinary squared Gram sum of products is Tr M_i² >= (m_{i0}/b_i)²/a_i by Cauchy. Their scalar-subtraction sum is m_{i0}² π_{i0}/(a_0 b_i²) <= (m_{i0}/b_i)²/a_0. Thus for bad i, using a_i<a_0/2, their weighted scalar-subtracted Gram sum is at least

    (b_i/N) (m_{i0}/b_i)² (1/a_i -1/a_0)
      >= m_{i0}²/(2N n_i).

Apply (2) for j=j'=0 in (5), and sum only over bad targets. For EVERY U,

    sum_{i bad} m_{i0}²/(N n_i) <= 8 L_U/κ.              (11)

This is the dominant-source estimate. Note that bad blocks appear here only as TARGETS. One cannot obtain it by applying the intrinsic gap to them.

To turn (11) into bad physical mass, use a high-precision one-copy design, call its actual word law ν_D. Its cost still obeys E_D L_U<=N^-1+o. If an actual high-precision design is a branch of ν with fixed/subpower-positive mass this follows directly from (9). Otherwise take O(log N) independent words from the genuine one-copy contraction branch to improve its fixed spectral gap to HS channel error N^-10; normalized HS contraction implies op error <=sqrt(N) N^-10 on matrix projections as well. Conjugation of sqrt(Q) is unitary on operator-space matrices, so l-step squared Hellinger mean is at most l² times the original branch squared mean by telescoping and Cauchy. Thus the Heisenberg power survives O(log N) steps. This construction is of actual words at the given base and requires no higher-design assumption.

For every block i and m_{i0}=Tr(P_i U P_0 U*) the design gives E_D m_{i0}=(p_0+o(1))n_i, uniformly, p_0=n_0/N>3/4. Jensen in (11) then proves

    p_b = (1/N)sum_{i bad}n_i <= C E_D L_U/κ
        <= N^-1+o(1).                                  (12)

Crucially there is no subpower additive error on the right. The formerly discarded physical bad-block rank is only N^o(1).

Equations (7),(9) now yield E_ν D_U<=N^-1+o and E_D D_U<=N^-1+o, the latter also for the inverse design word law (same squared Hellinger mean; or take a symmetric design). By (8) both Gini means obey this bound. Let k=N−n_0. On any central edge crossing between 0 and its complement, m/n_0<=k/n_0<1/3, and its contribution to g is at least m/(3N). But the precise design has mean crossing mass 2N p_0(1-p_0)+o(k), using the same uniform relative accuracy on the complement; when k=0 no argument needed. Therefore

    k/N <= C E_D g_U <= N^-1+o(1),  i.e. k<=N^o(1).     (13)

On block 00, m_00>=2n_0−N. Equation (6) with nonnegative cell deficits from §3 gives

    D_U >= (m_00/N)(1-(m_00/n_0)π_00) >= c(1-π_00).

Keep the leading Schmidt product in U_00, zero elsewhere. Its best approximant F has normalized HS squared error <=1-(m_00/N)π_00 because the largest squared Schmidt coefficient is >=purity. The polar unitary completion of the dominant product F_00 can be chosen as a tensor product (polar complete each square factor separately) and extend by a unitary on the exceptional space. It is a nearest full unitary to F in Frobenius distance, hence its distance from U is at most twice ||U−F||_{2,N}. Combining (13) with the D_U estimate proves, for the fixed physical group,

    E_ν dist_{2,N}²(U, (U(a_0) tensor U(b_0)) direct_sum U(k))
        <= N^-1+o(1).                                  (14)

Dominant internal dimension a_0 is polynomial by (10) and d>=N^epsilon; multiplicity b_0>=N^{ζ/2-o(1)}. No assumption of exact prime-power tensor dimensions or of exact invariance of the good subspace was used.

## 6. Actual exclusion by native primitive amplified Bott arithmetic

Use the genuine BGS trace anchor A=H_{e_2}, and B_m=H_{m e_1}, m uniform over integer [N^β,2N^β], with fixed (or subpower-positive) law weights. Choose a sufficiently small fixed β>0 so min(a_0,b_0)>=N^{2β}; one may also impose β<.01 and the native Wilson exponent restriction. By (14) the fixed anchor and at least three quarters of this band admit product-plus-exceptional approximants with normalized HS error <=N^{-1/2+β/50} for large N. By (13), k<=N^{β/30}. The actual commutator is at op distance O(m N^{-1+.0001}) from I and has true Bott index ±m, and the fixed anchor has uniformly nonzero normalized trace. These are native all-base hypotheses, not consequences of the abstract router.

Exactly the arbitrary-coprime native amplified Bott test of the recovered primary source
`../relay_reconcile/record/checkpoints/hilbert-20270101/turn-0505/geometry/native_survivor_tangent_excludes_all_associative_plateaux.md` §4
applies. Briefly, rank repair changes the global Bott index by O(Nδ²), where δ=N^{-1/2+β/50}, and the exceptional block contributes O(k). Local trace phases of the dominant product commutator are near one by the nonzero local traces of the fixed anchor; its two local integer Bott sums u,v satisfy |u|<=C a_0 δ, |v|<=C b_0 δ. Accounting for the O(δ²) branch-crossing fraction gives

    |±m - b_0 u - a_0 v| <= C(k+Nδ²).

The constants absorb the smaller genuine commutator op distance. If u or v is zero, the allowed combination is either zero or at least N^{2β} in modulus; neither can approximate m~N^β. The number of pairs with both u,v nonzero is at most C a_0 b_0 δ²<=N^{β/15} for large N. Each approximates at most N^{β/15} integers of the band. Only O(N^{2β/15})=o(N^β) successful m are possible, contradicting the preceding proportion.

Thus on the actual native tower, **no exact globally traceless unital multiplicity algebra of the prescribed dimension window can support the SAME genuine selected hard/soft near-Heisenberg covariance packet**. This handles arbitrary ragged centers, unequal multiplicities, balanced factors, exceptional summands and noncoprime or coprime dimensions. The companion intrinsic-gap proof also treats some smaller internal traceless spaces, but we assert here only exact full globally traceless support, to avoid correlated scalar-center exceptions in the good-block construction.

### Relation to existing results and limits

The older unweighted algebra plateau source turn-0505 already excludes near-associative spectral plates by a special coarea bootstrap across nested ranks (and TRACE2135 gives a direct unavoidable physical entropy floor). It does not give the present finite weighted inverse for a single non-flat covariance with a gap only on a good physical subset. Here (4)–(8) explicitly route arbitrary multiplicities, (11) improves the bad-mass loss to the genuine Heisenberg rate, and (14) needs no a priori whole-support minimum soft eigenvalue or extra nested plateau selection. The new argument also generalizes the exact-factor weighted normalizer technique to arbitrary multiplicity algebras; the companion e5861338 provides the intrinsic gap using genuine marginal isotropy and soft core.

Neither the finite router nor native contradiction proves that the actual near-invariant Hermitian Lie covariance has exact multiplicity-algebra support. Generic HS stability cannot simply be presumed. It also does not exclude arbitrary genuinely nonassociative, exceptional irreducible simple Lie spaces or other nonalgebraic operator systems; for them the support or intrinsic gap has not been identified. No genuine paired rank bound, native Half, J₂, or full Sine₂ closure is claimed.
