# Single static contact defect for all native charge clocks and an exact simultaneous rank lift

**Finite physical statement.** In the actual common-charge setting of 9d857dfd, all k-fold integer gap clocks fix pointwise the same N-dimensional all-equal stationary subspace E (nongeneric clocks may have additional fixed vectors). Use the same physical all-coincident aperture P of rank N, Q=I−P, and the same transverse isomorphism $X=(I-E)|_Q$. The original native full tensor operators, every mixed contact block and all their products admit one exact common static factorization in terms of raw exterior A matrices and **one** positive defect Gram recoverable from any generic charge. This yields an exact simultaneous dilation/rank-lift theorem for primitive exterior perturbations. Its pair case has rank N−1 precisely, not a negligible-rank defect. No native microscopic signed contact cancellation or asymptotic universality is asserted.

## 1. One static physical defect, valid for every balanced integer charge

Write $R=I-E$, $X=R|_Q:Q\to R$, $Z=R|_P:P\to R$, $H=X^*X>0$ (9d857dfd). Define the fixed map from physical exterior to aperture
\[
        D=Z^*(X^*)^{-1}:Q\to P .
\]
All notation here denotes these maps on their ranges, with orthogonal splittings P,Q and E,R. The identity $XX^*+ZZ^*=I_R$ gives
\[
                 D^*D=H^{-1}-I_Q\succeq0 .                     \tag{1}
\]
Indeed $D^*D=X^{-1}ZZ^*(X^*)^{-1}=X^{-1}(X^*)^{-1}-I_Q$. Let $W_v$ be any actual tensor phase clock with balanced integer charge v (sum zero), in the fixed original ordinary/conjugate tensor representation; negative powers in any slot are allowed via the slot unitary inverse. No generic simplicity requirement is needed here, since $W_v$ always fixes E pointwise. It commutes with the other W clocks and reduces R. With $A_v=I_Q-QW_vQ|_Q$, the same exact congruence $A_v=X^*(I-W_v|_R)X$ holds even if A_v is singular. Therefore $I-W_v$ in the physical ordered split Q⊕P has the exact factorization
\[
       \boxed{I-W_v=F A_v F^*,\qquad F=\begin{bmatrix}I_Q\\ D\end{bmatrix},\qquad F^*F=H^{-1}.}  \tag{2}
\]
In fact the four blocks of $I-W_v$ are $A_v,A_vD^*,DA_v,DA_vD^*$ because $I-W_v$ vanishes from/to E and $Z=(X)D^*$. This is a fixed map F for all charges, including elementary gaps with many repeated-label eigenvalue-one states, not one independently reconstructed metric per charge.

Consequently every physical block is determined by A_v and this same D. The exterior clock algebra, obtained by multiplying $W_v W_w=W_{v+w}$ and compressing to Q, is
\[
          A_{v+w}=A_v+A_w-A_vH^{-1}A_w .                       \tag{3}
\]
In particular $A_vH^{-1}A_w=A_wH^{-1}A_v$, even when either A is singular. Every two-exterior contact seam factorizes exactly as
\[
       QW_v P W_wQ=A_v(H^{-1}-I_Q)A_w .                        \tag{4}
\]
The identity applies to any signed clocks and to genuinely unmarked mixed contact chronologies without summing, averaging or approximating them. For example for any q aperture contacts, q≥1, the block word is
\[
 QW_{v_0}P W_{v_1}P\cdots P W_{v_q}Q
 =A_{v_0}D^*\left[\prod_{j=1}^{q-1}(I_P-DA_{v_j}D^*)\right]DA_{v_q}.                \tag{5}
\]
Here the empty product for q=1 is I_P; both endpoint off-diagonal W blocks carry a minus sign, so the overall sign is positive as displayed. The product keeps its prescribed physical chronological order; generally the intermediate aperture blocks do not commute. Formula (5) does **not** make their signed sum negligible or replace them by independent contacts.

The full contact defect (1) has rank at most N. In the actual two-copy adjoint pair setting, the identity vector $N^{-1/2}\sum_i\psi_i\otimes\overline{\psi_i}=N^{-1/2}\sum_x e_x\otimes e_x$ belongs to E∩P and so lies in the kernel of Z, yielding rank at most N−1. It is exactly N−1: a diagonal physical tensor vector in E corresponds under vectorization to a diagonal operator commuting with U. One needs only that the graph of nonzero entries of U on the physical diagonal labels is connected. For the actual model this connectivity follows already from TRACE1115's common cyclic site: if the undirected graph with edge x–y whenever U_{xy} or U_{yx} is nonzero were disconnected, U would be block diagonal by graph components and no single physical site could be cyclic across components. A diagonal commuting operator has $(d_x-d_y)U_{xy}=0$, hence is constant along graph edges. Thus E∩P is exactly the one-dimensional identity direction, and rank Z=N−1. No stronger statement for other tensor sign patterns is needed. The critical pair defect therefore cannot be deleted by a rank-o(N) assertion alone.

Given any generic charge v, recover H solely from its raw A_v by the exact formula $H=A_v(A_v+A_v^*)^{-1}A_v^*$ of 9d857dfd. Then (1) determines D up to left multiplication by one unitary on P: two linear maps into the same-dimensional P with the same Gram admit a common image isometry extending to a unitary. By (2), the entire collection of full physical W clocks is thus determined by the raw A matrices up to **a single common** unitary acting only on P and as the identity on Q. All same-monitor traces of mixed words in W_v, P and Q, and their finite contact chronologies, are therefore determined by the raw exterior collection alone. This is stronger than recovering independent marginal gap spectra. No rank or norm estimate of the actual D is inferred from exact determination.

## 2. Simultaneous rank lift directly on the original tensor unitaries

Consider two compatible raw collections on the same physical Q and P dimensions, each admitting the exact factorization (2) with common H,D or $\widetilde H,\widetilde D$ respectively. For instance both can be true tensor clock models arising from different original diagonalizable unitary U, if their stationary transversality holds. Put $h=\operatorname{rank}(H-\widetilde H)$. By invertible-matrix difference identity,
\[
 \operatorname{rank}(D^*D-\widetilde D^*\widetilde D)=\operatorname{rank}(H^{-1}-\widetilde H^{-1})=h .
\]
Let $K=\ker(D^*D-\widetilde D^*\widetilde D)\subset Q$ of codimension h. On K the two maps have identical Gram forms, so $\widetilde D x\mapsto D x$ is a well-defined isometry between their two images of K: equality of squared norms follows by restricting the Gram form and equality of kernels follows; all inner products coincide there. Extend this isometry to a unitary J on the entire same-dimensional aperture P, with no bound on its norm-distance from identity needed. Then $D-J\widetilde D$ vanishes on K, of rank at most h. Conjugate the second full clock collection by the same full unitary $\mathcal J=I_Q\oplus J$. Its defect maps become $F'=[I;J\widetilde D]$ and raw matrices remain $\widetilde A_v$. Applying (2) and telescoping the three factors gives simultaneously for every v
\[
 \boxed{\operatorname{rank}(W_v-\mathcal J\widetilde W_v\mathcal J^*)\le r_v+2h,\qquad r_v=\operatorname{rank}(A_v-\widetilde A_v).}                      \tag{6}
\]
No operator norm on either defect F is required. If a single generic base clock u is used for common metric recovery, §4B of 9d857dfd gives $h\le4r_u$, so the bound is $r_v+8r_u$. Exact charge alignment is by one aperture-only J, not a different one for each clock. This proves a simultaneous conditioning-free rank lift of arbitrary small-rank perturbations of compatible **raw exterior matrices** to the full corresponding unitary models. Compatibility is crucial: arbitrary raw matrices need not possess the common static factor (2).

An immediate consequence is a refined direct proof of positive joint probe comparison at each fixed order. For the k generic clocks and neighbors in 9d857dfd, the elementary gap operator on the full tensor is $U_j=W_{u^{(j)}}W_u^{-1}$. On the whole space it includes the N exactly stationary all-equal labels, which yield a known common contribution to raw positive moments and zero to the distinct factorial gates. After the same aperture conjugacy, elementary ratio rank differences are at most
\[
       d_j=r_j+r_u+4h\le r_j+17r_u,\qquad j<k;
\]
for pair ratios $U_iU_j^{-1}$ they are at most $d_i+d_j$, and anchor $U_k=I$ has $d_k=0$. Each bounded linear-fractional sensor $a_{N,\alpha}$ in (5) and gate $b_\varepsilon$ in (13) of 9d857dfd preserves a rank bound on the difference of two unitaries by the resolvent identity, with uniform norm ≤$M_r$ or 2. For the raw product-square normalized by N, the trace-norm telescoping argument gives
\[
 |F^{\rm raw}-\widetilde F^{\rm raw}|\le4 M_r^{2(k-1)}N^{-1}\sum_{j<k}d_j .           \tag{7}
\]
Indeed each difference has norm at most twice the uniform bound and trace norm at most twice the rank times that bound; after telescoping take the difference of squares. Including all pair gates yields for the exact factorial gate limits, by the same uniform ε estimate and then finite-dimensional ε↓0 on each side,
\[
 |F^{\rm fact}-\widetilde F^{\rm fact}|\le4 M_r^{2(k-1)}2^{2\binom{k}{2}}N^{-1}\left[\sum_{j<k}d_j+\sum_{i<j}(d_i+d_j)\right]
 =4k M_r^{2(k-1)}2^{2\binom{k}{2}}N^{-1}\sum_{j<k}d_j .                             \tag{8}
\]
The equality uses each of k−1 nonanchor indices in exactly k−1 unordered pairs, with anchor d_k=0. These uniform estimates do not require even finding a common rank-compression subspace of the elementary metric forms; instead (6) lifts the two compatible raw collections jointly to their exact full unitary models. The raw all-equal correction is identical by dimension, positivity is ordinary Hilbert-space positivity, and factorial sensor gates vanish on that whole stationary sector. The original theorem (15) for arbitrary common form compression remains useful even where the compressed operators cease to commute and no compatible full dilation is assumed.

This mechanism is exact at the literal native map and clarifies why the missing global signed contact problem is critical: all contact seams factor through one rank-N static Gram, precisely N−1 in the pair case. The new rank lift means a genuinely native compatible rank-o(N) approximation to the primitive raw exterior clocks would suffice for the whole fixed-order positive limit. No construction of such an approximation or actual evaluation of its microscopic limit follows from these algebraic identities; J₂ and full Sine₂ remain open.
