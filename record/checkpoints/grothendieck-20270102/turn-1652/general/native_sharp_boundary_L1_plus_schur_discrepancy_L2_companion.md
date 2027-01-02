# Sharp averaged boundary L1 removes remaining log loss in full native soft L² cap

Companion to exact source 9086103b (not replacing it) and actual sharp full boundary L1 f7fe / `pair/native_soft_return_sharp_boundary_L1_by_relative_gram.md`. The latter improves fef07 expected signed boundary cap to E|Tr S^k|≤C√r for k≈r, retaining actual moving soft aperture and single same uniform origin. The former gives deterministic sup |Tr S^k|≤C N/logN using the exact nonnormal Schur imaginary diagonal defect ≤r, native original arc discrepancy Δ_N=O(N/logN), and actual cusp. Neither depends on second-moment UI. Multiplying the two verified inequalities gives the sharper actual complete boundary L² and exact occupation diagonal Gram cap

  E_Θ |Tr S(e^-iΘ)^k|² ≤ C N√r/log N,
  Σ_{m≥k} (k/m)^2 |[w^k]Tr([(I−C)+wC]U_N)^m|² ≤ C N√r/log N,
  k≈r.

The second equality to the first energy is exact Fourier Parseval and the physical soft determinant occupation coefficient identity, not an independently matched phase approximation. This improves the preceding 9086103b L² by sqrt(log N), and the trivial N×fef07 by a full log factor (or more when compared to the old L1 with sqrt log). It still exceeds O(r) by N/(√r log N)→∞, and the same-origin fixed-target local process also requires cross k,l phase information. The comparator 66be8fee with b comparable logN satisfies the logical scalar cap data and L² order ≥N√r/b, showing this order is already sharp for those abstract conditions. No actual native saturation or pair limit is claimed.
