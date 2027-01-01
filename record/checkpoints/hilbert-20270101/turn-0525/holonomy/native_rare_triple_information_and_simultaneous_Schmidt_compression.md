# A clipping-resistant native frame forces macroscopic physical information and survives a simultaneous three-cut quantum compression

**Conclusion.** The entropy criterion below allows physical pair purities to grow without any bound: sublogarithmic pair mutual information on one complementary split already suffices for the actual rare nonlinear curvature clipping. If it fails, one and the same genuine near-horizontal frame can be replaced, on the resistant bases, by an isometric frame of comparable rank **simultaneously** having low Schmidt nuclear norm across all three edges of a genuinely occupied rare triple. The observed rare triple, the individual native winding/Ward accuracies and the passive logical dimension survive the selection. The new frame must still carry the signed rare long-rectangle charge spread across polynomially many true physical cells. This does not identify a proxy base or a posterior readout with physical chronology.

## 1. An entropic alternative with no purity-tail assumption

Use the nuclear-calibrated N^.45 physical D_R, optimized p=p(x), T and true positive one-slot M_i=min(1,(|D_{R,i}|/T)²) from c65bbd0e… and df8a0ef2…. They have tr_N M_i≤C p, p polynomially small with inf p≥N^(-O(10^-8)), in particular p≫N^(-1/4). Let ψ=ψ_x be the normalized isometric four-site r-frame purification including its passive logical reference. For its fixed genuine broad h write δ_x=E||(R_h−I)ψ||², ∫δ_x dν≤N^(-1+o(1)). The all-base one-body design has op error ≤N^-2 for effects, in each signed representation. Set d=N². For a pair S=ij of three distinct occupied sites write ρ_S for its physical marginal and

    T_S=E_h [Ad(h_i)M_i ⊗ Ad(h_j)M_j],   τ=⟨M_i M_j M_k⟩.

The *same* label is used at both sites. Then T_S≤C₀pI by dropping the other effect before the genuine one-copy first moment, and tr_d(T_S)≤C₁p² exactly by product trace. Also √τ≤√(Tr ρ_S T_S)+√δ_x by the state vector triangle and averaging. With X=T_S/(C₀p), t=log(1/p), we have tr_d exp(tX)≤1+(exp(t)−1)tr_d X≤C₂, by scalar convexity on [0,1]. Gibbs' elementary variational bound (nonnegativity of the relative entropy to exp(tX)/Tr exp(tX)) consequently gives

    τ/p ≤ C[δ_x/p + {log d−S(ρ_S)+1}/log(1/p)].                                (1)

Here von Neumann entropy uses natural logarithms. The entropy deficit equals I(i:j)+[log N−S(ρ_i)]+[log N−S(ρ_j)]. On bases with δ_x≤N^(-3/4), each bracket is o(1), from the genuine single-leg square-root/trace flatness and finite entropy continuity. The exceptional ν-mass is N^(-1/4+o(1))=o(∫p). Hence it suffices for genuine odd spectral clipping at relative squared error o(1) that, on one complementary split A|B (which can even depend measurably on x),

    ∫ p [I(A₁:A₂)+I(B₁:B₂)]/log(1/p) dν = o(∫p dν).                            (2)

Every triple contains one of those two pair edges. For example, with a common polynomially rare p, a sum of mutual informations o(log N) suffices even in the presence of arbitrarily spiky pair purities. A vanishing trace entropy deficit is not required. The previous coarea scalar Ward estimate supplies the little-o old term ∫ω_x²/T². For a common threshold one may use T_*(0)/4 and its common p_* following 40c9d8df… §1.

Conversely, if the actual odd-clipped squared Ward defect is ≥c∫p along a subsequence, the genuine sum of triple probabilities is ≥c'∫p. On good bases τ≤C p by the same bound on T_S. With μ=p dν/(∫p), some **fixed** triple i,j,k therefore has, on a set G of μ-measure ≥c'', simultaneously δ_x≤N^(-3/4) and τ≥b p for a fixed b>0. Every one of its three physical pairs obeys I(i:j)≥c_b log(1/p)−C there, not only a purity tail. With a common threshold G has uniformly positive ν-measure. For a varying p the statement here is weighted: no lower bound independent of N for ν(G) is asserted.

## 2. A single physical contraction simultaneously trims the three Schmidt cuts, without losing the triple or any gate order

Fix the triple on G. Let e={ij,jk,ki} be its three physical pair cuts; for each S∈e write X_S(v) for the ordinary rectangular reshaping of the *whole* vector v between physical pair S and all its other sites including R. Define ζ as the unique minimizer over all such complex vectors (as a real Hilbert space) of

    (1/2)||v−ψ||² + t Σ_{S∈e} ||X_S(v)||_* ,       t=a/(N√p),                     (3)

where ||·||_* is the unnormalized nuclear norm and a>0 will be a sufficiently small fixed constant depending on b and the single-leg mean constants. This is a joint minimizer, not three unrelated truncations on possibly overlapping cuts. Comparison with v=0 gives

    Σ_{S∈e} ||X_S(ζ)||_* ≤ 1/(2t).                                               (4)

The proximal mapping of (3) is 1-Lipschitz in Hilbert norm: the optimality condition is ψ−ζ in the subgradient of the penalty, and monotonicity of that subgradient followed by Cauchy–Schwarz proves the Lipschitz bound between two inputs. The map commutes with arbitrary tensor products of four single-slot physical unitaries and a logical unitary, since all three nuclear norms are invariant under those products. Thus for **each** true product winding R_g,

    ||(R_g−I)ζ||≤||(R_g−I)ψ||.                                                   (5)

The same is true with a possibly signed local-sum Hermitian generator J(D) on the vectors in place of R_g−I: apply (5) to exp(isJ(D)) (a product), divide by |s| and let s→0. No rare-event effect or eigenvalue is assumed to commute with a winding.

Two other facts about the joint optimum are essential. First, ψ−ζ=t Σ_S v_S, where ||X_S(v_S)||op≤1 separately for its own S. Second, ζ=Kψ for **one** positive contraction K acting only on the physical four sites, hence Tr_phys |ζ⟩⟨ζ|≤I_R/r. To verify both without guessing the subgradient on a singular rectangular matrix, regularize each norm by

    Φ_ε(X)=Tr[sqrt(XX*+ε² I_d)−ε I_d].

It is convex as the sum of a convex, nondecreasing function sqrt(s²+ε²)−ε of the singular values (or subtract a constant from the nuclear norm of the concatenation [X, εI_d]). Its real gradient is (XX*+ε²I)^(-1/2)X, by trace differentiation. At the smoothed minimizer ζ_ε each gradient has reshaped op norm ≤1, and its action is exactly A_S ζ_ε with A_S=(ρ_S^{ζ_ε}+ε²I)^(-1/2)≥0 on physical pair S only. Thus

    ζ_ε=(I+t Σ_S A_S)^(-1) ψ,

a positive physical contraction even though the three A_S on overlapping pairs do not commute. Uniform convergence of the objectives, since |Φ_ε(X)−||X||_*|≤d ε, gives ζ_ε→ζ by strong convexity. Compactness at each fixed N supplies limiting gradients and a limiting physical contraction with the two asserted properties. No uniform ε versus N limit is needed. The minimizer is continuous in ψ,t>0; finite-dimensional spectral selections below may be made measurably.

Let Q=M_i M_j M_k. For S=ij (and either other edge), dropping the third contraction on the complementary side of the reshaping gives

    ||√Q v_S||² ≤ Tr[(M_i⊗M_j)X_S(v_S)X_S(v_S)*] ≤ Tr(M_i⊗M_j) ≤ C² N²p².

Consequently ||√Q(ψ−ζ)||≤3Ca√p. Choose a so this is ≤√(bp)/4. Now ||√Qζ||²≥9bp/16, at the *original* triple of the actual true observable and original base. The norm η=||ζ||² cannot itself be just O(p): use Q≤M_i, the genuine broad one-design and (5) to get ||√M_i ζ||≤√(C₀pη)+√δ_x. As δ_x=o(p), η≥c_b>0. Thus the normalized ζ has genuine rare triple occupancy ≳p, preserves the native per-gate and per-generator errors up to a constant, and has, simultaneously on all three edges,

    S_(1/2)(ρ_S^{ζ/||ζ||})=2 log ||X_S(ζ/||ζ||)||_* ≤ log(C_b N²p).              (6)

In particular, on each of these edges all but ε of the normalized Schmidt mass fit in rank C_b N²p/ε, for any 0<ε<1, by the sorted-singular-value tail bound Σ_{a>k}s_a²≤(Σ s_a)²/k. They are the edge marginals of this very same vector. Formula (6) does not give a new single projection onto three exactly sparse, noncommuting supports.

## 3. Restoring a comparable **isometric** logical rank on the same true bases

Write ζ=(KF⊗I)Ω_r in canonical purification notation, with F the original isometry. The logical Gram G=F*K²F≤I has tr_r G=η≥c_b. For Q_low=1_{G<u} use its transpose on R and call the resulting subvector ζ_low, so ||ζ_low||²≤u. All gates commute with the logical mask. As above, for every x∈G (the base set; distinguished from the matrix G), ||√Q ζ_low||≤√(C₀ p u)+√δ_x. Choose fixed u>0 sufficiently small. Since the complementary logical masks are orthogonal even after √Q, the high subvector still has triple weight ≥c_b' p. Its logical rank k≥(η−u)r≥c_b''r.

On that high subspace right-multiply KF by the inverse square root of G, which is bounded by u^(-1/2). This yields an isometry F' with k columns. On its normalized Choi vector ψ', each genuine per-gate or local-generator norm is at most (r/(ku))^(1/2) times the norm for ζ as these logical operators commute with the physical tests. The unweighted new triple weight is ≥(r/k) times the old high weight, since G^(-1)≥I there and the compressed positive logical triple matrix can be traced against it. Its three Schmidt nuclear norms increase by at most (r/(ku))^(1/2), since the bounded inverse logical filter acts on the complement of each pair. The isometry thus preserves (5) up to a b-dependent constant, the physical triple ≳p, and (6). If a fixed rank is needed across G, choose k'=floor(c_b''' r)≥1 in the extensive regime (c_b''' smaller than the preceding bound) and retain the k' columns with greatest individual true triple expectation in a Gram eigenbasis. The mean rare expectation cannot decrease; all norm and nuclear estimates cost only an additional uniform constant. No subset depending on the subsequently tested winding was used. This step matters: a vector construction that left only a single logical direction would not be a converse for an extensive native frame.

## 4. Native long-cell charge survives on this same compressed system

On these very ψ', for the true two long N^(3/8) windings of dafa0e15… (and their two physical slots), integrated squared gate losses over the selected G with the *original ν* are still ≤C_b N^(-1+o(1)) apiece by (5); the broad-word bound also survives. In the common-p case G has positive ν-measure, so the normalized restriction still has the original integrated Heisenberg rate. Its one-slot marginals are within integrated trace distance O_b(N^(-1/2+o(1))) of I/N by the all-base broad diamond estimate and contraction. The actual long-current theorem therefore applies on this same restriction: the genuine smooth signed charge is O_b(N^(-.12)) per ordered cell (integrated supremum), the total sharp individual signed charge is s_i+o(1), and the smooth-to-sharp discrepancy in total variation is o(1). The stronger physical/quantum-list estimate in 26b6063e… also applies because logical passivity and pointwise isometry were retained. Thus rare triple clipping resistance forces an extensive family with both low three-cut quantum maximum entropy and a truly spread individual long-current charge, not merely a generic high-purity state. The N^(3/8) structural selector is **not** identified with the N^.45 spectral M_i. For varying p, the unnormalized integrated gate bounds over G still hold; one may normalize by ν(G) only while carrying the corresponding loss. A common threshold is explicitly available by 40c9d8df….

The compressed states would still have to evade the native primitive Bott compact-invariant estimate (40c9d8df… §2) at its tested fixed fibers: a state within squared distance o(p) of that compact invariant sector, with the established exceptional-summand and one-body errors, cannot carry the retained true triple ≳p. This is a genuine necessary native joint structure, not an unconditional approximate group inverse. No claim that bounded entropy loss entails Haar mixing, that the two different Wilson rectangles agree, or that r=o(N), F₂ or Sine₂ is established.
