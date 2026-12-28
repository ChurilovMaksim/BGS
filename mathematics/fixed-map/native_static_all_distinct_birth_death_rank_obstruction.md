# Actual native all-distinct birth/death rank obstruction and exact macroscopic survivor subspace

**Companion to BGS-TRACE-1926.** Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Scope.** This is an obstruction to extending an operator-norm contraction to arbitrary soft birth/death of generator-label collisions or all-singleton static calendars. It uses the actual native static exterior S0, not a comparison model, and gives a stronger rank statement than a single near-unit test vector. It does not exclude cancellation of the signed trace of these operators. In particular it is not a failure of BGS. The companion partial-partition theorem proves the genuine strong relink norm gap, with singleton classes allowed; its theorem does not claim that every transition between different exact partitions is small.

## 1. Uniform row/column endpoint marginal bound in the literal exterior

Use the unchanged native static exterior \(S=S_0\) of TRACE1450/1452 on \(\mathcal R=\{(i,j):i\ne j\}\), dimension \(D_R=N(N-1)\). In its exact generator eigenbasis, let \(P_{ij}=|U_{ij}|^2\), \(p_N=\max P_{ij}=O(N^{-\alpha})\) by TRACE1366. The actual unitarity and static correction \(S=D+\Delta\), \(D_{(i,j),(k,l)}=U_{ik}\overline{U_{jl}}\), with every row/column of Δ of Euclidean norm ≤C√p_N, are TRACE1452. No assumption of small full operator norm of Δ is made. For any fixed exterior output p=(i,j) and input plus label k, the positive probability marginal satisfies
\[
 \sum_{l\ne k}|S_{p,(k,l)}|^2
 \le 2\sum_l P_{ik}P_{jl}+2\|\Delta_{p,\cdot}\|_2^2
              \le C_0p_N.                                         \tag{1}
\]
The same inequality holds for the input minus endpoint l, and for either output endpoint at fixed exterior input row's column, using the corresponding column bound and double stochasticity of P. Thus absolute-squared rows and columns of the **actual unitary S** have both generator-coordinate marginals small uniformly over every prescribed full exterior label, even though no deterministic coherent trace estimate is known.

Fix r≥2 independent of N, let \(V=S^{\otimes r}\) on \(\mathcal H=\mathcal R^{\otimes r}\), dimension \(D=D_R^r\). Let E retain the exact all-singleton label partition of its 2r underlying generator-coordinate legs: all 2r labels are distinct, including the already required i≠j within each exterior copy. E is a coordinate orthogonal projection. For each fixed output coordinate tuple y, the probability of an input tuple x proportional to \(|V_{yx}|^2\) is the independent product of the r corresponding unitary-row probability laws (already normalized). For any pair of legs in **different** replicas, two endpoint labels have independent laws, each with maximum atom at most C_0p_N from (1). Thus their collision probability is at most C_0p_N by summing the product of their atom masses. A pair within one exterior replica never collides. There are exactly \(4\binom r2=2r(r-1)\) cross-replica leg pairs. The union bound, also applied to the independent column laws of V, gives for every coordinate basis unit y
\[
 \|(I-E)V^*y\|^2\le\kappa_N,\qquad
 \|(I-E)Vy\|^2\le\kappa_N,\qquad
 \kappa_N=2r(r-1)C_0p_N=o(1).                         \tag{2}
\]
These are per-basis vector estimates, not an operator-norm small bound for \((I-E)V\) on all vectors; the distinction below is essential.

## 2. Arbitrary collision coordinate projection: almost full near-unit rank of the birth/death transfer

Let Γ be **any** nonzero coordinate projection in \(\mathcal H\), rank M. In particular Γ may be the exact equality subspace of any allowable collision partition (including nontrivial same-sign, higher multiplicity, mixed and singleton classes). It can depend on N, with arbitrary rank and arbitrary exact coordinate exclusions. Define the two contractions
\[
       A=\Gamma V E,\qquad B=E V\Gamma .
\]
On ran Γ let
\[
       D_1=\Gamma V(I-E)V^*\Gamma=\Gamma-AA^*,\qquad
       D_2=\Gamma V^*(I-E)V\Gamma=\Gamma-B^*B .
\]
Both are positive semidefinite contractions; summation of (2) over a coordinate orthonormal basis of ran Γ gives \(\operatorname{Tr}D_1,\operatorname{Tr}D_2\le\kappa_N M\). Consequently
\[
 \|A\|_{\rm HS}^2,\ \|B\|_{\rm HS}^2\ge(1-\kappa_N)M,
\]
while for the actual three-date path all-distinct → Γ → all-distinct, the exact product is \(BA=E V\Gamma V E\), with **two forward V steps**, not a forward/adjoint substitution. Its squared Hilbert--Schmidt norm satisfies
\[
 \begin{split}
 \|BA\|_{\rm HS}^2
   &=\operatorname{Tr}_{\operatorname{ran}\Gamma}(AA^*B^*B)\\
   &=M-\operatorname{Tr}D_1-\operatorname{Tr}D_2+\operatorname{Tr}D_1D_2\\
   &\ge(1-2\kappa_N)M .                                  \tag{3}
 \end{split}
\]
Here \(\operatorname{Tr}D_1D_2\ge0\) by positivity (write trace of \(D_1^{1/2}D_2D_1^{1/2}\)); no commutativity of the defects is used.

All three products have rank at most M and singular values ≤1. For any fixed \(0<\varepsilon<1\), pad the singular-value list to length M by zeros if necessary; then the fractions of entries with squared singular value below \(1-\varepsilon\) are respectively bounded above by \(\kappa_N/\varepsilon,\kappa_N/\varepsilon,2\kappa_N/\varepsilon\), by (3) and its single-edge analogues. In particular almost every possible singular direction of these finite rectangular maps has near-unit norm, uniformly over all coordinate collision projections, not just one distinguished witness. The operator norms obey
\[
 \boxed{\quad\|\Gamma V E\|,\ \|E V\Gamma\|\ge\sqrt{1-\kappa_N},
       \qquad \|E V\Gamma V E\|\ge\sqrt{1-2\kappa_N}\quad}  \tag{4}
\]
for large N with κ_N<1/2. For a direct three-date witness, fix any coordinate basis unit y∈ran Γ and use normalized \(x=E V^* y/\|E V^* y\|\), well-defined by (2). Then \(\|x-V^*y\|=O(\sqrt{\kappa_N})\), so \(Vx\) is near y, Γ retains y exactly, and E retains Vy up to \(O(\sqrt{\kappa_N})\). This explicitly shows the isolation of a single birth/death through two all-distinct states costs no uniform norm gap. It is the actual S0 tensor power, even though a genuinely persistent nonbalanced pair or higher collision can contract on another sequence of dates.

This obstruction uses neither an exact symmetry of Γ nor any semiclassical approximate eigenstate assumption. It covers birth/death of an entire arbitrary isolated collision constellation among all-singleton neighboring dates, and proves no uniform contraction with a prefactor tending to zero can be assigned to these **local** switches. For a long history containing repeated pulses the large singular subspaces of different pulse operators need not align, so no persistence estimate for arbitrary compositions of such pulses is asserted. Likewise (3) has no sign content for any signed trace, since large singular values may coexist with a small trace.

## 3. Exact all-distinct-only survivor space on a true macroscopic clock interval

There is a complementary exact dimension obstruction on consecutive all-distinct dates, independent even of the small pmax. Under the uniform coordinate measure on \(\mathcal R^{\otimes r}\), different exterior replicas are independent and each one-leg marginal is uniform on [N] (N−1 choices for the other endpoint). Thus each cross-replica equality has probability exactly 1/N. The exact all-distinct projection has rank \(N(N-1)\cdots(N-2r+1)\) when N≥2r, while the union bound gives its codimension \(c=\operatorname{rank}(I-E)\) as
\[
       \frac{c}{D}\le \frac{2r(r-1)}{N}.                  \tag{5}
\]
For any integer d≥0 consider the actual subspace
\[
                 \mathcal M_d=\bigcap_{j=0}^d V^{-j}\operatorname{ran}E .
\]
Each inverse rotated subspace has codimension c by unitarity. Codimension is subadditive under finite intersections (equivalently the sum of their orthogonal complements bounds the dimension of the complement of the intersection). Thus
\[
            \dim\mathcal M_d\ge D-(d+1)c .                 \tag{6}
\]
On this exact subspace, **every** repeated all-distinct observation is satisfied without projection loss: \((EVE)^d x=V^d x\) for x∈\(\mathcal M_d\), by induction on d (with d=0 the identity on ran E). Therefore for \(d+1<N/[2r(r-1)]\),\[
                    \boxed{\ \|(EVE)^d\|=1 .\ }           \tag{7}
\]
Moreover at least \(\max(0,D-(d+1)c)\) singular values of this contraction are exactly one, by equality of the norm on the exhibited linear subspace and positivity of \(I-[(EVE)^d]^*[(EVE)^d]\). In particular any fixed \(0<b<1/[2r(r-1)]\) and d=\(\lfloor bN\rfloor\) give an actual macroscopic sequence with a positive-fraction unit-survivor subspace. This does **not** show a survivor at every larger Heisenberg band length; it precludes a uniform local or macroscopic-block contraction applied blindly to all-singleton calendars. It applies for any V unitary of the stated dimension but is asserted here for the actual unchanged S0 tensor. The signed trace can be small even if all these singular values are one; no positive trace estimate is implied.

**Dependencies and boundaries.** Only actual native pmax TRACE1366, unitary static transfer TRACE1450 and row/column correction TRACE1452, plus exact finite-dimensional Hilbert--Schmidt and dimension identities. This complements rather than weakens the signed strong relink theorem: neighboring overlapping unequal non-singleton classes genuinely contract in the separate theorem; isolated births/deaths from all-singleton classes and long all-singleton paths have the rigorous opposite norm behavior. No synthetic alternative dynamics is used for the obstruction. The complete unmarked pin remains open.
