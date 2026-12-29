# Complete same-positive signed trace dephasing on actual almost-full-entropy compatible winding codes

Use the original `N=41^n`, literal fixed `tau=10^{-80}`, zero-characteristic native unitary U, dual B, H=log lambda. The actual loop W_l and actual ordered return V_(xi,m) use the common physical gauge. The inputs are exact projective two-positive holonomy gap 62398fef975ca3dc2824774351bfc25433635557aa30af4e4660c80bcc3d3d9c and the exact chronological geometric code and conditional prefix construction 1d143f1f149823af39a39b68b18d1be70621e918ec65875c641c0127bfd50ceb and a1ee16f7 (source native_geometric_multipulse_prefix_conditional_full_design.md). The result is a signed **same-positive** operator and scalar moment theorem on a subset of actual compatible twists, not a balanced degree-two Haar law.

Fix 0<a<b<infty and D>0. Choose one or two integer clocks m_j in [aN,bN], put m_min=min m_j, and in the one-clock case take both clocks equal. Take R=floor(b_* N^(1+10^-62)) with the full ordinary winding box Q_R and the fixed finite b_* of 62398fef. There exists an explicit common code of independent uniform integer pulse labels with cardinality M satisfying
 log M = H m_min - O_D(m_min loglog N/log N + log² N).
At each of the chosen clocks the map from the complete code into the actual finite compatible twist group is injective and contains the zero twist. Conditional on **any fixed suffix** of its integer labels, its first k=O_D(log N) free labels have this property. Let a_i(k_i) be arbitrary complex numbers |a_i|<=1, allowed to depend on the fixed suffix. In the actual common zero-fibre charts of the middle twists define
   C = E_prefix [ (prod_(i<=k) a_i(k_i))  Vhat_(xi_1,m_1) ⊗ Vhat_(xi_2,m_2) ]
where Vhat=T_xi^* V_(xi,m) T_xi. Then
                                  ||C||_op = O_D(N^-D).              (1)
The phase weights may be completely arbitrary in each free index, but must factor by free coordinate. There is no claim for arbitrary joint phases of all free indices. In particular with one clock, letting a_i=1, the **actual complex** scalar average of (Tr V_(xi,m))² and also that of Tr(V_(xi,m)^2) are O_D(N^-D), after requesting a correspondingly larger power in (1). For two clocks the actual cross product Tr V_(xi_1,m_1) Tr V_(xi_2,m_2) has the same bound. The two labels come from the same common tuple, not independent draws of returns. More generally the same operator bound controls every fixed bounded terminal mark in H_N⊗H_N, with its appropriate trace-rank factor; the single selected no-pulse member remains unevaluated.

## 1. Code and prefix margins

Use the exact ordinary geometric chronology of 1d143f1f. Let δ>0 be the fixed phase-uniform deficit at Q_R from 62398fef, where both signs are positive:
  || E_(l in Q_R) a(l) W_l ⊗ W_l || <=1−δ, for every |a(l)|<=1.
Set D_0=D+4 and choose
  k=ceil((D_0+2) log N / [-log(1−δ)]).
Choose ordinary gaps g_0=ceil(2 log_lambda R+10 log_lambda log(2N)+C_0) and **first k** gaps
  g_*=ceil(2 log_lambda R+(2D_0+10) log_lambda(2N)+C_0).
Choose end guard G=ceil(2 log_lambda R+(2D_0+10)log_lambda(2N)+C_1). The constants C_0,C_1 may increase to meet the exact integer-lattice separation and finite holonomy conditions in 1d143f1f. The largest fitting s>=k+1 pulses in the m_min clock, with actual integer dates t_i and gap and guard as stated, has s~m_min/(2 log_lambda R). A common positive shift of these dates is harmless: the true loops obey W_(B^j l)=Ad(U^j)W_l, and common midpoint balancing by j_0=floor((t_1+t_s)/2) removes that shift exactly. We take it sufficiently large (O_D(log N) suffices) to make final total stable chart correction O_D(N^-D_0). The common balanced winding is L_b=B^(-j_0)Σ B^(t_i) k_i.

The independent code construction of 1d143f1f bounds the component product of each nonzero integer difference below and uses the last nonzero unstable difference to dominate earlier ones. This holds for our larger prefix gaps and all choices; injection into the finite compatible period lattice follows from |L_b-L'_b|<c lambda^(m_min/2) and the true shortest period-lattice bound. It also holds for every m_j>=m_min. Every tuple produces xi_j=B^(floor(m_j/2))[-(B^(m_j)-I)^(-1)L_b] in a small real chart. Its finite/infinite loop error is O_D(N^-D_0) by the end guard at m_min and the same uniform bounds at the larger clock. Thus the compatible code has exactly M=(2R+1)^(2s), with entropy as stated, since ordinary gaps have g_0 H=2log R+O(loglogN), the total widened excess is k(g_*−g_0)=O_D(log²N), and end guard/rounding cost O(log N).

## 2. Conditional first k same-positive pulses

By exact descending physical unstable chronology, the normalized product representation of W_L has ordered earlier dates on its LEFT, with actual first k factors P_i depending only on their own and later chosen labels. Upon fixing the later suffix its complete normalized suffix product P_{k+1}...P_s is a **fixed** unitary. No approximation of its ordinary-gap factors is made. For i<=k, formula (7) of 1d143f1f gives uniform
  ||P_i − U^(t_i) W_(k_i) U^(−t_i)|| <= C R²(1+g_*) lambda^(−g_*).
Hence replacing only these first k factors incurs O(k R²(1+g_*)lambda^(−g_*))=O_D(N^-D_0) op error, and the final total stable correction has already been made uniformly this small by common date shift. This is a true physical product approximation only for the widened prefix, not independent factorization of the entire actual compatible code.

The finite midpoint identity at each clock, in its genuine chart, is
  Vhat_(xi_j,m_j)=U^(floor(m_j/2)) W_(L_b,m_j) U^(m_j) U^(−floor(m_j/2)).
Replacing finite W_(L_b,m_j) by W_L costs O_D(N^-D_0) with fixed left/right factors incorporating the common balancing conjugation. Thus the two-positive tensor product of these **charted** actual returns differs in operator norm by O_D(N^-D_0) from fixed unitary factors times
  [product over i<=k of (U^(t_i) W_(k_i) U^(−t_i))^(⊗2)]
times the fixed exact suffix in two-positive tensor representation. The elementary tensor inequality for unitary factors is ||X⊗X'−Y⊗Y'||<=||X−Y||+||X'−Y'||; no dimension factor enters, even at two unequal clocks.

Conditional prefix labels are exactly independent uniform in Q_R. The factorized coefficient ∏a_i(k_i) permits taking the expectation of the approximate product as the ordered product of k mean operators. Each is a fixed unitary conjugate of
  E_(l∈Q_R) a_i(l) W_l⊗W_l,
whose norm is <=1−δ by the actual gap. Fixed suffix and exterior unitary factors have norm one in two-positive space. Total expectation norm is therefore <= (1−δ)^k + O_D(N^-D_0) = O_D(N^-D_0). If choosing a_i depending on the fixed suffix, this argument holds unchanged for each conditional distribution. No multiplication of contractions for jointly arbitrary phase choices depending on all free coordinates is asserted.

This proves (1) with slack. For same-clock scalar averages use exact trace identities Tr(V⊗V)=(Tr V)^2 and Tr(Swap(V⊗V))=Tr(V²), both invariant under simultaneous actual chart conjugation; for unequal clocks simply Tr(V_1⊗V_2)=Tr V_1 Tr V_2. Ordinary traces cost at most N² in the operator estimate and that price is paid by D_0.

This is a genuine transfer of a fixed two-positive projective norm gap to signed physical return moments on almost-full-entropy compatible codes. It does not evaluate positive radial moments |Tr V|^{2r}, balanced two-copy Haar statistics, or the actual canonical pin at xi=0. In particular it remains consistent with the elementary lower bound from inverse-atom tests for uniform balanced scalar moments. No phase depending jointly on all k free choices is inserted implicitly in (1).
