# A sharp logarithmic Jordan-product floor via quantum random access, with traceless generation in the actual native curvature

We prove a dimension-order sharp lower bound for the mean anticommutator of an arbitrary law of Hermitian unitary symmetries; the argument uses a physical dimension N² quantum memory and tests only one classical bit at a time. Polarizing the square of a Gaussian and applying genuine single-coordinate design transport gives the complementary Jordan inequality for every positive part of the actual curvature covariance. The rank, time window and Ward conclusions for Lie fields must not be automatically extended to Jordan fields.

## 1. Sharp average anticommutation obstruction

On M_N write tr=Tr/N and ||X||₂²=tr(X*X). For any probability distribution of Hermitian involutions U²=I, let U,V be independent draws. For a numerical c>0,

    δ=E||UV+VU||²₂ ≥ c/log(2N).                                        (1)

The order in N cannot be improved on all dimensions N=2^m. The 2m (indeed 2m+1) Hermitian Clifford generators there anticommute in distinct pairs and square to I, so their uniform law has δ=4/(2m) (or 4/(2m+1)). The proof below also bounds the averaged pair errors of a given large finite family of symmetries. It does not purport to improve a result for a different state-dependent matrix norm.

Fix an even r≥8 log₂(2N) with r<8 log₂(2N)+2. Choose r independent realizations U_i with Σ_(i<j)||{U_i,U_j}||₂²≤r(r−1)δ, by averaging (using the harmless factor 2). For uniform random x∈{0,1}^r encode the ordered unitary word B(x)=U₁^x₁ … U_r^x_r as the pure unit vector B(x) in normalized complex Hilbert space M_N of dimension N². Put y_i=Σ_(j≠i)x_j mod 2. Since r is even, y↦x is invertible: the sum of all y_i has the parity of the sum of all x_i, and x_i=y_i+Σ_j y_j mod 2. In particular the y_i are independent fair bits.

To read bit i measure the actual Hermitian involution Ad(U_i) on that N²-dimensional vector. Answer y_i=0 on the +1 sector and 1 on −1. Put s_i=+1 and all other s_j=−1, and take P_j=(I+s_j Ad(U_j))/2, genuine orthogonal Hilbert projections. The average signed correlation of this answer is

    1−2p_i = E_x (−1)^y_i <B(x),Ad(U_i)B(x)>
            = <U_i,P₁⋯P_r U_i>,

where p_i is its mean error, the inner product on M_N uses normalized trace, and the second identity uses trace cyclicity and the product expansion under the independent bits. The expression is real; generally one takes the real part before bounding.

For any orthogonal projections and unit b the sequential projection estimate is

    1−Re<b,P₁⋯P_r b> ≤ 2 Σ_j ||(I−P_j)b||².                           (2)

Indeed run the product starting at its right end. Writing x_j=P_j x_prev in this order, the left side v is bounded by the sum of |<(I−P_j)b,(I−P_j)x_prev>|. Cauchy and telescoping squared norms give v≤[Σ||(I−P_j)b||² (1−||x_final||²)]^1/2≤[2v Σ||(I−P_j)b||²]^1/2. This does not pretend the P_j commute. Here the defect vanishes at j=i and equals ||{U_i,U_j}||₂²/4 at every j≠i. Consequently the average bit error obeys

    p̄≤(2r)^−1 Σ_(i<j)||{U_i,U_j}||₂² ≤(r−1)δ/2.

The binary entropy bound for a quantum random access encoding gives

    2 log₂ N ≥ r [1−H₂(p̄)].                                             (3)

For clarity, the left side bounds the Holevo mutual information I(y:memory) by the dimension of this memory. Independence of the bits and the chain rule with data processing give I(y:memory)≥Σ_i I(y_i:memory). The individual measurement and binary error bound give I(y_i:memory)≥1−H₂(p_i), even for nonuniform conditional errors; concavity finishes. Only individual decodability is used, not simultaneous measurement of all bits. If δ<1/(8r), then p̄<1/16, contradicting (3) and r≥8 log₂(2N). This proves (1).

This uses the quantum random-access entropy bound (A. Nayak, *Optimal lower bounds for quantum automata and random access codes*, https://arxiv.org/abs/quant-ph/9904093) and a sequential projection estimate in the spirit of Gao's quantum union bound (https://arxiv.org/abs/1410.5688; also https://arxiv.org/abs/2103.07827). Approximate Clifford constraints and large dimension are established literature, e.g. O. Regev and T. Vidick, *Bounds on Dimension Reduction in the Nuclear Norm*, §4 Lemma 16 and Claim 17, https://arxiv.org/pdf/1901.09480. Their stated pointwise normalized-Frobenius hypothesis and approximate group-representation route are distinct from the averaged squared law and parity-word estimate here. No historical priority claim is made.

## 2. Sharp Gaussian floor and its transport to every physical positive subdensity

Let Y be any trace-one real covariance of Hermitian physical matrices (a scalar slot is allowed here). Write K_Y=E B² for its centered Gaussian B, and F₊(X,Y)=E||AC+CA||²₂ for independent Hermitian fields of second moments X,Y. With Rademacher draws this statement would require separate justification; the following *exact* square identity uses real Gaussians:

    E||B²−K_Y||²₂ = F₊(Y,Y)/2.                                         (4)

Indeed write B=Σ g_i A_i. Center B² by K_Y, symmetrize its coefficients and contract the two remaining Wick pairings of centered g_i g_j. The resulting 2Σ_ij ||(A_i A_j+A_j A_i)/2||₂² gives (4). In particular the scalar output of a Jordan product is not discarded here.

Let U=sign B, using +1 on a zero eigenvalue. Then ||U−B||²₂≤||B²−I||²₂ pointwise by scalar spectral calculus. For independent B,C and U=sign B,V=sign C,

    {U,V}−{B,C}={U−B,C}+{U,V−C}.

The untouched C is independent of U−B and has row variance ≤k=||K_Y||op; the other untouched U is unitary. Mean squared triangle, (1) and (4) yield

    (1+k)[F₊(Y,Y)+||K_Y−I||²₂] ≥ c/log(2N).                            (5)

In particular at bounded k and exactly flat K_Y the logarithm is sharp, attained in order by the Gaussian coefficients of the Clifford system: for independent fields B,C there {B,C}=2(Σ g_i h_i/r)I and its mean square is 4/r. This is the actual full Jordan product, not the commutator.

Now let Q be a physical Hermitian second moment of trace ≤1, v(Q)≤D, with the symmetric lazy actual word law M and h(Q) as in SHA256 9cfff5b3bc58abadc5a6323871d7c303afee8e00102f5986e726313d01573d93. For the present Jordan side only its positive-weight actual one-copy gap is required. Then for all PSD R≤Q, w=Tr R,

    F₊(Q,R) ≥ c w²/log(2N) − C D log(2N) h(Q).                          (6)

For w>0 put Y=M^J(R/w), J=C log(2N). The genuine one-copy moment contraction gives ||K_Y−I||op≤N^−5 uniformly, since the original trace-one physical row is positive with op≤N. Thus (5) gives F₊(Y,Y)≥c/log(2N). The bilinear real F₊ is symmetric, positive and invariant under simultaneous physical conjugation, so w² F₊(Y,Y)=F₊(R,M^(2J)R)≤F₊(R,M^(2J)Q). Couple the latter Q with the original by their square roots, using ||√(M^(2J)Q)−√Q||²_F≤4J h(Q) from the exact lazy self-adjoint word identity at the cited source. The independent physical anticommutator obeys E_A||AZ+ZA||²₂≤4v(R)||Z||²₂ for any test Z, by the product triangle and trace. This gives (6) after a squared triangle. As on the Lie side, no assertion that R itself has small h is made. On a paired matrix direct sum choose a coordinate R_d of mass ≥w/2; one has R_d≤Q_d, h(Q_d)≤2h(Q), and the sum of squared component anticommutators dominates that marginal contribution. True opposite labels remain coupled.

Define Γ_Q⁺(X)=E_A {A,{A,X}}, so Γ_Q⁺=(L_K+R_K)+2E_A L_A R_A and it is positive on the matrix Hilbert space. For comparison Γ_Q⁻=(L_K+R_K)−2E_A L_A R_A. Hence Γ_Q⁺+Γ_Q⁻=2(L_K+R_K), without assuming K commutes with individual samples. By the same squared scalar duality as the Lie-side argument, (6) implies

    Tr[(tQ−√Q Γ_Q⁺√Q)_+] ≤ C[t² log(2N)+D log(2N)h(Q)],             (7)

for every t≥0. Together with the actually dispersed Lie bound of the cited source this gives two-sided positive-part quantitative control on *every effect*, even if Q commutes with neither Casimir. For flat Q=P/n and K≈I one may apply each bound to low portions of the corresponding compressed operators; a statement pairing exact eigenvectors of Γ_Q⁻ and Γ_Q⁺ requires constant K, not just small physical normalized-HS distance to I.

## 3. Genuine traceless Jordan field for the native curvature, not a spurious scalar mode

Let J₀(A,B)={A,B}−2tr(AB)I and Ω₊⁰(Q,R)=E|J₀(A,B)><J₀(A,B)| for independent auxiliary physical fields. Its scalar removal is exactly quantified:

    Tr Ω₊⁰(Q,R) = F₊(Q,R)−4Tr(QR)
                 ≥ c w²/log(2N)−C D log(2N)h(Q)−4||Q||op w.            (8)

Indeed the discarded scalar coefficient has squared mean 4E|<A,B>|²=4Tr QR for real independent Hermitian covariances. For a joint pair the term is 4Σ_d Tr(Q_d R_d)≤4||Q||op w, not in general 4Tr(QR) of the full joint covariance. The comparison (8) with its stated upper subtraction therefore still holds for the sum of the two traceless component masses. This is important: the extremal pure Clifford example has its entire anticommutator in the scalar slot, but its rank is only logarithmic.

The operator-covariance cap satisfies ||Ω₊⁰(Q,R)||op≤4D||Q||op when 0≤R≤Q. To see it against a unit traceless Hermitian test move the anticommutator onto the test and A by cyclicity and condition on A for the other covariance op bound. On a pair use the matched direct-sum inner product and sum the two same-field norms; its dual trace term respects the individual traceless tests. Its physical row variance satisfies v(Ω₊⁰(Q,R))≤C D²: for the full Jordan field (AB+BA)²≤2(BA²B+AB²A), and then subtract the scalar with another squared triangle, using E tr(AB)²≤C D². In particular after (8) these nonzero traceless directions may be renormalized while quantifying their resulting diffuse cap.

For R=Q the new exact geometry-only traceless Jordan covariance is stationary to the same squared scale before normalization: h(Ω₊⁰(Q,Q))≤C D h(Q). Couple two independent Gaussian pairs by their respective square roots before and after each true label. The squared bilinear difference is bounded by C D times the leaf squared differences, using the untouched independent Gaussian in each cross term and that removal of the scalar is a contraction. Then apply the rectangular coupling inequality ONCE, as on the Lie side. More generally h(Ω₊⁰(Q,R))≤C[v(R)h(Q)+v(Q)h(R)] without assuming h(R) is small.

For the actual X_j or the chosen marginal Q_x forced under the extensive broad-square opposite-fibre hypothesis, use SHA256 5042ca51b5bc0e5aa2a71260735fa4e7438019ff86795e37e3da39304ca10bc9 and its raw common-geometry inputs: diffuse cap N^(−ε*+o), bounded D, h≤N^(−1+2θ). For the separately defined nonlinear Z in 230c8e4f and its 6d84da85 short restart, the cap and variance persist and h≤N^−c for a fixed c>0. For either, all sublaws with w≫max(log(2N)||Q||op, log(2N)√(D h(Q))) produce at least c w²/log(2N) of true **traceless** Jordan mass. For w=N^−o from below, normalization gives an output field of effective rank ≥N^(ε*−o) by its cap; for R=Q it also remains genuinely nearly stationary. The independent auxiliary generators are tested on actual physical matrices; the original spectrum is not replaced by a Gaussian law. Unlike a Lie commutator, the traceless Jordan product is not a derivative of the simultaneous physical group action. No low Ward cost, containment in the preexisting native frame cutoff, or Loewner selfdomination of these Jordan outputs has been inferred. Without a bridge at this last point neither actual paired rank o(N), terminal signed closure nor the fixed-time unmarked BGS limit follows.
