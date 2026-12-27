# Optional polynomial improvement of Pell-assigned Schmidt stabilization by weighted Hall

Separate unreviewed mathematical note, not a revision of `native-shadowed-schmidt-Pell-separation-refinement.md` SHA e5ae54c5ed98bacc95ea251a14327c4f200a01a27210e25cc17b459504b8828a. That proof's exponent λ^-K/2 is arithmetically sharp for direct assigned-point spacing. The following elementary finite improvement removes an additional K^{5/4} cost by using weighted Hall and joint HS mismatches, keeping all actual native input and final phase/norm-drift proof unchanged.

At internal covariance error ε=C(η²+N^-κ), choose eigenphase clustering threshold t=K^-1/4 sqrt ε rather than sqrt ε (for ε=0, exact commute; for nontrivial range positive small ε). Each connected u-cluster has diameter ≤K t=K^{3/4}sqrt ε. Cross-cluster V entries satisfy squared HS bound from exact commutator identity: sum cross |V_ij|² ≤t^-2 ||[U,V]||_HS² ≤K ε²/t². Thus deleting cross entries in operator norm costs at most √K ε/t=K^{3/4}sqrt ε. Polar-normalize square diagonal V blocks: commuting exact phases nearby, each change ≤C K^{3/4}sqrt ε. All required smallness conditions follow if the final desired stabilization scale is small.

Set ε'=C K^{3/4}sqrt ε, enlarged constant for the two fixed monomial covariance errors. In their common eigenbasis x_i, Q-model q unitary, let d_{ji}=dist_T²(x_j,Lx_i) in cyclic sup metric. The two weighted chord mismatch equations imply

  Σ_{ji}|q_{ji}|² d_{ji}² ≤ C d ε'^2 ≤ C K ε'^2,

because each mismatch matrix has op≤ε', HS≤√d ε', and torus angular distances are controlled by chord distances and fixed L. Let a bipartite graph have GOOD edge j←i iff d_{ji}≤C0√K ε' with C0 sufficiently large. The total squared q mass on BAD edges is at most 1/2 by the above inequality. If some set of s columns has fewer than s good neighboring rows, their mass on those rows is ≤s−1 (row norms one), hence their mass on bad edges at least 1 (column norms one), contradiction. Hall gives a permutation matching each column to a good row. Thus its pseudo-orbit error is bounded by C√K ε'=C K^{5/4}sqrt ε, **without** a lower bound on the magnitude of the chosen q entries. Exact periodic uniform hyperbolic shadowing corrects all slot characters at this same cost, as in the Pell source. Assignments preserve the same cycle budget; exact Pell anisotropic spacing λ^-K/2 among differing assigned characters applies unchanged.

After replacing character matrices by their true periodic values, weighted mismatch matrix operator errors ≤C K^{5/4}sqrt ε. Divide the squared HS sum by the squared minimal separation to bound norm of the matrix formed by deleting offending q entries directly:

  ||q_bad||_op ≤||q_bad||_HS ≤C λ^{K/2} sqrt K K^{5/4}sqrt ε
             =C K^{7/4} λ^{K/2}sqrt ε.

Retained blocks square by exact permutation, polar as before. Physical intertwiners are therefore δ=C K^{7/4}λ^{K/2}(η+N^-κ/2). Failed smallness gives δ already large. The same final informative primitive date + temporal norm drift + actual trace identity yields δ≥c/(log N+K). Split large K automatically by inverse-power term exactly as in the Pell source to conclude

  η+N^-κ/2 ≥ c K^-7/4 λ^-K/2/log N.

Arbitrary spectator cutoff gives same RHS with η replaced by K^{3/2}D; direct fixed rank K0 gives K0^-13/4 λ^-K0/2/log N after absorption in its existing range. No native exponent or scope change, arbitrary diffuse large-rank modes still not excluded. This note requires independent review and finite control if separately adopted; no change to any approved source.
