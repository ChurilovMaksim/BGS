# Low-rank exterior Green difference outside changed alias intervals

Registered scope: **BGS-TRACE-886**.

Use the actual fixed-strength twisted cover critical action. Let B_s be the negative cyclic tridiagonal Hessian at the exact root of alias k_s, for s=0,1. By the edge C² bound all such matrices and segment averages have smallest eigenvalue at least 15/16; the bare minimum is 1. Assume k_1−k_0 has sup norm Δ≤1 and is supported on the union of at most c cyclic intervals B. The local Green estimate for the segment mean Hessian gives
`|q_1(a)−q_0(a)|≤C Δ ρ^dist(a,B)`, with a uniform ρ<1.
Indeed the inverse entry decays with cyclic distance; only two sites exist at any specified distance from a, so the sum over B is bounded by the geometric tail. Higher derivatives of the literal edge action are bounded, so the Hessian difference E=B_1−B_0 is a nearest-neighbor band matrix with each entry in row a bounded by CΔρ^dist(a,B), absorbing one neighboring step into C. This argument also retains Δ explicitly for general bounded integer changes.

Let J be the R-neighborhood of B and B_#=B_0+P_J E P_J. If J is the full cycle, there is nothing to show. Otherwise J has at most c connected components. Each discarded entry of E has an index outside J and any nonzero has cyclic bandwidth one, so its row is at least R steps from B up to one. The discarded maximum row sum and symmetric operator norm are O(Δρ^R), and B_# remains uniformly positive: both original deviations from the same bare Hessian have norm at most 1/16, so replacing a principal block of their difference changes B_0 by at most 2/16. Resolvent inversion gives
`||B_1^-1−B_#^-1||≤CΔρ^R`.

The cross block (B_0^-1)_(J^c,J) equals
`−(B_0)_(J^c,J^c)^-1 (B_0)_(J^c,J) (B_0^-1)_(J,J)`.
The middle factor has rank at most 2c: there are at most two cyclic edges crossing from each component. The exact exterior block of B_#^-1−B_0^-1 factors through this cross block by the resolvent identity with P_J E P_J. Hence for any (possibly large or disconnected) observation set I⊆J^c, the observed Green difference compressed to I is at distance O(Δρ^R) in operator norm from rank at most 2c. In particular its singular values after 2c are uniformly that small where they exist, and R=C_A log N gives any prescribed power at bounded Δ.

This is a restriction on geometric covariance matrices, not on the rank of the quantum oscillatory kernel or masked orbital amplitudes. Even the one-flight quadratic Fourier kernel can have full separation rank when a Hessian difference is zero. No contact or Heisenberg trace cancellation follows by taking these two ranks to be the same.
