# Mixed opposite-winding holonomies exclude polynomially low physical operator rank via their growing Bott flux

**Dynamic consequence, still not full mixed gap.** Use the actual fixed-winding fast flatness theorem `native_fast_fixed_winding_holonomy_flatness_and_multiplicativity.md` and the actual polynomial one-design marginals of TRACE1293. The displayed explicit bounds (8),(10),(12),(13) of that flatness proof extend the multiplication estimate to $C(1+|z|)(1+|w|)(1+\log N)^2N^{-b_*}$; all constants there are absolute apart from the displayed linear displacement factors, ordinary-axis telescopes and fixed kick. Assume this reviewed fast estimate and $b_*>.99$. In the scalar-free ordinary-deck convention put $H_l=W_l(0)$ (up to the fixed linear relabeling from the coordinate-dictionary companion), $E_l=H_l\otimes H_{-l}$ on the **two physical outgoing factors** $\mathbb C^N\otimes\mathbb C^N$. Its balanced adjoint action is exactly the mixed opposite-winding tensor library. For a physical operator $X$ on these two factors, use **unnormalized** Frobenius norm $\|X\|_F=1$. Suppose
\[
 \max_{|l|\le R_N}\|E_l X E_l^*-X\|_F\le C N^{-1/2}(\log N)^C,             \tag{1}
\]
where the polynomial radius $R_N$ includes the actual one-design library and the anchors below (or just test them separately). Then for every fixed $0<\kappa<1/3$,
\[
                 \boxed{\|X\|_{op}^2<N^{-\kappa}\quad\text{for all sufficiently large N}.}\tag{2}
\]
This is a polynomial lower bound on necessary **physical operator singular rank**, not operator-Schmidt rank across the two adjoint tapes. With the new one-sided digit full-$\pm$ library access and exact-log zero-center quasimode criterion, it applies to any candidate all-traceless low-loss half-clock near-mode satisfying (1). It does not exclude full-rank high-entangled modes and therefore does not prove the half-clock norm gap. The arithmetic Bott argument and finite constants are new; no full-rank identification with physical automorphisms is assumed.

## 1. Growing actual anchors and their signed topological flux

Choose $a=\lfloor N^{1/3}\rfloor$, $A_i=H_{a e_i}$ and $B_i=H_{-a e_i}$, i=1,2. The growing multiplication estimate above gives
\[
 \|H_{\pm a e_i}-H_{e_i}^{\pm a}\|\le C a^2\epsilon_N=o(1),\qquad
 \epsilon_N=(1+\log N)^2 N^{-b_*},
\]
by same-axis telescoping and $H_{-e_i}=H_{e_i}^*+O(\epsilon_N)$. Ordinary deck scalar is one along a ray. Also $\|[H_{e_1},H_{e_2}]\|\le C(\epsilon_N+N^{-1})$. For unitaries $A,B$ with commutator norm $\|ABA^*B^*-I\|<1$, define the integer
\[
 \mathfrak b(A,B)=\frac1{2\pi i}\operatorname{Tr}\log(ABA^*B^*),
\]
where log is the analytic Taylor series around I. The determinant of the commutator is one, so this is integer. Along any continuous pair path whose commutator stays within the open unit ball about I, the integer is constant. Since actual fixed $H_{e_i}$ are op-close by $C\tau$ to the ordinary Weyls $G_{e_i}$ up to scalar (as in the stable/unstable short-loop comparison), a short relative exponential interpolation between them has commutator norm $O(\tau+N^{-1})<1$. Hence $\mathfrak b(H_{e_1},H_{e_2})=\sigma$, where $\sigma=\pm1$ is the fixed ordinary Weyl orientation. Multiply every Bott index below by $\sigma$ so all signs are positive.

For powers, the commutator norm is bounded by the product of the power magnitudes times the original commutator norm, by telescoping. Hence all intermediate commutators up to these powers lie at distance $O(a^2(\epsilon_N+N^{-1}))=o(1)$ from I. The exact commutator identity $C(UV,W)=U C(V,W)U^* C(U,W)$, and its other-slot analogue, make the Bott index additive over powers in this range. Indeed if C,D are each within a sufficiently small fixed ball about I, the path $C^t D^t$ defined using their principal unitary powers remains in the unit ball (the log norms bound the distance along the entire path). Thus $\operatorname{Tr}\log(CD)=\operatorname{Tr}\log C+\operatorname{Tr}\log D$ since the exponential determinant identity gives equality modulo $2\pi i$ and this integer is continuous along the path from I. The inverse power indices change sign in that slot (use the commutator inverse and conjugation identities). This proves Bott index $\sigma a^2$ for the positive-positive and negative-negative powered pairs. The op-close growing actual anchors retain these indices under the short relative exponential interpolation. Their commutator norms are $O(a^2(\epsilon_N+N^{-1}))=o(1)$. Therefore
\[
 \mathfrak b(A_1,A_2)=\mathfrak b(B_1,B_2)=\sigma a^2,\qquad
 C_E=C_A\otimes C_B,\quad \log C_E=\log C_A\otimes I+I\otimes\log C_B.       \tag{3}
\]
Here C denotes the group commutator, and the final equality follows by simultaneous diagonalization of the separately acting unitary factors, whose eigenangle absolute values sum to less than $\pi$. In particular $\|\log C_A\|+\|\log C_B\|\le C a^2(\epsilon_N+N^{-1})$.

## 2. Rank-r approximately reducing subspaces have a flux constraint

Let P be an orthogonal projection of rank r on the physical two-factor space, and put $\delta=\max_{l\text{ tested}}\|(I-P)E_lP\|_F/\sqrt r$. For unitary E the two opposite off-diagonal Frobenius norms are equal, by the identity for the squared singular values of $PEP$. Assume $r\delta^2=o(1)$. Write $C_i=PE_{a e_i}P$ restricted to ran P and polar normalize to V_i. The compression has singular values $\sqrt{1-s_j^2}$ where the leakage singular values $s_j$ have sum of squares $\le r\delta^2$. Thus
\[
 \|C_i-V_i\|_1\le \sum_j s_j^2\le r\delta^2 .                            \tag{4}
\]
The subscript 1 is unnormalized nuclear norm. Compression of the full E commutator differs from the product of its four compressed factors by $O(r\delta^2)$ in nuclear norm: insert I=P+(I-P) between the four factors. Every nontrivial extra term leaves P then returns; these two factors each have Frobenius norm $\le\sqrt r\delta$, every other factor is contractive, and $\|FG\|_1\le\|F\|_F\|G\|_F$. There are finitely many terms. Replacing the four compressed factors by their polar unitaries costs the same by (4). Since $\|C_E-I\|=o(1)$, the compressed V commutator $C_V$ remains near I in op norm, and
\[
 \|C_V-P C_E P\|_1\le C r\delta^2.                                  \tag{5}
\]
The cap on $r\delta^2$ is needed for this op-margin assertion, not for individual nuclear estimates.

For completeness the log trace across a compression differs by the same quadratic leakage cost. Put $D=C_E-I$, $q=\|D\|<1/4$. The off-diagonal Frobenius norms of D relative to P are $O(\sqrt r\delta)$ by telescoping its four unitary factors, or equivalently their commutators with P. For $n\ge2$ an exact recurrence for the compressed power defect
\[
 PD^nP-(PDP)^n=(PDP)[PD^{n-1}P-(PDP)^{n-1}]+PD(I-P)D^{n-1}P
\]
holds. Also $\|(I-P)D^{n-1}P\|_F\le (n-1)q^{n-2}\|[D,P]\|_F$ by telescoping the commutator. Iterate the recurrence and use nuclear Cauchy on the second term to get a bound $C n^2 q^{n-2} r\delta^2$. Sum the log Taylor series. Together with (5) and the analytic series Lipschitz estimate $\|\log Z-\log Y\|_1\le C\|Z-Y\|_1$ when both are in a fixed ball $\|\cdot-I\|<1/2$, this proves
\[
 \left|\mathfrak b(V_1,V_2)-(2\pi i)^{-1}\operatorname{Tr}(P\log C_E)\right|
          \le C r\delta^2.                                         \tag{6}
\]
All trace and Frobenius estimates use finite dimensions; no asymptotic spectral-charge spacing is required.

Let $\rho_1,\rho_2$ be the two unnormalized physical marginals of P, with trace r. For each tested l, $\|E_lPE_l^*-P\|_1\le2r\delta$ (rank at most 2r and Frobenius norm at most $\sqrt{2r}\delta$). Partial trace is contractive on Hermitian trace-class matrices. Average the first marginal over the actual polynomial common one-design weights of $H_l$, and the second over the reflected weights for $H_{-l}$, which are allowed by the same uniform library hypothesis. The actual Choi estimate implies a trace-norm error $\epsilon_{fr}r$ with any fixed inverse power for a chosen polynomial radius. Thus
\[
             \|\rho_i-(r/N)I\|_1\le C r(\delta+\epsilon_{fr}).       \tag{7}
\]
Using (3) and partial traces, (6),(7) give
\[
 \left|\mathfrak b(V_1,V_2)-\frac{2\sigma r a^2}{N}\right|
 \le C r\left[\delta^2+(\delta+\epsilon_{fr})a^2(\epsilon_N+N^{-1})\right].     \tag{8}
\]
This is an integer flux constraint for the actual approximately reducing space. If $1\le r\le N/(8a^2)$ then the left side is at least $2 r a^2/N$ since the target has magnitude at most 1/4. In particular
\[
        2a^2/N\le C[\delta^2+(\delta+\epsilon_{fr})a^2(\epsilon_N+N^{-1})].     \tag{9}
\]
For example when $\delta=o(a/\sqrt N)$ and $\delta N\epsilon_N=o(1)$, and $\epsilon_{fr}$ is sufficiently small, this is impossible. The estimate extends to any r with $r\delta^2=o(1)$ as the integer relation (8); it does not force divisibility when r is large.

## 3. Extract a low-rank spectral subspace from a large singular value of the mixed common mode

From (1), the positive physical operator $Z=|X|=(X^*X)^{1/2}$ has ordinary Frobenius norm one and $\|E_l Z E_l^*-Z\|_F\le\sqrt2\|E_l X E_l^*-X\|_F$ by the selfadjoint dilation and the 1-Lipschitz absolute value in HS norm. This is the same exact modulus inequality used throughout the native marginal work. Suppose the largest eigenvalue s of Z satisfies $s^2\ge N^{-\kappa}$ for fixed $\kappa<1/3$ and put $K=\lceil4/s^2\rceil$. There are at most K eigenvalues at least s/2. List their distinct levels in decreasing order, including upper endpoint s and lower endpoint s/2. For each open gap of width $d_j$, let $r_j$ be the number of eigenvalues above its midpoint, counting multiplicity. There are at most K such gaps, their widths sum to s/2, and the ranks $r_j$ are distinct integers in [1,K]. Thus at least one obeys
\[
      \sqrt{r_j}d_j\ge \frac{s/2}{\sum_{k=1}^K k^{-1/2}}
                         \ge \frac{s}{4\sqrt K}\ge c/K.             \tag{10}
\]
The last step uses $K\ge4/s^2$. Let P be its spectral projection of rank r≤K. In the eigenbasis of Z the off-block entries of $[E_l,Z]$ equal corresponding E_l entries times eigenvalue differences, each of modulus at least $d_j$ across this gap. Hence
\[
       \delta\le\max_l\|[E_l,Z]\|_F/(d_j\sqrt r)
                     \le C K N^{-1/2}(\log N)^C.                  \tag{11}
\]
Since $K=O(N^\kappa)$, $r\delta^2=O(N^{3\kappa-1}\log^C N)=o(1)$, $r\ll N/(8a^2)$, $\delta=o(a/\sqrt N)$ because $\kappa<1/3$, and $\delta N\epsilon_N=o(1)$ because $b_*>.99$. Equations (9) and (11) contradict one another. This proves (2). The bound is uniform for all tested l and does not rely on exact stationary spectral charges.

**Actual limitation.** This only removes low *physical matrix* effective-rank candidates. The signed flux of the coupled bare Weyl representation is twice the one-body flux, and large invariant rank multiples of N are compatible with it. A genuinely independent pair of fluxes, or another high-rank coercive mechanism, is still needed. The fixed-degree exact full-holonomy group and one-design alone do not provide such a rate. No deletion of full primitive W6 unmatched residual, no fixed half-clock norm, no $J_2$ or Sine$_2$ conclusion follows. The elementary integer log identities and compression estimates here are independent of any asymptotic symbol expansion; the asymptotic inputs are the native fast holonomy relation and the one-design marginal frame stated explicitly above.
