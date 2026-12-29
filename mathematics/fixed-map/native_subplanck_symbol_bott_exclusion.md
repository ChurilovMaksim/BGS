# Actual topological exclusion of every sub-Planck pseudodifferential symbol class for nonzero-index near-commutants

**Theorem.** Retain the literal native odd-dimensional quantum map U_N, its ordinary integer-lift Weyl quantization Op_N, actual coherent grid packets G_z and classical area-preserving Egorov map F. For any fixed 0<=delta<1/2, let R_N=max(1,N^delta) (any smaller scale with R_N<=C N^delta is also allowed). Suppose Q_N are unitary and ||[Q_N,U_N]||_op→0, and suppose there are smooth complex symbols a_N with
    ||partial^alpha a_N||_infty <= C_alpha R_N^|alpha|
for every fixed multiindex alpha, constants independent of N, and
    ||Q_N-Op_N(a_N)||_op→0.
Then the principal-log integer Bott(Q_N,U_N) is zero for all sufficiently large N. Equivalently, on any subsequence with nonzero near-commutator index there is no such approximating family in any fixed sub-Planck symbol class S_delta. In particular this excludes every such symbol approximation to the actual unconditional ordered spectral shift of any fixed nonzero integer p (its eventual index is p, as in the independent native_order_shift_bott_qualitative_egorov_obstruction.md). This is substantially stronger than fixed-symbol approximation or low-Weyl coefficient disappearance: the allowable symbols themselves can vary with N and have derivatives growing at any fixed scale N^delta strictly below sqrt(N). It is **not** an exclusion of arbitrary rough nonzero-index near-commutants; the actual ordered shifts exist independently of local spectral statistics.

## 1. Finite coherent frame calculus and all sub-Planck symbol norms

Use the exact finite coherent frame resolution (TRACE2249 and its preceding coherent theorem). The grid X_N has N² centers and
    A_N(b)=N^-1 sum_{z in X_N} b(z) |G_z><G_z|
is a unital completely positive frame quantization, also for complex b. To avoid confusion, A_N(b) here is a frame map, not the fixed Hamiltonian generator. Let V be the isometry (Vv)_z=N^-1/2 <G_z,v>, let P=VV*, and let M_b multiply by sampled b. Thus A_N(b)=V* M_b V, and
    ||A_N(b)||_op <= ||b||_infty.
The exact Gaussian deck estimate in TRACE2249 (5) gives
    |<G_z,G_w>| <= C exp(-c N dist(z,w)^2).
For the projection P its entries therefore obey |P_zw|<=C N^-1 exp(-c N dist(z,w)^2). The absolute row and column sums of [P,M_b] are at most
    C Lip(b) N^-1 sum_w dist(z,w) exp(-c N dist(z,w)^2)
    <= C Lip(b)/sqrt(N).
The last estimate follows by centered grid representatives w-z=k/N and the two-dimensional Gaussian lattice sum sum_{k in Z²} |k| exp(-c |k|²/N)<=C N^1.5. By the Schur test this gives ||[P,M_b]||_op<=C Lip(b)/sqrt(N), with no dependence on the constant part of b. Hence for all smooth complex b,c,
    ||A_N(bc)-A_N(b)A_N(c)||_op
       = ||V* M_b (I-P) M_c V||_op
       <= C Lip(b)Lip(c)/N.                                      (1)
Indeed the two factors between P and its complement are bounded by the two commutator norms. Exact frame normalization and the same Gaussian sum (with the overlap square) give
    |<G_z,A_N(b)G_z>-b(z)| <= C Lip(b)/sqrt(N).
Taking the closest grid point to a maximum of |b| yields
    ||b||_infty <= ||A_N(b)||_op+C Lip(b)/sqrt(N)+C Lip(b)/N.       (2)
In particular this is a genuine operator-to-symbol extraction, not a purported universal Weyl operator sup-norm inequality.

We now establish the required uniform anti-Wick/Weyl equivalence for all fixed delta<1/2, including symbols with a potentially growing constant term later used for a real phase lift. Write homogeneous Fourier moments M_s(b)=sum_{k!=0}|k|^s |bhat(k)| for s>=0. For a symbol family with the stated derivative bounds,
    M_s(b)<=C_s R_N^{s+1}.                                        (3)
For proof apply Cauchy--Schwarz to the sum after multiplying Fourier coefficients by (1+|k|/R_N)^l with any fixed integer l>s+1. The weighted coefficient square sum is uniformly bounded by the derivative L² estimates through l; the sum of |k|^{2s}(1+|k|/R_N)^(-2l) over the two-dimensional lattice is O(R_N^{2s+2}). Formula (3) also holds for s>=1 if ||b||_infty=O(R_N) and only the positive derivative orders satisfy the same bound: apply it with order s-1 to R_N^-1 partial_i b for i=1,2. In that case M_0(b) and the constant coefficient have at most polynomial growth (for instance M_0(b)<=M_1(b)). These observations will remove any dependence on the possibly O(R_N) amplitude of the lift itself from the crucial positive-order seminorms.

Let t_N=1/(8pi N), so the explicit Gaussian convolution in TRACE2249 (2) is e^{t_N Delta}, with Fourier multiplier e^{-pi |k|²/(2N)}. For a fixed integer l>=0, set
    b^{(l)}=sum_{j=0}^l (-t_N Delta)^j b/j!.
For any such family b (including a growing constant with the positive derivative bounds), ||b^{(l)}-b||_infty<=C_l R_N²/N since each j>=1 term is bounded by C_j (R_N²/N)^j. The family b^{(l)} has the same derivative estimates as b, and at most polynomially growing zeroth Fourier norm. TRACE2249 (2), including all high-label alias tails, gives
    ||A_N(b^{(l)})-Op_N(e^{t_N Delta}b^{(l)})||_op
     <= C e^{-cN}(M_0(b^{(l)})+|bhat(0)|)
         + C_K N^{-K} M_K(b^{(l)}) = o(1)                        (4)
for a sufficiently large fixed K>=1, using (3). For x>=0 the scalar error
    |1-e^{-x} sum_{j=0}^l x^j/j!| <= x^{l+1}/(l+1)!
follows by integrating the derivative e^{-x}x^l/l! from 0 to x. The individual lifted Weyl operators all have norm one, so
    ||Op_N(e^{t_N Delta}b^{(l)})-Op_N(b)||_op
       <= C_l N^{-(l+1)} M_{2l+2}(b)
       <= C_l N^{-(l+1)} R_N^{2l+3}.                             (5)
For each fixed delta<1/2 choose a fixed l with (l+1)(1-2delta)>delta; the last term tends to zero. Together with exact frame contraction and ||b^{(l)}-b||_infty=O(R_N²/N), (4)-(5) prove
    ||A_N(b)-Op_N(b)||_op=o(1)                                   (6)
on every such sub-Planck family. This inverse-heat finite truncation is what permits the entire fixed range delta<1/2; the naive absolute sum of first Gaussian multiplier defects would only give O(R_N³/N). No claim of uniform constants as delta approaches 1/2 or when R_N=sqrt(N)/log N is used.

The actual one-step sine/Duhamel Egorov estimate used in TRACE2249, for the literal fixed Fourier kick and exact metaplectic covariance, gives
    ||U_N* Op_N(b) U_N-Op_N(b composed with F)||_op
      <= C N^-2 sup_{s in fixed kick interval} M_3(b composed with F_s)
      <= C N^-2 R_N^4 = o(1).                                   (7)
Here the classical pullbacks F_s are the fixed smooth partial Hamiltonian and linear steps in that proof. Fixed-order chain rule bounds preserve the positive-order derivative estimates (and preserve sup norm); (3) gives the final bound including for a lift whose constant can grow. This uses the ordinary integer-lift Weyls and exact finite sine remainder; no raw alias removal or replacement of the actual physical map. Consequently (6)-(7) apply also to A_N(b) in place of Op_N(b), with o(1) operator error for the specified families.

## 2. The unitary symbol must have zero homological winding

By the hypothesis and (6), Q_N-A_N(a_N)→0 in op norm. Since Q_N is unitary, A_N(a_N)^*A_N(a_N)→I in op norm. The frame quantization respects adjoints exactly, and (1) with Lip(a_N)=O(R_N) implies
    ||A_N(|a_N|²)-I||_op→0.
Applying (2) to |a_N|²-1 (its Lipschitz seminorm is O(R_N) and R_N/sqrt(N)→0) gives || |a_N|²-1 ||_infty→0. Thus a_N is nonzero everywhere for large N. Put q_N=a_N/|a_N|. This is a smooth unit-circle-valued symbol with the same derivative bounds by chain rule through a denominator uniformly bounded away from zero, and ||q_N-a_N||_infty→0. By contraction, Q_N-A_N(q_N)→0 in op norm.

The commutator residual and (6)-(7) now give
    ||A_N(q_N composed with F-q_N)||_op→0.
Using (2) and the fixed-map Lipschitz estimate O(R_N) yields
    ||q_N composed with F-q_N||_infty→0.                         (8)
Since both factors have unit modulus, q_N composed with F divided by q_N has image in a fixed simply connected arc near one eventually. It has a continuous real logarithm, so its winding class in H¹(T²,Z) vanishes. The windings of q_N along the two basic loops form an integer vector w_N. The induced map on first cohomology is the transpose of the hyperbolic integer homology action of F (or its inverse for the opposite Egorov convention); the Hamiltonian kick is isotopic to the identity, and the original cat has no eigenvalue 1. Hence (8) implies F^* w_N=w_N and therefore w_N=0 exactly. This is the actual toral hyperbolic homology obstruction, not a regularity claim about every possible unitary matrix.

A smooth global periodic real lift f_N with q_N=e^{i f_N} now exists. Choose its value at a fixed point of the *domain* (any chosen basepoint, not necessarily F-fixed) in [-pi,pi]. The lift differential is df_N=-i q_N^{-1}dq_N. Differentiating this identity and using the product rule gives ||partial^alpha f_N||_infty<=C_alpha R_N^|alpha| for every |alpha|>=1. Integration along bounded-length paths gives ||f_N||_infty=O(R_N); its mean and absolute phase are irrelevant. Thus the enlarged class considered in (3)-(7) covers precisely this lift.

Moreover (8) says the uniformly continuous function f_N composed with F-f_N has exponential approaching one uniformly. The torus is connected, so that real difference stays entirely in one of the mutually disjoint small intervals around 2pi times an integer. The mean of the difference is exactly zero because F preserves area. Hence the integer is zero and
    ||f_N composed with F-f_N||_infty→0.                        (9)

## 3. Op-norm exponential and the Bott homotopy

Set H_N=A_N(f_N), a selfadjoint matrix, possibly with large norm. For s in [0,1] the symbols exp(i s f_N) have Lipschitz seminorm <=Lip(f_N)=O(R_N). Differentiating the finite frame sum gives
    d/ds A_N(exp(i s f_N)) = i A_N(f_N exp(i s f_N)).
By (1),
    ||A_N(f_N exp(i s f_N))-H_N A_N(exp(i s f_N))||_op
       <= C R_N²/N = o(1)
uniformly s. The exact initial condition A_N(1)=I and unitary Duhamel evolution therefore give
    ||A_N(q_N)-exp(i H_N)||_op <= C R_N²/N→0.                    (10)
This estimate does not depend on ||H_N|| or ||f_N||_infty, since the finite frame product bound depends only on the two Lipschitz seminorms. There is also no power-series truncation of the possibly high-angle lift.

Using (6), (7) for f_N, their analogues for f_N composed with F, and (9) plus frame contraction, we get
    ||U_N* H_N U_N-H_N||_op→0.
Thus for all s in [0,1], Duhamel gives
    ||[exp(i s H_N),U_N]||_op <= ||[H_N,U_N]||_op→0
uniformly. The principal trace-log index of two unitaries is defined whenever their group commutator avoids the negative real unit point, and is integer by determinant one. It is constant along any continuous path staying in a fixed norm-neighborhood of I of radius <2 for that group commutator. On the displayed path from I to exp(iH_N) the commutator norms vanish uniformly, hence Bott(exp(iH_N),U_N)=0 eventually. From (10) and the earlier approximation, Q_N-exp(iH_N)→0 in op norm. Connect these two near unitaries by their small Hermitian relative-log geodesic; the entire path remains o(1) from exp(iH_N) and its commutator with U_N is uniformly o(1). Index stability gives Bott(Q_N,U_N)=0.

This proves the assertion. It reaches every fixed pseudodifferential exponent below the true Planck coherent scale, but deliberately does not assert arbitrary rough permutation operators lie in that class. In particular it cannot by itself rule out crystalline self-translation of the literal spectrum. The precise historical input is the actual coherent frame Gaussian/smoothing and sine-Duhamel calculus of TRACE2249, the actual toral homology of FM001, and the separately audited unconditional ordered-shift Bott identity; all new arguments here are the elementary frame commutator, inverse heat truncation, topological lift and homotopy.
