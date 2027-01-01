# A Heisenberg-stable realignment-dual covariance and an actual high-rank cross-spectrum witness

**General unconditional covariance transform, not compact rounding.** The genuine soft one-body covariance of a putative actual extensive frame has a canonical, typically higher-rank dual covariance obtained by realigning it as a physical completely positive map and taking its Hilbert-space square. This dual retains the actual near-Heisenberg Hellinger rate and physical marginal root isotropy, without supposing any algebra support. Near-Ward cancellation in the actual frame also produces a high-rank spectral band of at least one of the corresponding pair cross operators. A positive band *near one*, if sufficiently massive, gives an actual covariance pair of mutually almost commuting fields, but a general absolute high band need not be near one. We do not claim that the dual is a Ward generator, that it yields exact algebra support, or that it proves native pair rank.

## 1. Exact realignment on the physical matrix Hilbert space

Let H be the real Hilbert space of Hermitian N×N matrices with normalized trace inner product; H_0 its traceless complement. Let Q≥0 on H_0, trace1, be a covariance of centered real Gaussian Hermitian A (only its second moment matters). Extend Q by zero on I. Let

    Φ_Q(X)=E_A A X A,     S_Q=E_A A²,
    M=||S_Q||op,         Λ=||Q||op,       s=Tr Q².

Then Φ_Q is a selfadjoint real operator on H (and complex-linear on the full complexification). It is completely positive on physical matrices; it need not be positive semidefinite as an operator on H. It is not necessarily trace-preserving or unital before S_Q=I. Ordinary operator-space Frobenius satisfies exactly

    ||Φ_Q||_F²=N² Tr Q²,    ||Φ_Q−Φ_{Q'}||_F²=N²||Q−Q'||_F²,     (1)
    ||Φ_Q||op(H→H) <= M.                                    (2)

To see (1), vectorize Φ as E(A transpose tensor A) in ordinary matrix coordinates. Its squared Frobenius inner product with Φ_{Q'} for independent A,B is E (Tr AB)²=N² Tr(Q Q'); real-complex norms agree on complexification. The corresponding bilinear relation implies the difference identity, including signed covariance differences. For (2) use physical vectorization and the commuting-slot operator inequality 2|s t|<=s²+t² for the two Hermitian slot operators: bounded above/below by the average of S_Q on each slot, hence op norm <=M. Also Φ_Q(I)=S_Q and Tr_H Φ_Q=E(Tr A)²=0.

For P_0 the orthogonal projection onto H_0 define Φ_0=P_0 Φ_Q P_0, extended zero on I. In block form relative to I plus H_0, the omitted first row/column Frobenius squared mass is <=2M² since Φ_Q is selfadjoint and ||Φ_Q I||_{2,N}<=M. Thus

    t=Tr Φ_0² >= N² s−2M².                                  (3)

Whenever N²s≫M², define on H_0 the canonical trace-one positive covariance

    Q^dual = Φ_0²/t.

Its eigenvalues are squares of the real eigenvalues of Φ_0 divided by t, so

    ||Q^dual||op<=M²/t,   1/Tr[(Q^dual)²]>=t/M².              (4)

In particular we do not confuse complete positivity of Φ with positivity of the covariance Q^dual.

## 2. Transfer of true winding Hellinger without dimension loss

For u=Ad_g of an actual physical gate, realignment is equivariant: Φ_{uQu*}=u Φ_Q u*, and P_0 commutes with u. Let h_g=||u√Q u*−√Q||_F² and h its expectation over the same genuine word law. The exact product difference for squares gives

    ||uQu*−Q||_F <=2√Λ √h_g.

By (1) and orthogonal projection compression, ||uΦ_0u*−Φ_0||_F²<=4N²Λ h_g.

For finite selfadjoint matrices F,G the ordinary HS estimate || |F|−|G| ||_F<=||F−G||_F follows simply from expanding both squared norms in their individual eigenbases: weights are squared overlap matrix entries and ||f(x)−f(y)||<=|x−y| for f(x)=|x|. Since √Q^dual=|Φ_0|/√t, and t is the same under u,

    E_g ||u√Q^dual u*−√Q^dual||_F² <= (4N²Λ/t) h.            (5)

For the SAME actual soft log-bin tangent covariance, assume rank d<=N^{1+o(1)}, Λ<=exp(O(w))/d, M<=polylog, Tr Q²>=1/d, w=(log N)^.9. Then t>=c N²/d and Λ/s<=exp(O(w)), so (5) is again N^-1+o(1) from the true Hellinger rate of Q. Equation (4) supplies effective rank at least N²/(C d M²)>=N^{1-o(1)}. This rank can be strictly larger in power than the original d if its exponent is <1.

Moreover the physical moment S_1(Q^dual) satisfies exactly the same marginal square-root estimate as in `general_soft_factor_intrinsic_gap_from_marginal_isotropy_and_weighted_cheeger.md` SHA3f220733… §2. Namely its Choi partial trace is S_1(Q^dual)/N; vectorizing the positive square root of the covariance, reshaping and taking a one-leg Gram root costs squared Hellinger at most a factor2. Restrict to the actual physical first-design gap branch and use positivity of the scalar coefficient. Thus

    ||√S_1(Q^dual)−I||_{2,N}² <= N^-1+o(1).                  (6)

This is unconditional on Q or Q^dual being supported in a Lie space. It does NOT prove an op upper bound independent of N for the dual's physical moment: (6) only limits the total physical multiplicity of large eigenvalue deviations. In a fixed tensor-factor model it upgrades to op as previously proved; not here in general.

## 3. Spectral filtration, near commutant boundary, and two mutually weak fields

More generally let f:R→R be any Lipschitz function with f(0)=0. On H_0 put R_f=f(Φ_0)²/t_f with t_f=Tr f(Φ_0)²>0. The HS divided-difference argument yields

    h(R_f) <=4N²Λ Lip(f)² h/t_f,                             (7)

using |f| if needed. This is a genuine soft spectral packet, no hard boundary jump loss. If f is supported on [1−δ,1+δ], δ=o(1), then, exactly for its trace-one covariance,

    E_{A~Q,B~R_f}||[A,B]||_{2,N}²
       =2 tr_N(S_Q S_1(R_f))−2 Tr(R_f Φ_Q).                 (8)

Indeed the two positive square terms both give tr_N(S_Q S_1(R_f)), while the two cross terms are equal by cyclic trace and Gaussian independence. On H_0 the latter trace equals Tr(R_f Φ_0)∈[1−δ,1+δ]. If (7) is N^-c+o(1) for some c>0 then the genuine one-copy gap gives ||√S_1(R_f)−I||²_{2,N}<=N^-c+o. To control the first term in (8) one may assume S_Q≤M I with M=subpower and the same original Q sqrt-marginal estimate. The trace-norm inequality ||S_1(R_f)−I||_{1,N}<=2||√S_1(R_f)−I||_{2,N} follows from the trace-one physical normalization and squared triangle; hence tr_N(S_Q S_1(R_f))=1+o(1) using M. Thus (8) is o(1). It is symmetric in Q,R_f, so both almost commute in independent mean-square bracket. This gives a concrete test for actual mutual near-commutant packets at the same base.

The positive band near one is a substantive requirement. An absolute band |λ|>=c with c fixed below one need not have this property. Nor does effective rank of Q^dual imply an extensive frame Ward contradiction: the dual covariance need not consist of low additive Ward fields. For example for an exact factor A=M_a⊗I_b and uniform traceless covariance, Φ_Q acts by 1 on its physical commutant and by -1/(a²−1) on the traceless internal factor, times identities on the spectator matrix space. The dual mostly lies in the commutant; a frame annihilated by A's additive action need not be annihilated by its commutant's additive action.

## 4. Actual cross-spectrum forced by extensive near-Ward frame (including joint opposite fibers)

Use a fixed finite set of actual physical slots representing the true paired frame, the native rare marker covariance Q on the represented one or two one-body fibers, and the known spectator-erasure cap on pair densities (TRACE2636, or the global clipped version used in the tangent proof). Let each physical pair density have positive clipped part bounded by C/r times identity and removed trace o(1) (or the corresponding integrated retained version when selecting typical bases), where r>=cN is the actual extensive common-horizontal rank. The diagonal sum in the additive Ward expansion is bounded below by a fixed positive number when S_1 of the genuine marker is operator-isotropic up to o(1); this holds for the actual initial first-design rare seed. For a selected soft covariance one can instead use its actual one-leg density estimates and S_1 upper bound; require the same diagonal lower explicitly. Actual small Ward and finitely many cross terms then imply some pair cross operator

    C_{ij}=E A_i (tensor) A_j^{orientation}

has absolute expectation >=c_0>0 in that pair density (signs do not change this implication), where ||C_{ij}||op<=M by the same commuting-slot bound in (2). If M=O(1) this gives rank of 1_{|C_{ij}|>=c_0/2} at least c r: absolute expectation <=c_0/2+M Tr(P ρ_{ij}), and discarded trace o(1)/positive cap costs o(1) since M bounded. With subpower M, require its multiplication by the cap lost trace to be o(1), then obtain rank>=c r/M. No pair independence assumed.

These cross operators are Hermitian on their physical pair H_i⊗H_j, including transpose/conjugate on negative orientation. Their Frobenius squares and difference norms are exactly the appropriate realignments of the cross-covariance block, by expanding two independent draws as in (1). For a real one- or two-fiber joint covariance with maximum eigenvalue Λ and genuine Hellinger h, each cross-block difference norm <=2√Λ √h_g by compression, hence its corresponding C_{ij} difference Frobenius norm is <=2N√Λ √h_g under the actual common-label pair action. A smooth spectral filter f supported around the absolute high band above and nonzero (say |f|>=c') there produces a positive covariance of pair vectors, trace-normalized f(C)^2, with trace t_f>=c r/M. Its genuine pair Hellinger mean is bounded by the exact analogous 4N²Λ Lip(f)^2 h/t_f. This follows by the same HS scalar functional calculus on the complex pair Hilbert space, and does NOT identify a same-fiber real Hermitian tangent covariance for every orientation pair. If original d is as large as N^{1-o}, h=N^-1+o and Λ<=N^-1+o, the filtered pair's Hellinger is again N^-1+o. If d only N^ε, the stated bound need only be N^-ε+o, not near-Heisenberg. Neither asserts a vector gap on the crossed representation from a covariance Hellinger comparison.

This is a high-rank spectral witness of genuine Ward cancellation, not a proof of near-one eigenvalues of a same-fiber CP map. The Ward quadratic form has several cross terms; their sum can cancel while individual values are bounded strictly below one (e.g. nontrivial compact tensor singlets). The missing advance would be to use actual geometry or primitive Bott plus the dual covariance to identify mutually commuting exact matrix factors, or to force quantitative spectral spreading below the cross-band obstruction. No false all-order or native rank closure is asserted.
