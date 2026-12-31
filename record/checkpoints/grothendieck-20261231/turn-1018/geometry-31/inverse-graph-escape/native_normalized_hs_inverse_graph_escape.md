# Actual inverse-winding graph escape in normalized Hilbert--Schmidt norm

**Scoped physical result.** For the true all-base dual holonomies $W_l(\theta)$, consider the pair $(W_l(\theta),W_l(\theta)^*)$, not $(W_l(\theta),W_{-l}(\theta))$. Uniformly for any inner or outer projective automorphism of $PU(N)$, the average squared normalized Hilbert--Schmidt projective error between its image of $W_l$ and $W_l^*$ is at least an inverse square logarithm on an ordinary unweighted nearcritical polynomial box. The proof uses the actual all-base uniform contraction-test frame, the true local affine-leaf identity, nonzero trace anchors, and the absence of affine inversion symmetry of the physical conjugacy pushforward. It does not infer a gap against arbitrary two-adjoint-tape vectors or assert an analogous bound for the full negative-winding pair. In particular $W_{-l}$ cannot be substituted for $W_l^*$ at broad l.

## 1. Statement and native inputs

Write $\|A\|_{2,N}^2=N^{-1}\operatorname{Tr}(A^*A)$ and $Q_R=[-R,R]^2\cap\mathbb Z^2$. Fix the native nearcritical exponent $K=1+10^{-62}$ and take $R_0=\lfloor b_N N^K\rfloor$, for example $b_N=(\log N)^{10}$, $R=\lfloor C_* R_0\rfloor$ with a sufficiently large fixed $C_*$. Let $\alpha$ be any projective automorphism realized by an inner unitary conjugation or an outer conjugation $A\mapsto J\bar A J^*$ in an orthonormal chart (arbitrary unitary J). The same letters denote these exact automorphisms on the lifted unitary group. Then, on the true actual fibre, uniformly in $\theta$, $\alpha$ and large literal tower levels,
\[
 {1\over |Q_R|}\sum_{l\in Q_R}\inf_{|c|=1}\|\alpha(W_l(\theta))-cW_l(\theta)^*\|_{2,N}^2\ge {c_\tau\over(1+\log N)^2}.                        \tag{1}
\]
For inner $\alpha$ the lower bound is dimension-independent and positive. The constants are physical, may be extremely small, and no practical finite onset is claimed.

Inputs: (a) TRACE1253 exact all-base identity (A1), $W_c^*W_{c+k}=U_c^* W_k(\theta+b_c)U_c$ as a relation of the actual fibre unitaries, with harmless chart scalar if one changes trivializations; exact signed boosts preserve normalized trace moduli. (b) TRACE1878 and TRACE1308 give the uniform fixed-label principal-symbol comparison up to scalar to $e(l\cdot h)$ on all bases and the nonzero normalized trace moduli for the anchors $\mathcal A=\{e_2,7e_1,Be_2\}$. This set spans the full integer lattice ($e_1=7e_1-3Be_2+9e_2$ with $Be_2=(2,3)$). The physical $\mu=h_*m_{\rm area}$ has no centrally reflected translate preserving it: TRACE1878 proves trivial translation stabilizer, and invariance under the dual linear map forces a reflection translate in its fixed points, where the known complex $e_2$ Fourier coefficient cannot equal its conjugate up to the allowed sign. (c) The all-base nearcritical box frame for every operator contraction A,
\[
 \mathbb E_{l\in Q_{R_0}}|\operatorname{Tr}(A W_l(\theta))|^2
     =\operatorname{tr}_N(AA^*)+O(\Delta_N)\|A\|^2,\qquad \Delta_N=o(1),             \tag{2}
\]
from `native_connected_group_and_full_irreducible_normalizer_escape.md` §4 and `native_near_critical_ordinary_holonomy_box_depolarization.md` (1). By exact A1, the same statement applies on a translated box $c+Q_{R_0}$, using the corresponding two independently transported charts, or holding the original pair of physical charts fixed and replacing A by $U_c A S_c^*$. This keeps both norms unchanged. It is an operator-contraction-test bound, not a full matrix Gram approximation in operator norm.

## 2. Inner graph has a local finite positive error

For inner conjugation the absence of affine inversion symmetry of $\mu$ implies that some fixed finite label list has a uniformly positive minimum projective inversion error in normalized HS at every physical base. For a contradiction, if not, diagonal-select larger tower levels, arbitrary bases and inner conjugations with errors tending to zero on every fixed list. Absorb the harmless chart scalar by choosing representatives of each fixed-label actual holonomy with principal character $e(l\cdot h)$, which does not change the projectively minimized error. The fixed-label representatives multiply to vanishing normalized HS error (indeed such a fixed principal-symbol product comparison follows by uniform finite holonomy truncations and then smooth Weyl product calculus, or by the fast fixed-winding companion). Take a subsequence of their minimizing unit phases for all integer labels. Unitary product telescopes and fixed-label multiplication show that the limiting phases satisfy $c_{l+k}=c_lc_k$ and hence $c_l=e(l\cdot t)$ for some torus t. Trace invariance and the fixed-label symbol comparison imply $\widehat\mu(l)=c_l\overline{\widehat\mu(l)}$ for every l. This is precisely invariance under $x\mapsto t-x$, contradicting input (b). Thus there is a fixed finite list and a fixed positive error threshold across all bases for inner automorphisms.

At any sliding center c in the outer box use A1 for the fixed-neighbor list. If all errors $d_{c+k}$ and $d_c$ were below half that threshold, take the normalized HS comparison of the two ratios:
\[
 \alpha(W_c^*W_{c+k})\simeq \bar c_c c_{c+k}\,W_cW_{c+k}^*
               =\bar c_c c_{c+k}\, W_c (W_c^*W_{c+k})^* W_c^* .     \tag{3}
\]
Here and below $d_l$ denotes the minimizing HS projective error, and the indicated error in (3) is at most $d_c+d_{c+k}$ by exact unitary telescoping. Conjugate the maps by the fixed chart/transport $U_c$ and by $W_c^*$ to reduce to a single inner automorphism on the shifted base; A1 scalars are absorbed by the projective phase. This gives the forbidden small local inversion fit. Sliding finite-cluster counting proves the positive mean squared error for inner automorphisms.

## 3. Outer scalar phases synchronize by actual boosted trace anchors

For outer $\alpha$, $\operatorname{tr}_N \alpha(A)=\overline{\operatorname{tr}_N A}$. Let $c_l$ be any minimizing unit phase, using compactness. In this fixed common chart use the exact ratio (3) without changing the trace of the ratio. Taking normalized trace gives
\[
 |c_{c+k}-c_c|\,|\operatorname{tr}_N(W_c^*W_{c+k})|\le d_c+d_{c+k}.    \tag{4}
\]
Whenever $k=\pm B^j a$, $a\in\mathcal A$, the trace modulus on the left has a fixed positive lower bound under A1 and boosted covariance (for negative anchors use fixed-label principal character of $-a$, its magnitude is identical). The conclusion uses only that modulus; no scalar calibration of ratios or boosted phases is necessary. For each such edge in the outer box,
\[
 |c_{c+k}-c_c|^2\le C_\tau(d_c^2+d_{c+k}^2).                        \tag{5}
\]

Let $p=\mathbb E_{Q_R} d_l^2$. For any $h\in Q_{R_0}$ use the bounded-digit hyperbolic path exactly as in the actual proper-subgroup escape theorem TRACE inverse-polylog (its §4): split stable and unstable projections, round their scaled images, telescope into $O(1+\log R_0)$ bounded integer digits at signed boost dates $|j|\le C(1+\log R_0)$; expand each digit into the fixed finite anchor generating list $\mathcal A$ and its signed versions. The sum of lengths of all edge steps and companion offsets is $O(R_0)$ by the geometric series. This is an exact integer path fixed by h, independent of microscopic graph errors. Choose $C_*$ so every path starting at a point of $Q_{R_0}$ stays in $Q_R$. For every fixed edge in the path, average (5) over starts $c\in Q_{R_0}$ shifted by its prefix. Both error averages are $O(p)$ since the outer/inner box cardinality ratio is fixed. Cauchy over the complete path then gives
\[
 \mathbb E_{c\in Q_{R_0}} |c_{c+h}-c_c|^2\le C(1+\log R_0)^2p .       \tag{6}
\]
Also $\mathbb E_c d_{c+h}^2\le C p$. Average h in the same inner box and choose a single c for which their sum is bounded by the joint average. At that translated box and its single phase $c_c$,
\[
 \mathbb E_{h\in Q_{R_0}}\|\alpha(W_{c+h})-c_c W_{c+h}^*\|_{2,N}^2
               \le C(1+\log R_0)^2 p.                              \tag{7}
\]
This is the key synchronization with an **unchanged scalar**; it uses inverses, and does not apply to a graph with (W_{-l}) on the other side.

## 4. Recover a normalized-HS transpose defect from operator-contraction frame tests

Write $\alpha(A)=J\bar A J^*$. Taking complex conjugations/adjoints, the outer relation in (7) is equivalent to $T_J(W_{c+h})\simeq\bar c_c W_{c+h}$ for the complex-linear isometric transpose map $T_J(A)=J A^T J^*$. For any $\eta\in\mathbb T$, this map has Hilbert--Schmidt adjoint $T_J^*$ preserving operator norm as well. Let $G$ be an **auxiliary Haar test matrix** on the physical fibre, independent of l; no replacement of the actual winding ensemble is made. The standard exact one-degree identity $\mathbb E_G |\operatorname{Tr}(G^*Y)|^2=\operatorname{tr}_N(YY^*)$ follows from the uniform unitary row/column second moments (or invariance and orthogonality of entries). For $A=(T_J^* -\bar\eta I)G$ we have $\|A\|\le2$, so apply (2) to $A^*$ on the translated inner box and then integrate G. This gives exactly
\[
 \mathbb E_h\|(T_J-\eta I)W_{c+h}\|_{2,N}^2
 =\mathbb E_G\|(T_J^* -\bar\eta I)G\|_{2,N}^2+O(\Delta_N)
 ={1\over N^2}\|T_J-\eta I\|_{\rm HS(super)}^2+O(\Delta_N).          \tag{8}
\]
The final equality uses the same Haar second moments, now viewed in the N²-dimensional vectorized space. Thus the useful identity is obtained from the available **operator-contraction-test** covariance, not by a dimension-losing claim on its arbitrary Hilbert--Schmidt test extension. In the matrix-unit basis the superoperator trace of $J A^T J^*$ is $\operatorname{Tr}(J\bar J)$ (sum its diagonal coefficients $J_{a b}\overline{J_{b a}}$). Its modulus is at most N by unitarity, and the transpose map is a unitary superoperator. Hence the right side of (8) is at least
\[
 2-2/N-O(\Delta_N)\ge1
\]
for large N, uniformly in $J,\eta$. Combining (7),(8) gives $p\ge c/(1+\log R_0)^2$, as claimed. This outer argument is in normalized HS throughout and does not use a Bott-index op-norm obstruction, which alone would not have justified the stated metric.

**Important limitation for the actual negative-winding pair.** In the scalar-free deck gauge, replacing $W_l^*$ by the true $H_{-l}$ changes (4). For example at base zero, the exact A1 scalar for $c,k$ is $e(-\det(c,k)/(2N))$, and integer base translation of $H_k$ has scalar $e(\det(z,k)/N)$. At a boosted anchor $k=L^j d$, pull the base $s_c=P_s c$ back by $L^{-j}$ and round to an integer, keeping the bounded remainder; the fast fixed-label base and inverse comparisons then give the phase ratio (up to $O(N^{-1}+\varepsilon_N)$ divided by the fixed anchor trace modulus)
\[
 {\overline{\operatorname{tr}_N(H_c^*H_{c+k})}\over\operatorname{tr}_N(H_{-c}^*H_{-(c+k)})}
 \simeq e\big(\det((I-2P_s)c,k)/N\big).
\]
The bilinear exponent $q(c,k)=\det((I-2P_s)c,k)$ is symmetric, since $I-2P_s$ is trace zero in dimension two. Thus it integrates to a quadratic scalar compensator rather than a nonzero plaquette curvature. The scalar synchronization in §3 would be to that quadratic phase, not a constant, and moreover $H_{-l}$ is not $H_l^*$ at broadly growing l. Consequently (8) cannot be asserted for this negative-winding pair from the present result. An additional actual opposite-winding joint frame or phase-sensitive bound is required.

**Scope.** The conclusion concerns graph stabilizers, not arbitrary normalized-HS tensors. The fixed-dimensional automorphism classification used only to describe the two candidate forms is classical; no classification of approximate vector stabilizers is asserted. The physical inputs in §1 are existing actual all-base records; the new outer mechanism is the phase synchronization (4)–(7) and the uniform random contraction-test identity (8). No actual BGS pin, full mixed-sign library spectral gap, or evaluation of a Heisenberg-clock canonical trace is inferred.
