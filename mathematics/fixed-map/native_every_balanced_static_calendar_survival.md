# Native survival poles for every balanced static permutation: longer cycles and signed rare-collision correction

**Registry:** BGS-TRACE-1928. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Eleventh-wave actual theorem.** Every fixed constant opposite-sign perfect matching of the static generator legs that respects the exterior constraint survives at the signed Heisenberg scale, not just transposition pairs of entire exterior replicas. This includes an odd three-cycle. A simple real pole has loss O(1/N), whereas the remaining spectrum lies uniformly below one. Exact distinct-class calendars have a universal relative collision survival factor compared with the weak matching. These results concern specified microscopic sectors of the original signed static word expansion; other sectors may cancel them.

## 1. Balanced assignments and the actual transfer

Use the unchanged native static exterior S=S_0 on R={(i,j):i≠j}, L=N(N−1), with literal tau=10^-80. Keep the actual kick-generator eigenbasis and write U for the physical one-body matrix, P_{ij}=|U_{ij}|², p_N=max P_{ij}=O(N^-α), α>0, and a fixed centered singular gap ||P|_{1^⊥}||≤ρ<1 (TRACE1363/1366). TRACE1450/1452 give the exact unitary S=D+Δ, where D is the exterior compression of Ad U, with rank Δ≤N−1 from C(I−A)^−1 B (the centered kick-diagonal space has dimension N−1), ||Δ||≤2, and all row/column Euclidean norms of Δ at most C√p_N. Also S commutes with the antilinear adjoint involution K e_{ij}=e_{ji} on basis vectors, extended conjugate-linearly: Ad U commutes with adjoint, both centered diagonal and exterior spaces are preserved, and all static Schur blocks and the inverse intertwine it.

Fix r≥2 independent of N, and a derangement π of [r]. Pair positive leg a with negative leg π(a), so the weak assignment p_a=(x_a,x_{π^-1(a)}), with x∈[N]^r restricted to W={x:x_a≠x_{π^-1(a)} for all a}. The exterior condition excludes fixed points of π, which would give an empty sector. Let H be either W or the subset E of W with all r coordinates distinct. Put J_H the isometric assignment embedding into R^r, and T_H=J_H^* S^{⊗r} J_H. Then Tr T_H^m is exactly the original signed sum of r simultaneous closed exterior words with this constant weak or exact equality pattern at every cyclic date. No replacement by squared moduli occurs except for complete transposition matchings. All norms below are counting-measure Hilbert norms; e is the uniform unit vector in the assignment space [N]^r and y_H is the uniform unit vector on H, embedded when needed.

The full bare balanced compression before exterior restrictions is G=P^{⊗r}. The corresponding compressed matrix on H is G_H. TRACE1923's tensor correction argument (fully collided partition theorem, equation (4) and its row/column absolute sum proof) gives
\[
 \max_x\sum_{x'}|(T_H-G_H)_{x,x'}|,
 \quad \max_{x'}\sum_x|(T_H-G_H)_{x,x'}|\le C_r\sqrt{p_N},
 \qquad \|T_H-G_H\|\le C_r\sqrt{p_N}.                 \tag{1}
\]
For explicitness, each term of tensor telescoping has a single Δ factor with row/column Euclidean norm C√p_N, all other factor row/column norms ≤1. Fixing a row, each class variable appears twice in distinct replica factors, with incidence graph the cycles of π. Absolute summation is a trace contraction on each cycle, bounded by the product of factor Frobenius norms (two parallel edges are ordinary two-factor Cauchy). The same holds for columns. Coordinate restrictions remove nonnegative terms, and Schur gives (1).

The exact-distinct and weak spaces have uniform density |H|/N^r=1−O_r(1/N). In the full doubled one-body tensor the uniform vector on unrestricted balanced assignments is fixed by (Ad U)^{⊗r}, after reordering the positive and negative legs into the paired positions: each normalized sum N^-1/2 Σ_i e_i⊗bar e_i is fixed by U⊗bar U. Denote this full vector by e_bal. Then
\[
 \|J_H y_H-e_{\rm bal}\|^2=2(1-\sqrt{|H|/N^r})=O_r(1/N).       \tag{2}
\]

## 2. Rank-based leakage and the real near-one pole

In the embedded state J_H y_H, the reduced density of any single exterior replica is EXACTLY I_R/L. To see the diagonal property, two assignments agreeing on every other replica must agree also on both label variables of the chosen replica: each variable occurs in another replica by derangement. Thus tracing out all other replicas leaves no off-diagonal entries. The common permutation symmetry of all N generator label values makes the distribution of each ordered distinct endpoint pair uniform on R, proving the diagonal claim. Therefore for every operator Δ acting in a single factor,
\[
 \|\Delta_a J_Hy_H\|^2=L^{-1}\operatorname{Tr}(\Delta^*\Delta)
          \le 4(N-1)/L=4/N.                                   \tag{3}
\]
The same bound holds for Δ*. Tensor telescoping applies (3) to the unchanged vector, since all other replica factors commute with Δ_a and are contractions. The compressed bare D^{⊗r} deviates on this vector from the identity by O_r(N^-1/2) by (2), full bare invariance, and orthogonal projection. It follows, writing V=S^{⊗r},
\[
 \|(V-I)J_Hy_H\|,\ \|(V^*-I)J_Hy_H\|\le C_r N^{-1/2}.          \tag{4}
\]
In the full exterior product V is unitary exactly; this is a rank-based bound substantially sharper than O(√p_N) on the distinguished vector.

We now establish reality, which cannot be inferred merely from near invariance of a unitary. Choose a replica permutation σ reversing each cycle of π, so σπσ^-1=π^-1. Such σ can be chosen involutory by reflecting each cyclic list, including two-cycles. Apply the antiunitary K on the entire tensor product (coordinatewise endpoint transpose and one common complex conjugation) followed by the replica-factor permutation Rσ. The resulting antiunitary commutes with V. It preserves the assignment support H: the transformed tuple has components (x_{π^-1 σ^-1(a)},x_{σ^-1(a)}), whose first labels x'_a=x_{π^-1 σ^-1(a)} satisfy x'_{π^-1(a)}=x_{σ^-1(a)} by cycle reversal. Both W and E are preserved. The real uniform vector is fixed. Consequently T_H commutes with the induced antiunitary, its characteristic roots are conjugate-symmetric with multiplicities, and a_H=<y_H,T_H y_H> is real. Unitarity gives the exact identity
\[
 0\le1-a_H=\tfrac12\|(V-I)J_Hy_H\|^2=O_r(1/N).                 \tag{5}
\]

In the decomposition Cy_H⊕y_H^⊥ write T_H=[[a_H,c_H^*],[b_H,D_H]]. From (4), ||b_H||,||c_H||≤C_r/√N. For any centered vector on H, zero extension to [N]^r is centered on e. Thus G_H contracts on centered inputs with norm ≤ρ, by the tensor constant/centered decomposition of P. Equation (1) gives ||D_H||≤ρ+C_r√p_N≤ρ_0<1 for all large N. Set ρ'=(1+ρ_0)/2. Any eigenvalue |λ|≥ρ' must satisfy
\[
 \lambda=a_H+c_H^*(\lambda I-D_H)^{-1}b_H.                     \tag{6}
\]
The correction is O_r(1/N) uniformly on this region by Neumann resolvent bound. A fixed sufficiently large disk |λ−a_H|≤C_r/N lies wholly in the region for large N, and the analytic right side maps the disk into itself with Lipschitz constant O_r(1/N) by the resolvent identity. Contraction produces a unique root; derivative of the correction has modulus <1, so determinant Schur factorization gives algebraic multiplicity one. No other root outside |λ|<ρ'. By conjugate symmetry this unique root λ_H is real. T_H is a contraction, so λ_H≤1. We obtain
\[
       1-C_r/N\le\lambda_H\le1,qquad
       \operatorname{Tr}T_H^m=\lambda_H^m+O_r(N^r(\rho')^m).   \tag{7}
\]
This is the signed trace identity via algebraic eigenvalues, no eigenbasis estimates or diagonalizability. In any fixed positive Heisenberg band aN≤m≤bN the trace is real and lies between a positive constant depending on r,b and 1+o(1). In particular all 3-cycles, and all longer balanced cycles, are protected from blanket deletion even in exact-distinct constant calendars. In the case r=3 a derangement is necessarily a 3-cycle and W=E.

One exact first-order computable relaxation coefficient, not asserted to have a limit, is
\[
 \kappa_{H,N}= N\left[\tfrac12\|(V-I)J_Hy_H\|^2
             -c_H^*(I-D_H)^{-1}b_H\right].                    \tag{8}
\]
Replacing λ_H by 1 inside the resolvent in (6) costs O_r(N^-2) because λ_H−1 and the coupling product are both O_r(1/N). Thus λ_H=1−κ_{H,N}/N+O_r(N^-2), κ real, bounded, and κ≥−O_r(N^-1). Reality follows from the same antiunitary and invariant centered block. Replacing D_H in (8) by the centered compression of bare G_H costs only O_r(√p_N) in κ, by (1) and uniform inverse bounds. Consequently in the band Tr T_H^m=exp(−κ_{H,N}m/N)+O_r(N^-1+N^r(ρ')^m); the unresolved coefficient for longer cycles is an actual static defect and a bounded stochastic relaxation, rather than a loss of order √p_N per step.

## 3. Universal relative rare-collision correction for signed weak cycles

Here H=W, T=T_W, y=y_W, and Γ is the undirected graph of forbidden within-replica equalities {a,π^-1(a)}. Its number of distinct edges is r−n_2(π), where n_2(π) counts two-cycles (only in a two-cycle does an edge occur twice). For every unordered pair e={a,b} not in Γ, let E_e={x∈W:x_a=x_b}. The number of allowed collision types is
\[
       J_\pi=\binom r2-r+n_2(\pi).                              \tag{9}
\]
Uniform on W, each type has mass 1/N+O_r(N^-2), and two distinct types have joint mass O_r(N^-2): under independent uniform [N]^r one equality costs 1/N and two distinct equality edges form a forest and cost 1/N²; conditioning on avoiding finitely many distinct forbidden edges changes the one-type mass by O_r(N^-2) and the denominator by O_r(N^-1). Write C=union E_e, π_W(C)=O_r(1/N), and F=diag f_z with f_z(x)=prod_e z_e^{1_Ee(x)}, |z_e|≤1, 0^0=1. Hence f−1 supported on C, |f−1|≤2, and
\[
           \langle y,(F-I)y\rangle
              =N^{-1}\sum_e(z_e-1)+O_r(N^{-2}).                \tag{10}
\]
We show that this shift in the scalar compression is also the full first-order eigenvalue change, despite the signed amplitudes.

First, on W the row and column sums of bare G_W differ from 1 by O_r(p_N), because under either forward or backward tensor P, equality of a pair of independent next (or previous) coordinates has probability ≤p_N, uniformly from every state. The same argument gives the row and column conditional masses entering C at most O_r(p_N). In particular row/column Schur, using unrestricted sums ≤1, proves
\[
 \|1_CG_W\|,\ \|G_W1_C\|\le C_r\sqrt{p_N}.
\]
From (1), with T not necessarily positive, it follows that
\[
 \|1_CT\|,\ \|T1_C\|=O_r(\sqrt{p_N}),\quad
 |(Ty-y)_x|,\ |(T^*y-y)_x|\le C_r\sqrt{p_N}\,y_x.             \tag{11}
\]
The last estimates use the row and column absolute-sum bounds of (1). They are pointwise, not an operator-norm estimate on a rare set inferred from dimension alone.

Write Q_c=I-yy^*, and use the same centered block notation as in §2 for T; use primes for T'=FT. Both T,T' contractions, ||D||,||D'||≤ρ_0 (for the latter even ||T|_{y^⊥}||≤ρ_0 by (1)), and their block differences satisfy
\[
 \begin{split}
 a'-a&=N^{-1}\sum_e(z_e-1)+O_r(N^{-2}+\sqrt{p_N}/N),\\
 d:=b'-b&=Q_c h, \qquad h=(F-I)Ty,\qquad
        \|h\|=O_r(N^{-1/2}),\quad h=1_Ch,\quad
        |\langle y,h\rangle|=O_r(N^{-1}),\\
 \|c'-c\|&\le\|T^*1_C\|\,\|(F^*-I)y\|
                      =O_r(\sqrt{p_N}/\sqrt N),\\
 \|D'-D\|&\le 2\|1_CT\|=O_r(\sqrt{p_N}).                       \tag{12}
 \end{split}
\]
The first line uses (10),(11) to bound |<y,(F-I)(Ty-y)>| by C√p_N π_W(C). Thus both marked off-diagonal couplings remain O_r(N^-1/2), and a'=1+O_r(1/N); the disk proof of (6) yields one simple marked pole λ' near 1 with uniformly negligible far eigenvalue trace. The marked matrix need not retain antiunitary reality, which is not required.

The potentially leading change of the centered resolvent correction comes from d. It is actually o(1/N). Indeed (11),(12) give
\[
 \begin{aligned}|c_x|&=|(Q_c T^*y)_x|\le C_r\sqrt{p_N}\,y_x,\\
 |c^*d|&=|c^*h|\le C_r\sqrt{p_N}/N,\\
 \|Dd\|&\le\|T1_C\|\|h\|+|\langle y,h\rangle|\|Ty\|
           =O_r(\sqrt{p_N}/\sqrt N+N^{-1}).                    \end{aligned} \tag{13}
\]
Since \((I-D)^{-1}d=d+(I-D)^{-1}Dd\) and \(\|c\|=O(N^{-1/2})\), we have
\[|c^*(I-D)^{-1}d|=O_r(\sqrt{p_N}/N+N^{-3/2}).\] Replacing both pole arguments by 1 incurs O(N^-2), replacing c' by c and D' by D costs O(√p_N/N) by (12) and the resolvent identity; the remaining difference is exactly (13). We conclude uniformly on the closed marked polydisc that
\[
 \boxed{\lambda'=\lambda_W+N^{-1}\sum_e(z_e-1)
                    +O_r(N^{-3/2}+\sqrt{p_N}/N).}              \tag{14}
\]
If C is empty this is immediate with empty sum; the proof covers all derangement cycle types. At Heisenberg m we use λ_W=1+O(N^-1) and its fixed positive trace lower bound. The near-1 complex logarithm and far spectral tail give
\[
 \boxed{\frac{\operatorname{Tr}(F T_W)^m}{\operatorname{Tr}T_W^m}
       =\exp\{(m/N)\sum_e(z_e-1)\}+O_r(N^{-1/2}+\sqrt{p_N}
                                        +N^r(\rho')^m).}       \tag{15}
\]
Constants can depend on the fixed clock band. The numerator is the exact original signed microscopic sector with one mark at each date (destination marks around the cycle). Thus each fixed multitype collision-count coefficient, by Fourier extraction on the unit polytorus, has normalized signed score tending uniformly to the corresponding independent Poisson probability of means m/N. This is a coefficientwise statement about signed/complex scores, not total variation convergence of probability laws; no positivity is presumed for a nontransposition cycle. No tightness of absolute sums of the count coefficients is asserted.

Set every z_e=0. Then F is 1_E and the cyclic trace equals Tr T_E^m by exact compression, so in particular
\[
       \boxed{\operatorname{Tr}T_E^m
         =\operatorname{Tr}T_W^m\ e^{-J_\pi m/N}+o(1).}         \tag{16}
\]
This computes the universal first-order *additional* loss for exact distinctness; equivalently κ_{E,N}−κ_{W,N}=J_π+o(1) by taking logs at m∼N. It does not evaluate κ_{W,N} for a cycle of length ≥3. For transposition pairs, T_W=P_static^{⊗r/2}, κ_{W,N}=0, and J_π=2q(q−1) at r=2q, reproducing the exact-distinct factor of the separate positive Wick/Poisson theorem. That theorem further proves genuine probability TV and isolated switch statements; (15) makes neither assertion for signed longer cycles.

## 4. All balanced permutations, and limitations

For derangements with the same cycle type T_H is conjugate by a tensor-factor permutation. In the weak case assignments and transfer factor exactly over disjoint cycles of π; hence the trace is the product of the corresponding single-cycle traces, and the near-one pole is their product (fixed r, uniform far gap). There are !r derangements, and their constant exact-distinct equality-pattern path families are disjoint. Thus their combined signed score has positive lower bound independent of N on the band by (7), not merely for even r or complete transpositions. The weak matching unions are counted once as follows: an intersection of two distinct opposite-sign matchings imposes the constant equivalence partition generated by their edges. At least two of the original balanced size-two classes merge, giving size≥4. All classes have size≥2 and if any class includes both legs of a replica the sector is empty. Otherwise TRACE1923 constant higher-multiplicity bound gives compression norm O_r(√p_N), even with extra equality constraints from more matchings; its signed trace modulus ≤N^r(C_r√p_N)^m. Fixed-number exact inclusion-exclusion (valid for complex signed weights) thus gives the union score as the sum of all weak matching traces plus negligible error. No bound on absolute individual path weights in signed intersections is needed.

These are simultaneous constant completely collided closed-word sectors in the actual static transfer. They do not prove their one-copy chronological block analogues with arbitrary terminal replica permutations and seam powers: those need separate boundary matrix elements, not the trace pole estimate. General switched calendars, singleton-rich histories and arbitrary microscopic signs remain outside the theorem. Subtracting the stationary eigenspace from the full unmarked static trace is not equivalent to deleting these families individually; the full signed trace, pinned canonical pair statistic, and BGS remain unresolved. Dependencies: maintained TRACE1450/1452, TRACE1363/1366 and TRACE1923 (explicit absolute row/column correction and constant higher multiplicity), elementary Hilbert tensor/reduced trace and Schur algebra. Finite controls and Lean kernels test constituent identities only.
