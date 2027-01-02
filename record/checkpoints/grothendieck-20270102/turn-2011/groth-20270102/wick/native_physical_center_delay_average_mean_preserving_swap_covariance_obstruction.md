# Physical center/delay averaging with exact scalar retention: a mean-preserving swap-frame obstruction

**Native scalar-scope clarification and exact finite theorem.** Actual deep first-entry deletion (7e21bfee/afbfb375/926c1438) is uniform in the prescribed moving-ball center, and allowed independent proportional target delays preserve the same scalar product with the original clocks (e24fca68/db8c8f0e). Therefore averaging those scalar equalities over all physical Weyl center translations, or over the admissible delays, is legitimate. However the scalar equality after summing histories is a **product of marked means**, not a matched quadratic moment of the individual marks. Here show an exact quantitative structural obstruction: any average of trace-normalized positive product operators preserving that scalar mean remains a unit-size distance from commuting with right swap on its invariant two-dimensional compression, even if individual history effects have rank one. This includes arbitrary independent physical center translations, unitary conjugations and delays, and the actual positive quantum entry POVM resolution. A genuinely entangled/complex phase frame or evaluation of a signed covariance is necessary; a complete frame cannot be substituted for the actual scalar by positive averaging alone.

No claim that the actual scalar cubic is nonreal or that a complex half-action mechanism is impossible is made. The corrected complex selected parity probes already constructed are consistent with this obstruction.

## 1. What is legitimately invariant under averaging

For each fixed prescribed center c, the actual signed scalar source first-entry retention gives the original signed source trace to arbitrary inverse powers, and the two target windows at the allowed initial locations/delays give its original marked total-clock trace to the same accuracy. Geometric equality blocks are subtracted before retention as in afbfb375; averaging uniformly over c and admissible delays preserves the estimates, because uniformity in moving center and the finitely many clean stretches is already part of those signed deletion results. This does not require the discrete grid average of the analytic classical bump to be exactly constant.

An additional elementary scalar freedom illustrates the distinction: for a continuous uniform center c on the torus, any translated positive bump g_c has ∫ g_c(x) dc=a=∫g independent of each x. Thus the independent normalized one-hit averages recover an unmarked scalar trace pointwise before summing roots, even for Planck-sized bump. For two roots,

    a^-2 ∫∫ g_c(x)g_d(y) dc dd =1,

whereas the same-center average a^-2∫g_c(x)g_c(y)dc is a localized convolution in x−y, not one. Independent centers preserve the scalar but do not impose a common chart encounter; matched centers impose contact at the cost of changing the weighting. The actual history deletion retains a common center by summing separate first-entry histories, not by inserting a simultaneous same-center diagonal event. These are different operations.

On the quantum side of 926c, after summing all chronological histories at each fixed center, the aligned test is I+arbitrarily small norm error. In d3c54f33 the positive first-entry effects E_a sum to E=I−D^{*ℓ}D^ℓ, and in e24fca68 their independently delayed aligned effect W_T is I+C_T−H_T with ||C_T||≤2ℓ/T=o(1), ||H_T||≤ε². Hence the final unmarked source/target tests are identity regardless of center/delay, up to their stated small errors. Weyl translation conjugation fixes identity exactly. No physical center average can turn this already summed test into another operator.

A frame average instead pairs individual selected marks by the same label, discarding the off-diagonal cross terms in the product of history sums. Such a covariance change is not justified by exact scalar retention. The next sections make this quantitative independently of any spectral law.

## 2. Positive product mean-preserving frame: exact two-dimensional compression

Let H=C^N, tensor matrix Hilbert space K=HS(H⊗H) with ordinary HS inner product, S=Swap on H⊗H, J right multiplication by S. J is a Hermitian unitary involution. Define unit vectors

    e=I_(H⊗H)/N,     s=S/N,      ⟨e,s⟩=1/N=:γ,

so span{e,s} is J-invariant, J e=s, J s=e.

For any nonzero PSD one-shore operators A,B, allow arbitrary independent conjugations by Weyl translations, physical time delays U^t,U^u, or any other unitaries; call the resulting operators A',B'. Normalize the tensor product as

    Y = N (A'⊗B')/[Tr A' Tr B'].

Then the exact scalar overlaps are

    ⟨e,Y⟩=1,
    t(Y):=⟨s,Y⟩=Tr(A' B')/(Tr A' Tr B') ∈ [0,1].            (2)

Positivity of the trace of the product is exact for PSD operators, and Tr(A'B')≤Tr A' Tr B'. Also

    t(Y) ≤ [r_eff(A) r_eff(B)]^-1/2,
    r_eff(A)=(Tr A)^2/Tr(A²),

by HS Cauchy, with effective rank invariant under all such unitary conjugations. Thus for broad positive apertures with true trace fraction a≫1/N and bounded 0≤C≤I, r_eff(C)≥Tr C=Na≫1, so t(Y)=o(1) uniformly every physical center/delay choice. This rank argument alone already rules out the desired commuting frame for bare broad apertures.

The stronger statement does not require broad rank for individual histories. Let Y be any random normalized positive product as above, with finite second moments (if the entire frame moment is unbounded, it cannot supply a bounded commuting frame anyway). Suppose the averaging preserves the scalar mean in the operator sense

    E Y=e                                               (or ||E Y−e||_HS=o(1)).      (3)

This is the actual mean for an exact independent positive identity resolution, irrespective of how low-rank its components are. Then by (2),(3),

    E t=γ       (or γ+o(1)),       E t²≤E t=o(1).

Let P=E |Y><Y| be the positive frame operator on K and compress to J-invariant span{e,s}. In its orthonormal basis e and d=(s−γ e)/sqrt(1−γ²), the compressed Y-coordinate is

    (1, (t−γ)/sqrt(1−γ²)),

real, second coordinate mean-square o(1). Therefore the compressed P tends in 2×2 operator norm to diag(1,0), independently of any uncontrolled frame mass in its orthogonal complement. In that same basis

    J = [[γ,sqrt(1−γ²)], [sqrt(1−γ²),−γ]].

Since compression commutes with J on this span, the actual full commutator obeys

    ||[P,J]||op ≥ 1−o(1).                                  (4)

Indeed the commutator of diag(1,0) with the displayed matrix has norms sqrt(1−γ²)→1; the 2×2 compression error tends to zero. This is not a trace-level or averaged-HS substitution for the scalar. It is an obstruction to the proposed actual physical average making its *matched frame moment* approximately swap commuting, even allowing independent delays and centers. It holds for arbitrary choices of positive product effects compatible with (3), not only the common translated bare aperture.

## 3. Application to actual positive entry POVM and center/delay mixtures

For each fixed physical aperture center the actual E_a≥0 of d3c54f33 sum to E=I−D^{*ℓ}D^ℓ with ||D^ℓ||=ε=O(N^-B). Choose history a on one shore with probability Tr E_a/Tr E, and independently b on the other (apertures and their centers may differ). Zero-trace effects get probability zero. Use Y normalized as in §2 for these chosen effects. Conditional on the centers, the mean is exactly

    E_history Y = N (E_1⊗E_2)/(Tr E_1 Tr E_2),

where independent allowed conjugations/delays of the whole respective resolutions merely conjugate E_1,E_2. Both differ from I in op by ε², so this mean differs from e in ordinary HS by O(ε²). Its t-mean is ≤N/[N²(1−ε²)^2]=O(1/N) also directly from 0≤E_i≤I. Rank assumptions on individual E_a are unnecessary. Averaging over arbitrary center mixtures and independent delays preserves these uniform estimates.

For the independently delayed aligned positive resolution of e24fca68, replace E_i by the positive W_{T,i}=I+C_{T,i}−H_{T,i}. It has ||W_{T,i}−I||op=o(1), Tr W_{T,i}=N(1+o(1)), and the same conditional mean-preserving argument gives HS mean e+o(1), indeed E t=O(1/N) via positive trace Cauchy and uniform operator norms. Thus (4) applies even after the rigorous proportional-delay annihilation of the balanced quantum history defect. That result removed a difference between two legitimate summed clock schedules, not the covariance between individual product marks.

In particular **even an ensemble of rank-one Planck coherent projectors at independently sampled centers** satisfies the obstruction if used to preserve the scalar mean. For coherent tight frame Σ_c P_c=N I, uniform independent c,d give E Y=e, t=|<ψ_c,ψ_d>|² and E t=1/N exactly; t²≤t. The matched same-center choice P_c⊗P_c instead has t=1 and is entirely swap symmetric. Its mean is supported in the symmetric tensor sector and is not e (indeed ⟨s,EY⟩=1 vs γ). Thus the very rank-one mechanism making individual same-center cubic readouts real changes the scalar mean. Deep physical hole retention does not authorize that changed pairing.

## 4. General covariance necessity, including genuinely entangled marks

For any random HS marks with E Y=e, set P=E |Y><Y| and C=P−|e><e|≥0. If P commutes exactly with J, its off-diagonal element in the normalized parity basis e_±=(e±s)/sqrt[2(1±γ)] is zero. But the corresponding |e><e| off-diagonal has magnitude ½sqrt(1−γ²). Therefore PSD C has

    Tr C ≥ 2 |⟨e_+, C e_-⟩| = sqrt(1−γ²).                (5)

This is order-one covariance in the very normalization in which the scalar identity mark has norm one. A perfect commuting frame preserving the scalar mean cannot have negligible covariance. If additionally ⟨e,Y⟩=1 for every sample (e.g. trace-normalized positive marks), then C e=0, P e=e. Commutation implies P s=s and hence

    ⟨s,Cs⟩=1−γ²,        E |⟨s,Y⟩|²=1.                  (6)

If Y≥0 on H⊗H with Tr Y=N (genuinely entangled positive marks allowed), t=⟨s,Y⟩ is real and lies in [-1,1]. Thus exact (6) requires t=+1 or −1 almost surely. By positivity these mark operators are wholly supported in the corresponding symmetric or antisymmetric Hilbert tensor sectors: trace against the complementary sector vanishes and so do its positive operator columns/rows. Their probabilities must be (1+γ)/2 and (1−γ)/2, respectively, from E t=γ. Positive product marks cannot supply negative parity.

Such an entangled positive frame can indeed preserve the identity mean: take normalized parity projections Y_±=N P_±/rank(P_±) with probabilities rank(P_±)/N². But then matching its frame moment does not evaluate the scalar product of means. For source a(Y)=Tr(Y A_src) and target b(Y)=Tr(Y Swap A_src), parity relation gives b(Y_±)=±a(Y_±), so matched moment is real while the scalar orientation is proportional to the cross-parity covariance of a(Y_+) and a(Y_-). It is exactly the missing exceptional contraction, not inferred from parity of the frame.

## 5. Physical implication and exact limits

The genuine phase-corrected local and macro selected parity mechanisms of a982c135/8bd6118a avoid this positive-product obstruction through complex or entangled probes, but do not supply a mean-preserving **scalar cross-covariance identity** for the original independent first-entry histories. Any physical center average preserving the scalar must preserve the product of means; replacing it by a commuting frame contraction requires controlling the signed covariance represented by C. Equation (5) shows it is not small merely by frame normalization, and (4) proves that the actual positive product history/center/delay approach cannot even make that frame commute on its identity/swap compression.

The theorem is a structural obstruction uniform over the actual physical averaging liberties, not only a fixed subgroup or a single aperture. It does NOT prove that the specific native covariance has nonzero signed scalar contribution; it may still cancel by genuine dynamics. Nor does it rule out an oscillatory/entangled phase frame with a separate exact scalar compensation identity. The unweighted scalar mixed cubic, canonical J₂ and Sine₂ remain open.
