# Intrinsic independent circular phases and robust all-order spatial interaction modes of the literal native map

**Native theorem, not an ensemble and not microscopic BGS.** Let the original U_N, N=41^n, tau=10^-80, zero characteristic, be unchanged. Write Y_m(x)=sqrt(N)(U_N^m)_{xx}, x uniform on the physical position coordinates. We prove:
* At every sufficiently large fixed clock, **every** pair of distinct true diagonal branch actions differs by a nonaffine real analytic function (not just absence of integer-affine aliasing). There is a uniform real normalized curvature-defect bound for all sufficiently late clocks.
* For every finite family of distinct clocks m_j=2^{k_j}≥m_*, the joint empirical law of the actual Y_m, along every subsequence, is invariant under **independent** p_m-th root rotations in its separate complex coordinates, where p_m=a_{m/2}. In particular all mixed spatial complex moments with some occupation imbalance not divisible by p_m vanish in the dimension-first limit. This includes genuine many-clock and high-degree combinations, not just covariance. The corresponding unit phases Y_m/|Y_m| are defined except on a set of grid fraction tending zero. There are deterministic families of increasingly many fixed-during-stage late clocks, all tending to infinity, such that their joint unit-phase law approaches product Haar on the growing torus in bounded-Lipschitz distance. The only randomness here is the one uniform **physical position** used to read the actual diagonal vector, not the spectral origin, a perturbed operator, or random coefficients.
* For every fixed positive retained position density and every fixed degree r, there is a growing number of robust positive singular modes of the actual **centered stationary tensor interaction**: with C=M-J (M_{xi}=|psi_i(x)|², J=11^T/N), its degree-r row feature map is F_r[x,(i_1,...,i_r)]=prod_l C_{x i_l}. There are K_N→∞ and at least binom(K_N+r-1,r) eigenvalues of (CC^T)^{∘r}, restricted to **any** retained position subset of density ≥delta, at least N^{1-2r}/log N eventually. Repeated spectral slots are allowed in this tensor. This is a quantitative rank hierarchy at its displayed scale, not a bulk lower bound on the ordinary linear B_c=CC^T, not the Hadamard power M^{∘r}, and not a spectral local law. Degree one is a robust erasure strengthening of earlier growing linear rank.

The new theorem controls phase symmetry and multivariate polynomial nondegeneracy of actual spatial short-flight returns without asserting Gaussian radial moments or all integer branch relations absent.

## 1. Uniform nonaffine separation: use whichever true endpoint displacement is larger

Use the exact action and slope setup in independently audited efd9a133, 06039d8c, 9f7b2a66 and 1a386d0c, with t=10^-80/(2π), L=[[3,-4],[-2,3]], λ=3+2√2. In particular exact output/input slopes s_u^{(m)},s_s^{(m)} satisfy the C¹ expansion in efd9a133 §§1–2,

    s_v^{(m)}(z)=w_v+t h_v(z)+E_{m,v}(z),
    ||E_{m,v}||_{C¹} ≤ 10²⁷ |t|^(3/2)+C .6^(m-1),

where w_u=-1/√2,w_s=1/√2,

    h_u(z)=Σ_{j≥0} λ^(-2j) a_uu(L^-j z),
    h_s(z)=-Σ_{j≥1} λ^(-2j) a_ss(L^j z).

Their C^{1,1/2} norms are ≤10¹⁰; the sum of absolute Fourier coefficients of both ∂_p h_v is ≤10⁹, as detailed in efd9a133 §4. The actual folded symbol is the one in 911a83d5 §1, with |a_(8,±1)|=1/800, Re a_(7,0)=.45 (the sin term only contributes an imaginary coefficient), frequencies |k|≤9, l=0 or ±1. These estimates are at the actual literal coupling.

For two distinct branches of the same sufficiently large m, use independent integer deck adjustments of input and output momentum differences D_s(q), D_u(q) so that both at q=0 lie in [-1/2,1/2]. Set S=|D_s(0)|+|D_u(0)|>0, which follows from strictly monotone cyclic terminal momenta. No relation between these two adjustments is imposed. The real form of 1a386d0c §§1–2 gives, for the two true vertical multipliers B,Btilde,

    |Δ(1/B)|≤C |t| (√8/4)^m (|D_s|+|D_u|).                         (1)

Indeed at intermediate date j compare torus lifts by either end: d_j≤min(8^j |D_s|, 8^(m-j)|D_u|). The multiplier log contrast is controlled by |t|Σ d_j through the projective slope recurrence (contraction ≤1/16); each |B|≥3*4^(m-1). This works with arbitrary independent endpoint deck adjustments, not just an integer affine phase hypothesis. Exact endpoint derivative identities are

    p_in'=s_s^{(m)}+1/B,   p_out'=s_u^{(m)}−1/B.

Thus for Δφ the actual branch-action difference,

    Δφ''=Δs_u^{(m)}−Δs_s^{(m)}−2Δ(1/B).                             (2)

Fix R=10²² once and for all, and take m≥m_* sufficiently large that the C¹ exponential slope errors are ≤10^-14|t|, the coefficient C(√8/4)^m in (1) is ≤10^-14, and |1/B|,|1/Btilde|≤|t|. All thresholds are independent of labels. On [0,R], the uniform slope derivative cap from the displayed C¹ expansion is ≤2·10¹⁰|t|. The exact endpoint difference equations imply |D_s'|+|D_u'|≤3·10¹⁰ |t|(|D_s|+|D_u|). Hence their sum of absolute values is ≤2S and |D_v(q)−D_v(0)|≤6·10¹⁰|t| R S. The first-branch momentum p_v(q) differs from its affine approximation p_v(0)+w_v q by at most 3·10¹⁰|t|R.

After dividing (2) by t, replace the slopes by h_u,h_s and use the exact finite difference along p. The C¹ errors cost at most 2(10²⁷ sqrt(|t|)+10^-14)S, reciprocal error ≤4·10^-14 S. Replacing D_v(q) by D_v(0) costs at most 2·10¹⁰·6·10¹⁰|t|R S. For replacing p_v(q) by its affine approximation, write the finite difference as integral of ∂_p h_v along the vertical increment: its half-Hölder bound costs ≤10¹⁰ sqrt(3·10¹⁰|t|R) S. At |t|=10^-80/(2π) the entire error is <10^-12 S. Thus uniformly on [0,R],

    | Δφ''(q)/t − (G_u(q)−G_s(q)) | <10^-12 S,                      (3)
    G_v(q)=h_v(q,p_v(0)+w_v q+D_v(0))−h_v(q,p_v(0)+w_v q).

Both endpoint differences are allowed to have either sign or be zero.

**Terminal-large case:** |D_u(0)|≥10^-11|D_s(0)|. The unique largest momentum-sensitive terminal frequency ν=8+1/√2 in G_u (j=0 in h_u) has coefficient modulus at least

    (1/800)(2πν)^2 |e^(-2πi D_u(0))−1| ≥ 11 |D_u(0)|.

Every other terminal momentum frequency is separated by ≥1, and all j≥1 terms in h_u or h_s have frequencies ≤(9+1)/λ<2. The sum of absolute coefficients of G_u,G_s together is ≤10⁹ S (use their ∂_p Fourier bound). Integrating against e^(-2πiνq)/R leaves total leakage <10^-13 S. The selected coefficient is >10^-10 S, so by (3) Δφ'' cannot vanish identically.

**Input-large case:** |D_u(0)|<10^-11|D_s(0)|. Now ||G_u||∞≤10⁹ |D_u(0)|<.01 |D_s(0)|. Isolate in G_s its j=1 frequencies ν_1=(8+1/√2)/λ and ν_2=7/λ, respectively from original (k,l)=(8,1) and (7,0) on the stable direction. The corresponding vertical Fourier multipliers after L are -29 and -28. At each of these frequencies the coefficient has modulus respectively

    λ^-2 |a_(8,1)| (2π(8+1/√2))² |e^(-2πi29D_s(0))−1|,
    λ^-2 |a_(7,0)| (2π*7)² |e^(-2πi28D_s(0))−1|.

Each prefactor exceeds .08. Since the multipliers differ by one, the triangle bound on the two unit-circle phases gives max of the displayed chord moduli ≥ |e^(2πiD_s(0))−1|/2 ≥2|D_s(0)|. At least one coefficient is therefore ≥.16 |D_s(0)|. These j=1 frequencies are distinct from every other j=1 frequency by ≥.04 (minimum gap of the underlying k+l/√2 frequencies is at least 1−1/√2, then divide by λ<6). Every j≥2 frequency has magnitude ≤10/λ²<.4, so neither selected frequency has any j≥2 coincidence. Projection of the corresponding G_s frequency on [0,R] leaves total leakage ≤10⁹ S/(π*.04 R)<10^-12 S. After the ≤.01|D_s| terminal contribution and (3), a positive ≥.1|D_s| remains. Again no affine difference.

Both cases actually prove a uniform real curvature separation sup_[0,R]|Δφ''|≥10^-11 |t| S, after decreasing the harmless constant if desired. The lower bound does not divide by the smaller endpoint displacement. It supplies **no real-affine difference**, uniformly for all sufficiently large fixed m. Between distinct clocks this follows already from exact bare quadratic curvature differences and periodic corrections (06039d8c). A single action is itself nonaffine by its nonzero bare curvature.

## 2. Exact joint coset description of the actual fixed-flight spatial fields

For a fixed finite collection of clocks and their finitely many actual branches, write the exact leading normalized physical diagonals, by the audited actual open contour and comb formula, as

    Y_m(x)=ζ_N^m Σ_l A_(m,l)(q) exp(2πi N φ_(m,l)(q))+o(1),   q=x/N,

uniformly on the grid, with common unit phase ζ_N^m (a common unit factor for each clock is enough), and positive smooth A_(m,l)=|B_m|^-1/2. All quantities are actual; no random-phase replacement is assumed.

Index all branches by a finite index set I. For w∈Z^I define φ_w=Σ_i w_i φ_i and the subgroup

    Λ = {w∈Z^I : φ_w' is a constant integer on R}.
    T = {z∈(S¹)^I : z^w=1 for all w∈Λ}.

Define z_N=(exp(2πiN φ_i(0)))_i. Along any subsequence extract a further one with z_N→z and common prefactors convergent. Then the joint law of (q,(exp(2πiN φ_i(q)))_i) on the uniform grid converges to Lebesgue on [0,1] times Haar on zT. To prove this, test continuous functions of q times a Laurent character w. For w∈Λ the character is exactly constant z_N^w at every grid point. Otherwise the analytic phase φ_w has nonconstant derivative, or derivative a noninteger constant. In the first case the fixed-clock discrete oscillation argument applies: the finitely many potentially integer derivative levels have isolated zeros on [0,1] unless identically constant; discard small neighborhoods and sum by parts on the complement, then send the neighborhoods to zero. In the second case the adjacent ratio is a fixed unit complex number different from one; elementary Abel summation gives convergence to zero. Continuous q weights follow by uniform piecewise smooth approximation. Laurent polynomial approximation on the torus establishes the joint law, including a possibly disconnected T.

A useful structural consequence of §1 is that the characters corresponding to any two *different individual branches* (also to a branch and the trivial character) stay distinct on the identity component T^0: otherwise their ratio has finite order on T, since a closed subgroup of a finite torus has finitely many components (integer Smith normal form of Λ). Some positive integer multiple of their phase difference would then have constant integer derivative, an affine difference ruled out above. In particular for every q and every connected coset of T^0 making up zT, each nonempty linear combination of different branch characters with nonzero coefficients is a nonzero analytic trigonometric polynomial. It vanishes on a Haar-zero set by ordinary analytic zero-set uniqueness, or elementary induction on the dimension of T^0 for Laurent polynomials. Here all A_(m,l)(q)>0. Consequently each limiting raw Y_m is almost surely nonzero, and every nontrivial linear combination of any fixed collection of raw Y_m is nonzero almost surely. This includes multiplying by any fixed common prefactors. It follows that the fraction of exactly zero actual Y_m, or of |Y_m|≤u in the consecutive N→∞ then u↓0 limit, tends to zero. Compactness over the finite phase constants makes this assertion uniform over subsequences for the fixed clocks.

## 3. Pell curvature independence gives true many-clock circular occupation selection

Take m_j=2^{k_j}, k_j≥1, all sufficiently large. Write L^m=[[a_m,-b_m],[-b_m/2,a_m]]. For m=2r, a_m−1=b_r², b_m=2a_r b_r and a_r²−2(b_r/2)²=1. Hence the bare diagonal curvature

    κ_m=−2(a_m−1)/b_m=−b_r/a_r

is reduced with odd denominator p_m=a_r. The p_m along distinct powers of two are pairwise coprime: a_{2r}=2a_r²−1 gives residue -1 at the first subsequent doubling and 1 at each later one modulo a_r. Every branch φ shares this κ_m quadratic curvature plus its own affine part and bounded real periodic H_(m,l). For w∈Λ, bounded periodicity forces Σ_m κ_m c_m=0 with c_m=Σ_l w_(m,l). Multiplying by the product of p_m and reducing modulo each p_m proves

    p_m divides c_m for every m.                                    (4)

No claim is made that (4) exhausts Λ. But for any m and any ω with ω^{p_m}=1, simultaneous rotation of all branch characters of that clock by ω preserves every relation in Λ. Thus these independent finite cyclic rotations belong to T, and the pushforward coset law of the raw spatial complex Y_m is invariant under their independent actions. In particular for arbitrary fixed nonnegative exponents u_m,v_m, any mismatch u_m−v_m not divisible by p_m gives

    (1/N) Σ_x Π_m Y_m(x)^{u_m} conjugate(Y_m(x))^{v_m} →0.            (5)

This is valid along the entire tower, since every convergent subsequence of phase constants gives a coset with the symmetry. Fixed clock amplitudes are bounded so the polynomial expectations are continuous along extraction. It yields all unbalanced complex moments of degree below min p_m, not just two-field orthogonality. It neither evaluates balanced radial moments nor asserts a Gaussian law.

We may use unit phases because their limiting zeros have zero measure by §2. Choose any value for an actual exact zero (e.g. 1), whose grid fraction vanishes. For a fixed collection, the joint unit phase law on (S¹)^K becomes invariant asymptotically in bounded-Lipschitz distance under averaging over the independent cyclic group H=Π_m μ_(p_m), since all subsequential weak limits invariant. Averaging over H followed by independent circular jitters of width 2π/p_m gives exactly Haar on the whole torus, whatever the input phase law. In the Euclidean product metric this coupling costs at most 2π sqrt(Σ_m p_m^-2). At stage k prescribe K=k powers of two all sufficiently late such that all p_m≥k², and min m≥k. Choose a deterministic dimension threshold beyond which the finite-H symmetry error and fraction of any zeros are ≤1/k. Increase thresholds so stages tend to infinity on the original tower. Hence there exists a deterministic growing family with actual joint unit-phase law at bounded-Lipschitz distance ≤1/k+2π k^-3/2 from product Haar, using just the one uniform physical x. This is genuine independent phase information, potentially at an arbitrarily slow clock count; no independent random marks were introduced. The actual diagonal *moduli* may remain correlated.

## 4. Robust polynomial nondegeneracy and actual centered stationary interaction rank

Fix delta in (0,1], integer r≥1, and a finite set of K sufficiently late clocks as above, all p_m>r. Consider the D=binom(K+r-1,r) holomorphic monomials Y^u=Π_m Y_m^u_m with Σ u_m=r. Let B be any complex linear combination with coefficients of squared sum one.

On each of the connected cosets of T^0, every constituent field Y_m is a nonzero trigonometric polynomial by §2, so every monomial is nonzero almost everywhere. Moreover the character supports of any two monomials with different u are disjoint **on T^0**. Indeed a constituent character in the expanded monomial has total occupation u; if a character from a different u' coincides on T^0, some positive integer multiple of their ratio belongs to Λ. For that ratio to have affine phase even after a multiple, its bare quadratic curvature Σ κ_m(u_m−u'_m) must be zero. Reduced denominator coprimality and |u_m−u'_m|≤r<p_m then force u=u'. Thus this affine obstruction is stronger than requiring occupations of the multiple to be below p_m. It follows that B is a nonzero analytic trigonometric polynomial on *every* component, and its zero set has Haar measure zero for every fixed q. Fubini gives zero probability of B=0 under the joint limit q/coset law.

This zero-set property yields a uniform positive lower spatial norm of B on **every** set of at least delta N physical positions. If no such bound held eventually, extract a subsequence of coefficient vectors converging to a unit vector, phase constants converging, and sets S_N of density≥delta with grid-average of 1_S_N |B|²→0. By the uniform fixed-clock amplitude bound the coefficient convergence changes the fields uniformly by o(1). The actual values of B converge weakly by §2. For every ε>0, vanishing on S_N in mean square forces a grid fraction≥delta−o(1) with |B|≤ε. The closed-set portmanteau bound would give limiting probability ≥delta for |B|≤ε, for all ε; taking ε↓0 contradicts the zero-set result. Thus some c(delta,r,clock set)>0 gives, eventually and uniformly over masks and coefficients,

    (1/N) Σ_(x in S_N) |Σ_u b_u Π_m Y_m(x)^u_m|²
       ≥ c Σ_u |b_u|².                                               (6)

For the centered true diagonal returns replace Y_m by Y_m^c=sqrt(N)[(U_N^m)_{xx}−Tr(U_N^m)/N]. At fixed clocks the uniform difference between them could in principle be finite; in fact it tends to zero by the same joint coset law and branch-to-constant nonaffinity in §2: the mean of Y_m over x tends to zero. This also follows from the actual fixed-clock diagonal oscillation formula. Hence (6) persists for Y_m^c after decreasing c.

Put M intensity, C=M−J. With phase vector v_m=(z_i^m)_i, where z_i actual eigenvalues, C v_m=N^-1/2 Y_m^c exactly. For each occupancy u choose once an ordered multiset of r clocks and build v_u=⊗_{l=1}^r v_(m_l) in C^(N^r). The actual row feature F_r acts by

    F_r v_u=N^-r/2 Π_m (Y_m^c)^u_m.

The inputs have squared norm N^r. Any two distinct ordered multiset representatives differ on at least one slot; tensor input Gram normalized by N^r has a factor Tr(U_N^(m−m'))/N→0 in that slot (fixed distinct clocks, actual fixed-power trace bound). Therefore on this fixed family the input Gram is eventually ≤2 N^r I, injective. For any spatial mask S_N with density≥delta, (6) gives output Gram ≥c N^(1−r)I (raw Euclidean norm). The minmax principle now implies that restricted F_r has at least D singular values squared ≥(c/2) N^(1−2r). Its physical Gram is exactly

    F_r F_r*=(CC^T)^{∘r},

since independent ordered spectral slots were summed. At stage k choose K=k, p_m>r, and dimension threshold large enough for (6), the input bound, and (c/2)log N≥1. This yields the stated growing count with lower floor N^(1−2r)/log N for every allowed spatial mask, with no randomized deletions. The degree and mask density can also be chosen at each finite stage before its threshold; no uniform rate in r, delta or clock count follows.

**Boundary.** The product modes are polynomial interactions of *different spectral slots* combined at the same physical position. For r>1 they do not constitute linear stationary-intensity modes, and their natural rescaling here is explicitly weaker than a conjectural extensive Haar-type interaction eigenvalue floor. The native logarithmic linear rank 1a386d0c remains the strongest explicit unmasked linear count. Independent circular phases here describe diagonal fixed/slowly growing flights sampled by a physical position coordinate, not the spectrum sampled by one common angular origin; they do not evaluate the original J₂ or V_N. Further mixed, balanced moment evaluation would require genuine additional control of the relation lattice and its radial component.
