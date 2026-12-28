# Sharper bounded Schmidt-rank gap by exact stabilized character cycles

**Companion to BGS-TRACE-1813.** For fixed operator-Schmidt K, sharper actual c_K/log^2 joint gap from exact finite character cycles, periodic left/right positive moduli, phase-uniform native one-copy gap by cyclic DFT, and primitive nonzero normalized trace; no rank-growing gap.

**Separate companion, primary source unchanged.** Use the exact finite-dimensional approximate invariant subspace reduction and exact torsion-character cycle stabilization in `native-bounded-schmidt-collective-joint-gap.md`, SHA `a50e2a310ef3ca7af417a3e3743676887d4c5ee77efd6f9041c6a7b22e208cc6`, §§1–2. In the actual fixed physical tau=10^-80, N=41^n, for every fixed operator Schmidt bound K and unit X∈K_1⊗K_1 of Schmidt rank≤K orthogonal to Haar invariants, improve the primary actual joint residual lower bound to

    ||(Q_2−ζ)X|| + Σ_{l=(7,0),(0,1)}||(R_l^{(2)}−I)X|| ≥ c_K/(log N)^2, |ζ|=1.     (1)

Unlike the earlier log^-4 proof, no growing-time moving-tube telescope is needed. The improved argument uses exact periodicity up to phase in the stabilized finite model and actual one-copy phase gap applied to periodic moduli. No uniformity for growing K and no general near-charge high-sector gap or pin conclusion.

## Proof

The scalar×traceless sector reduction and S⊂K_0 extraction from √ρ, all with error ε=C_K(D+N^-κ), are exact as in primary §§1–2. Here D is the sum of unsquared actual collective vector residuals (with component normalization constant absorbed). The primary elementary clustering, determinant permutation, exact torsion cycle and off-block polar replacement yield actual isometric J:S→K_0 and unitary U' on S with exact character spaces S_y, U'S_y=S_{Ly}, finite y in ⋃_{1≤p≤K}Fix(L^p), and actual approximate intertwiners

    ||QJ−JU'||≤C_K√ε,  ||R_{e_i}J−J diag(e(e_i·y))||≤C_K√ε.       (2)

Thus any model vector v∈S_y maps to a true one-copy traceless vector up to notation, F_t=J(U')^t v, all norms equal1, actual temporal defect ≤C_K√ε, phased primitive anchor defects ≤C_K√ε with phase e(e_i·L^t y). Fixed-word multiplication gives the same for l1=7e1, l2=e2, up to a further inverse power of N absorbed by reducing κ. These are uniform at each model step by (2), and no product of O(log N) approximate matrices invoked. The finite torsion centers have a positive minimum separation from zero among nonzero members for fixed K, so any nonzero y gives a primitive basis phase α≠1 separated from1 by c_K>0. This uses exact stabilized centers, not unproved Diophantine property of actual eigenphases.

If S_0 is present, U' reduces it, so choose a unit eigenvector v∈S_0. Then F=Jv∈K_0, Q phase defect at most C_K√ε and both l1,l2 unphased defects at most C_K√ε. TRACE1551 phase-uniform one-copy joint gap directly implies √ε≥c_K/log N. Otherwise select any nonzero y and a cycle length p≤K with L^p y=y, U'^p preserves S_y. Choose a unit eigenvector v of this fixed unitary restriction, with eigenvalue ξ on the circle. Then F_{t+p}=ξ F_t exactly. In particular its two square moduli B_t=|F_t|, C_t=|F_t*| are exactly p-periodic (not quasiperiodic after taking modulus). Their ordinary HS norms are one. Rectangular absolute-value HS Lipschitz (or square case of exact selfadjoint dilation) and unitary covariance remove all scalar phases and imply

    ||Q B_t−B_{t+1}|| + ||Q C_t−C_{t+1}|| ≤C_K√ε,
    ||(R_l−I)B_t|| + ||(R_l−I)C_t|| ≤C_K√ε, l=l1,l2.           (3)

This also holds for the wrap t=p−1 because F_p=ξF_0 and moduli ignore ξ. Scalar projection commutes every tested action. For Y_t=(I−P_sc)B_t, Z_t=(I−P_sc)C_t, each traceless and periodic, take for each pth root z the finite coefficient \(\widehat Y_z=p^{-1/2}\sum_{t=0}^{p-1} z^{-t}Y_t\), and similarly Z. Since Y_p=Y_0,

    (Q−z)\widehat Y_z=p^-1/2 Σ_t z^-t (QY_t−Y_{t+1}),

and fixed anchor defects likewise transform exactly. Parseval for cyclic DFT, TRACE1551 on each z (unit phase) and squared Cauchy over finitely many tested defects gives

    Σ_{t=0}^{p-1}(||Y_t||²+||Z_t||²) ≤ C_K p (log N)² ε.       (4)

In particular at the initial informative nonzero y, both traceless moduli are at most C_K log N√ε (since p≤K). By positive scalar Pythagoras and Schatten Hölder as in the actual one-copy even-winding nonzero-torsion proof, both ordinary positive densities F_0F_0* and F_0*F_0 are within trace norm C_K log N√ε of I/N. Choose primitive l=e1 or e2 with α=e(l·y) and |1−α|≥c_K. The exact actual normalized trace bound |Tr W_l|/N≥b_*>0 for both basis loops is TRACE1613(2). From (2) the original phased defect ||W_l F_0 W_l*−αF_0||≤C_K√ε. Since ||F_0||_HS=1, exact cyclic trace identity

    |Tr(W_l F_0F_0*)−α Tr(W_l F_0*F_0)|≤C_K√ε.

Replace both positive factors by I/N via the preceding trace-norm bounds; obtain c_K b_*≤C_K(1+log N)√ε. Thus √ε≥c_K'/log N both at zero and nonzero character cycles. As ε=C_K(D+N^-κ), inverse powers negligible, D≥c_K''/(log N)^2 eventually. Rescaling back to initial tensor sector costs at most fixed √3, proving (1).

All cycle lengths and torsion separation constants are fixed by K. Actual primitive nonzero trace inputs, phase gap, and exact stabilized model covariance are used; no quasi-periodic approximate cycle at growing length is rounded as exact. This proof only improves the exponent of the fixed Schmidt-rank theorem; it does not establish that actual long broad survivors have bounded Schmidt rank, nor bypass arbitrary near-charge entanglement.
