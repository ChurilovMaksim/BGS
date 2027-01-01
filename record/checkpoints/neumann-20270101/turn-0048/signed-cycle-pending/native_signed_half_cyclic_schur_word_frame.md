# The actual signed Half has a cyclic Schur–QR frame, closed column by column by the physical swap, and forces superpolynomial common-word probes

**Signed, rather than a static rank surrogate.** Use the exact full-fibre anti-return bridge 04f42149d3ec8cda649b9f629240b00deef1940384dfdcacf29d9d5bf38f9b0a and singular-rank companion be9393102c86c70d47304ef3b551f6f93bc29ca05ee5fdb773b0b8d6524fb0ea, raw a33680348b9178f5b6389ec20b84cd70714942f4, record/checkpoints/grothendieck-20270101/turn-1200/micro_universality/. Those sources use trace norm to bound the true swap-closed ordered product by a sufficient local singular-rank bound. Here the actual SIGNED trace itself has a coherent closed flag representation on a single anti-root orbit; no assumption on the number of near-unit singular values of any isolated block is made. Simplifying to a periodic invariant direction of the *unshifted* physical return would be false. No native Half o(N), primitive J₂ or Sine₂ is claimed.

## 1. Choice of true shift law and exact finite cyclic flag principle

On θ in the whole genuine finite anti-group at h∼N, let t₀=0<t₁<…<t_m=h, m≍h/(K₀log N), block lengths O(K₀log N), centers c_j, and source/target inter-fibre unitaries P_j,Q_j be exactly as in 04f42149. Use the same polynomially bounded true integer labels l and localized anti-root translations, with the opposite −l on the second physical fibre. One is free to use a mixture of any prescribed supported probability laws *and a fixed positive mass p₀ at zero*: Eq.(10) of 04f42149 is uniform on every tuple of supported labels, and its final anti-group Haar change of variables is an exact permutation for each tuple before passing to the average. A prescribed genuine word made of several labels is not automatically one allowed localized shift; include the primitive label marginals of fixed bounded-length words, paying their chronology later by the usual telescope. Their supports must fit the chosen polynomial height. The broad square may be enlarged by a fixed factor as previously. No gate or auxiliary shift is added to the physical dynamics. Let

    B_j(l)=Q_j G_(l,j) P_j,    A_j=E_l B_j(l),
    K_θ=Σ_θ A_(m−1)⋯A_0

on the full mixed traceless–traceless space of dimension D=(N²−1)². Here G_(l,j) is the true paired loop at its actual opposite center and Σ is the actual End-fibre swap. After the exact anti-group average this trace produces the signed physical F_(2h)−1 up to O(N^−C) for any prescribed fixed C; block lengths and heights as in the pinned source. All matrix identities below are finite and pointwise on the chosen θ, not a stronger statement that each unaveraged F equals Tr K.

Let λ_i be the eigenvalues of K with algebraic multiplicity and select any nonzero submultiset consisting of full Schur diagonal entries (partial multiplicity inside a repeated eigenvalue is allowed via an invariant flag). Reorder a complex unitary Schur decomposition so those entries come first. Write F_0 for the corresponding orthonormal columns, hence K F_0=F_0 T with T upper triangular with the chosen λ_i. Every A_j is injective on the range propagated from these columns since the full product is injective there. Perform ordinary reduced QR, no column pivoting and positive real diagonal, at EACH chronological block:

    A_j F_j=F_(j+1) R_j,                       R_j upper triangular, ||R_j||≤1.

Since the range closes under the actual Σ, V=F_0*ΣF_m is unitary. The exact equality V R_(m−1)⋯R_0=T forces V upper triangular, hence DIAGONAL. Its i-th diagonal is exp(iφ_i)=λ_i/|λ_i|, because the positively normalized diagonal of the product is positive. For the individual columns f_(j,i) of F_j this gives

    Σ f_(m,i)=exp(iφ_i) f_(0,i),
    e_(j,i)=E_l||B_j(l) f_(j,i)−f_(j+1,i)||²=2(1−R_(j,ii)),
    λ_i=exp(iφ_i) Π_j [1−e_(j,i)/2],
    Σ_j e_(j,i)≤−2log|λ_i| .                                            (1)

The error identity uses the *same* unit vectors at the two ends of the block, including all upper-triangular off-diagonal entries; their contribution to the inner product with f_(j+1,i) is zero, not assumed small in operator norm. A nonnormal product need not have an orthonormal eigenbasis; the matched Schur flags and diagonal endpoint phases are what make (1) hold with orthogonal columns. Applying this to the nonzero spectrum gives the exact signed trace sum over (1); zero eigenvalues contribute zero, without ever QR-normalizing a null column.

If Re Tr K≥cN, there are at least c'N eigenvalues with positive real contribution and |λ_i|≥N^−5: all |λ_i|≤1, and all eigenvalues of modulus <N^−5 together contribute <N^−1 in absolute value. A fixed partition of the right half-circle gives a fixed angular arc with ≥c'N such columns after decreasing c'. For |Tr K|≥cN replace real part by a common rotated real part; claims about *positive* native signed failure use the actual unrotated sign. One can keep all the large entries rather than an arc; for |λ_i|≥N^−5 the individual budget in (1) is ≤10 log N. If a positive anti-group mean is ≥cN, some θ has that pointwise trace bound (up to the controlled bridge error); no pointwise-all-θ converse is asserted. The exact signed trace for one selected Schur subset is its partial eigenvalue sum; discarded phases must still be counted in the total.

## 2. Many boosted clocks on ONE moving frame at its actual chronological accuracy

Set E_j=r^−1Σ_i e_(j,i) on such r orthogonal columns. Its cyclic sum is ≤10 log N. Extend F_j around the cycle by the physical swap on the opposite-base track and the diagonal logical phase in (1); the label law in successive revolutions may be sign-reflected as needed. Alternatively omit the last L block starts and work on nonwrapping windows below, losing only L/m of the starts. Let 1≤L=o(m) and u≥1. Except on a fraction O(1/u+L/m) of these m starts j,

    S_j:=Σ_(a=0)^(L−1) E_(j+a) ≤ C u L log N/m.                       (2)

This is the deterministic rolling-window sum and Markov. It controls the genuinely common F on all clocks; it is not a relabeling by separate physical gates on individual legs. For every j,a in a good window the zero atom has B_(j+a)(0)=Q_(j+a)P_(j+a), the exact *unshifted* paired block transporter D_(j+a). Therefore

    r^−1||D_(j+a) F_(j+a)−F_(j+a+1)||²_F ≤ E_(j+a)/p₀,
    E_l r^−1||(G_(l,j+a)−I)P_(j+a) F_(j+a)||²_F ≤ C E_(j+a)/p₀ .

With H_(j,a)=D_(j+a−1)⋯D_j, H_(j,0)=I, the unshifted telescope gives uniformly in a≤L

    r^−1||H_(j,a)F_j−F_(j+a)||²_F ≤ L S_j/p₀ .

Plugging these two bounds together yields an **explicit simultaneous window guarantee**

    max_(0≤a<L) E_l r^−1||[(P_(j+a)H_(j,a))* G_(l,j+a)
                        (P_(j+a)H_(j,a))−I] F_j||²_F
      ≤ C L S_j/p₀ ≤ C u L² log N/(p₀ m).                              (3)

For each finite prescribed constituent atom, divide by its own mass, not by the support cardinality of a whole broad law. To center at the physical base of the first *center* apply P_j to F_j and cancel P_j from the exact unshifted transport. If u=log N, L=exp(sqrt(log N)), (3) is N^(−1+o(1)) on a 1−o(1) fraction of starts. For L=floor(N^b), fixed 0<b<1/2, it is N^(−1+2b+o(1)). The individual-column counterpart has the same bound on most starts separately for each i by its own (1); the common-window averaged frame claim does not silently intersect r arbitrary exceptional sets. Double averaging also allows removal of a small further fraction of columns when a uniform-in-column local budget with a stated slack is needed.

Exact stable/unstable homoclinic transport intertwines a k-date true loop with the integer image B^k l in the raw chart; ordinary/dual chart switches are those of 04f42149 §1, RZ=ZB. This follows by shifting the defining stable/unstable infinite products by one time and using deck covariance, then induction, or the exact deformed Weyl routing of ff4dcfdc7c8655ab6e7a71b1dc0fd1002903470a00ade957a8b2c767537bc73a §2 plus its all-base identity as in native_one_sided_boosted_digit_library_access.md §1. Consequently the paired operator pulled back in (3) at the first center is the true loop with raw label B^(−(c_(j+a)−c_j)) l (and its negative opposite), up to the exact compatible fibre charts. Thus one near-horizontal frame at one actual physical base tests clocks with label size growing like exp(Θ(L log N)) along a nonzero integer axis with a nonzero expanding component under B^−1. For the above L these are superpolynomially large integer windings at *near-Heisenberg* squared accuracy even when the ordinary starting probe is fixed. They are transported tests of the exact high-winding loops; only the initial auxiliary physical shifts need polynomial height.

The unperturbed closing unitary T₀=Σ A_pair^[h](θ) satisfies the exact global routing identity T₀ G_l(θ) T₀* = G_(−B^h l)(θ): first follow the h actual unperturbed dates to −θ, then the swap turns the labels at the reversed base back into the opposite order. This identity does not assert T₀ F₀≈F₀ V. The sum of local squared errors in (1) can be logarithmic; even with small errors per block coherent rotations across the entire orbit need not be small. The exact diagonal *mean-product* endpoint QR, local unperturbed transport (3), and global algebraic routing by T₀ are three different statements.

## 3. What new large labels can and cannot buy

On the bare Weyl component B is hyperbolic, B^(−t)l has an explicitly computable residue modulo N and its bare deck Weyl can be evaluated modulo N with its physical phases. The full actual H_l includes stable and unstable relative transports and lives on UNWRAPPED integer windings. The exact covariance theorem ff4dcfdc7c… already proves that its deformed character Gram grows polynomially on much smaller boxes; different integer/residue labels are not thereby HS-orthogonal, independently distributed, or identical across deck translates. Therefore neither the high label count in (3) nor a long modular order alone is a lower bound for effective curvature rank or a cancellation of the actual phase factors exp(iφ_i). A proof that the returned coherences from this *specific* superpolynomial clock list cannot coexist with the physical swap character would finish the relevant signed obstruction without first excluding every noncyclic high-rank frame. That further native estimate is not established by (1)–(3).
