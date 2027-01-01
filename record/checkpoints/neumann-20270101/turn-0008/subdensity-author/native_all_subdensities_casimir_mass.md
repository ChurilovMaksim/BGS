# A true winding Casimir inequality simultaneously for every positive subdensity, including non-spectral pieces of the native curvature

This result concerns ordinary physical one- or paired-operator curvature covariances. No associative tangent, compact model, chosen plateau, near-Lie plane or uniform inverse eigenvalue is assumed. The point is to pass from the lower independent bracket energy of **one whole** native-nearly stationary law to uniform lower generation from **each positive part of it**, at essentially the square root of the squared Hellinger error. In particular it applies within the formerly constructed actual counterfactual survivor covariances themselves.

## 1. Positive subdensity lower bound on each native fibre

Fix the true winding base and single-coordinate traceless Hermitian matrix Hilbert space with normalized physical trace. Let ν be a lazy symmetric mixture of actual label words, containing with fixed mass a one-copy traceless adjoint design of contraction q<1 (and the reverses) and the true same-observable dispersion at this base, E||[A,gAg*]||²₂,N≥κ_N||A||₂,N⁴ for all traceless Hermitian A, 0<κ_N≤1 and κ_N=N^−o(1) from below. The source of the latter is SHA256 76a0c93fb123ef7d31dfb16a00748545a330b7726877b325a805dca65e8768b0. On positive matrix-space second moments put M(X)=E_ν u X u*, u=Ad_g, h(X)=E_ν||u√X u*−√X||²_F, v(X)=||E_A A²||op (centered Gaussian of covariance X). F(X,Y) is the independent squared commutator with second moments X,Y, symmetric and positive-bilinear. Define Γ_Q by F(Q,R)=Tr(Γ_Q R); concretely Γ_Q(X)=E_A[A,[A,X]], a positive operator on matrix Hilbert space.

Let Q be any real positive covariance on the traceless Hilbert space, Tr Q≤1, v(Q)≤D. For the unnormalized positive subcovariance R≤Q, w=Tr R, we have, simultaneously in every 0≤R≤Q,

    F(Q,R) ≥ α_N w² − C D H_N h(Q),                                   (1)
    α_N = c κ_N²/log(2N),     H_N = C κ_N^(−2) log²(2N)+C log(2N).

Here and below constants may depend on fixed one-body gap and mixture weights, not on Q,R,w or rank. This bound is nontrivial at all w≫N^o(1)√(D h(Q)). The quantifier is over the entire PSD order interval and is not only over spectral thresholds of Q. If Q lives on a matched direct sum of two traceless physical fibres use the same paired label law with both actual marginal designs and dispersions; (1) holds with absolute factor changes for the sum of the two squared bracket norms and D the larger marginal variance. There is no independent physical evolution on the two fibres.

**Proof.** The claim at w=0 is immediate. The map M is self-adjoint as an operator on the Hilbert space of Hermitian covariance matrices for Frobenius inner product. Laziness makes it positive semidefinite, so for a j-step actual test word w' the averaged square-root displacement is

    E ||u_(w')√Q u_(w')*−√Q||²_F
     =2<√Q,(I−M^j)√Q> ≤ j h(Q).

The same-noise rectangular covariance coupling (square-root Frobenius distance ≤twice the coupled expected squared norm) therefore gives ||√(M^j Q)−√Q||²_F≤2j h(Q): condition the shared Gaussian coefficient map on the word, use the canonical conjugated square root in that fibre and unchanged physical √Q for the other field. For an independent test A of second moment R, E||[A,Z]||²₂,N≤4v(R)||Z||²₂,N for a deterministic Z. Consequently

    F(R,M^j Q) ≤ 2F(R,Q)+16D j h(Q),                                  (2)

using v(R)≤v(Q)≤D. This estimate does not introduce v(R/w) into a small-error term.

The separate physical one-body twirl contained in M is an L² contraction by some q'<1 on traceless physical matrices. This follows by the positive-weight mixture and that each other adjoint action is an isometry; no gap on covariance matrices is inferred. The physical second moment of M^j(R/w) is exactly this j-fold one-body averaged conjugation of the original physical second moment, of normalized trace one, regardless of w. As a positive matrix of trace N its op norm is at most N and its normalized-HS norm at most √N. For J₀=C log(2N) the normalized-HS-to-op conversion costs at most √N, so v(M^j(R/w))≤2 for every j≥J₀, including arbitrarily small w.

Define Y=(1/L) Σ_(J₀≤j<J₀+L) M^j(R/w), L=ceil(Cκ_N^(−2)log²(2N)) with C fixed large. Its physical matrix variance ≤2. Its actual Hellinger motion obeys h(Y)≤C' log(2N)/L: the identity atom in the lazy channel makes the entropy increment S(MX)−S(X) control h(X) by a constant (D(ρ||σ)≥||√ρ−√σ||²_F), sum over this time window, and couple the mixture of the square roots on orthogonal coefficient spaces. Entropy is bounded by log of matrix-space dimension ≤2log N. The primitive Gaussian lemma §1, raw Dirac commit 20d3d2c0eb6f29f02d6aa4735fb269e3c98174f4, SHA256 4e9cb479720fb3b79f278001c80e031f71185b9c13977014a2ab3f7a7f95eeb5, now gives

    F(Y,Y) ≥ c₀κ_N²/log(2N)−C₀h(Y) ≥ (c₀/2)κ_N²/log(2N).

It specifically repairs the possibly nonzero mean of the repeated Gaussian observable by Jacobi and a cyclic trace test; it does not identify a correlated bracket with an independent one. The entropy and dispersion apply to each newly averaged R/w, not by inheriting h(R) from h(Q), which is generally false.

By exact simultaneous adjoint invariance, F(MX,Y)=F(X,MY) for this symmetric law. For every i,j in the window, positivity, (2) and R≤Q give

    F(M^i R,M^j R)=F(R,M^(i+j) R)
      ≤ F(R,M^(i+j) Q) ≤ 2F(R,Q)+16D(i+j)h(Q).

Sum independently over i,j, use the preceding lower bound for w²F(Y,Y), and divide by two. This proves (1); all dependence on inverse w cancelled before the comparison to Q. For paired Q let R_d be a marginal of mass ≥w/2. Then R_d≤Q_d, v(Q_d)≤D, and h(Q_d)≤C h(Q) by compressing a joint common-noise coupling (the test is the genuine paired marginal). The total independent bracket is the sum of the two nonnegative marginal contributions even though the coordinates inside each individual field are correlated. Apply the single-coordinate result on d, whose actual marginal representation includes its required positive-weight tests. Thus (1) holds also on the matched pair.

## 2. Spectral implications and a soft near-Lie Casimir gap with no algebra hypothesis

Write A_Q=√Q Γ_Q √Q and Δ=C D H_N h(Q). Every positive contraction T on the coefficient Hilbert space gives R=√Q T√Q ≤Q, Tr R=Tr(TQ). Maximizing after (1) yields the spectral-dual statement for every t≥0,

    Tr[(tQ−A_Q)_+] = sup_(0≤T≤I) Tr[T(tQ−A_Q)]
                  ≤ t²/(4α_N)+Δ.                                      (3)

No commutation of Q and Γ_Q is used: in particular (3) is NOT a claimed cap on Tr(Q times the physical low uncompressed Γ_Q spectral projection) without an additional commutation argument. If F(Q,R)≤λ w, then (1) gives

    w ≤ λ/α_N + √(Δ/α_N).                                               (4)

Thus a diffuse positive law can have arbitrarily small individual weights or null directions, but it cannot have a substantial positive sublaw that nearly commutes with the parent law. Exact Haar covariance of a compact Lie algebra alone does not provide these inequalities against every sublaw without geometric dispersion on the full physical operator space.

For a real traceless plane V of dimension n write Q=P/n and z=E_ν Tr[(I−P)uPu*]/n, so h(Q)=2z. Its physical moment satisfies k=v(Q)≤(1+√(CNz))² by one-body gap and row square-root coupling (the argument uses only Tr K=1, not unitality). If z≤N^(−1+o), k=N^o. Take T the projection in V onto the eigenvalues ≤λ of its **compressed** physical Casimir P Γ_Q P. Equations (1),(4) show that the fraction of these eigenvalues is at most N^o(λ+√z). Neither mean associative closure nor mean Lie closure of V is needed. The exactly scalar coordinate of a unital plane should first be removed; scalars commute, and normalization changes by n/(n−1) as applicable.

If moreover the independent Lie product has squared leakage ε_L=E||(I−P)i[B,C]||²₂,N, B,C independent with covariance P/n, this actual gap transfers to the whole true bracket frame Ω=E|i[B,C]><i[B,C]|. In the complexified Hilbert space A_i=L_(B_i)−R_(B_i) are Hilbert self-adjoint for an orthonormal Hermitian basis B_i. Thus Γ_Q=Σ_i A_i²/n and Ω=Σ_i A_i P A_i/n². The factor i in brackets has no effect on a covariance. Directly,

    0 ≤ P Γ_Q P − nPΩP = (1/n)Σ_i P A_i(I−P)A_i P,
    Tr(P Γ_Q P − nPΩP)=n ε_L.                                         (5)

For the spectral projector T in V onto eigenvalues of nPΩP≤λ, w=Tr(T)/n. Then F(Q,T/n)=Tr(TPΓ_QP)/n≤λ w+ε_L by (5); (1) gives w≤λ/α_N+√[(Δ+ε_L)/α_N]. In particular at z+ε_L≤N^(−1+o) all but N^o(λ+N^(−1/2)) of the *fraction* of internal singular directions have squared bracket-frame eigenvalues >λ/n. This is a quantitative lower frame for an unknown mean-near-Lie plane with no supplied simple decomposition, not an operator-norm gap on the whole plane. If n is tiny the right side is interpreted literally, not as existence of a fractional eigenvalue. The native nonlinear weighted Q need not be such a flat near-Lie plane.

## 3. Application to the actually forced diffuse covariance and to arbitrarily selected Lie-word subpopulations

Under the extensive opposite-fibre failure of raw Grothendieck a33680348b9178f5b6389ec20b84cd70714942f4, SHA256 78661f3606eb60f089657ec06679a598fe76ce10945231fa61b206d7cdadc5ce, the fixed common long diffusion and actual library are as in SHA256 5042ca51b5bc0e5aa2a71260735fa4e7438019ff86795e37e3da39304ca10bc9, crediting fc04716234b98d30b2beda7d93435885e5f8fd16cdd7e238f4b06be823c2e9c7. The true good-base joint X_j or the chosen normalized large-mass marginal Q_x has cap N^(−ε*+o), variance O(1), h≤N^(−1+2θ) up to constants, and mass 1−o(1) in rank ≤N^(1+o) on that good-base version. The original seed depends on actual geometry. Apply (1)–(4) pointwise to this covariance. Thus e.g. for any fixed σ>0 and w≥N^(−1/2+θ+σ), every physical positive part R of mass w satisfies F(Q,R)≥N^−o(1)w²; no regularity or plateau of its spectrum is required. This is not a statement that the rank-failure antecedent holds.

For the other, distinct native completion Z of SHA256 230c8e4f (full hash recorded in its manifest) or its short-restart addendum 6d84da85, the fixed-point theorem supplies v(Z)≤C, h(Z)≤N^−c for a fixed c>0, and a constant d₀>0 such that T(R)=d₀ Ω(Z,R) satisfies 0≤T(R)≤T(Z)≤Z whenever 0≤R≤Z. Here Ω is the second moment of the genuine componentwise bracket of fresh independent analytical fields, not a physical decoupling of the opposite shores. Equations (1) and linearity give a positive motion on *every* such initial subdensity:

    Tr T(R) ≥ a_N (Tr R)² − b_N,
    a_N≥N^−o(1),         0≤b_N≤N^(−c+o(1)),                          (6)

with constants determined as above. Iterating T uses independent fresh Z-fields and remaining prior subpopulation; T^j(R)≤Z at every depth. If Tr R≥u_N=N^−o(1) from below, there is a single sequence j_N→∞ slowly (uniformly for all initial R of that mass, and all good bases with the same input bounds) on which Tr T^j(R)≥N^−o(1) for every j≤j_N. Indeed lower a_N to ≤1, and put y_j=(a_N/2)^(2^j−1)u_N^(2^j). Choose j_N so 2^j_N (1+|log(a_N/2)|+|log u_N|)=o(log N). In this range b_N≤(a_N/2)y_j², so induction in (6) gives the bound. Each subpopulation therefore persists at growing nested bracket depth, with actual leakage outside any common cutoff K at most Tr[(I−K)Z] in absolute mass, or divided by this subpower lower mass in relative terms. The depth is allowed to be very slow; no numerical log-log rate is asserted without a quantitative κ_N. This conclusion neither proves that output rank grows past the native N barrier nor fixes the terminal signed covariance, cold J₂ or Sine₂.
