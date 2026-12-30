# Actual dimension-imbalanced measured-word tensors and two relative-alignment intersections

Use the original actual finite native unitary, fixed $\tau=10^{-80}$, original explicit TRACE-765 simplified corrected weights $\beta_{m,x}(N)$, exact graded trace machinery, and a fixed small-box Gevrey nonnegative square partition $\sum_a\chi_a^2=1$ of the physical torus. Denote the lossless pair affinity $p(x,y)=\sum_a\chi_a(x)\chi_a(y)\in[0,1]$. We use the actual measured-channel logarithmic depolarization theorem, including its arbitrary inverse polynomial convergence after a larger fixed logarithmic window, and the original unchanged-lift Fourier mark realization.

The first theorem below is a dimension-imbalance bound for a prescribed fixed bipartite graph of shared labels (not a probabilistic replacement of the physical map). The second uses that bound and exact same-orbit graded sewing to estimate actual intersections of two different relative alignments, including overlaps of their observed windows, provided the shift separation is a fixed positive fraction of the window length.

## 1. Physical Weyl-word Choi frame bound at logarithmic duration

For any fixed small-box Gevrey square partition $\{\xi_b\}$, let $B_b=\operatorname{Op}_N((\xi_b)_N)$ be its exact ordinary Weyl Fourier cutoff. Write the physical Weyl-measured channel
$$
             \Theta_B(X)=\sum_b B_b U_N XU_N^*B_b^* .
$$
It is CP, although it need not be exactly trace-preserving. Its completed coherent counterpart $\Phi$ is exactly bistochastic; $\|\Theta_B-\Phi\|_\diamond=O(h)$, $h=N^{-1}$, by the fixed-symbol coherent/Weyl comparison and the $O(h)$ completion term, using direct finite left/right multiplication in the diamond norm. The actual endpoint theorem supplies logarithmic full depolarization in diamond:
$$
         \|\Phi^{s_0}-D\|_\diamond\le C\log N/\sqrt N,\qquad
                  s_0=\lceil C_*\log N\rceil,\quad
         D(X)=N^{-1}\operatorname{Tr}(X)I .
$$
Here $\|D\|_\diamond=1$, $\|I-D\|_\diamond\le2$, and $\Phi D=D\Phi=D$. On its complementary traceless direction the exact block powers thus have diamond norm at most $2\delta_N^{\lfloor s/s_0\rfloor}$, $\delta_N=C\log N/\sqrt N$, including residual dates. The diamond norm is submultiplicative under composition and is a norm on this finite-dimensional operator algebra.

For completeness the scalar selection can be done in that norm. Fix $1>\rho_0>\max(.8,e^{-1/(4C_*)})$. The complementary physical resolvent on $|z|\ge\rho_0$ is bounded by the geometric block series
$C s_0\rho_0^{-s_0}/(1-\delta_N\rho_0^{-s_0})=O(N^{.3})$. On a circle $|z-1|=c/\log N$ or $|z-1|=Kh$, the complementary bound is $O(\log N)$; the scalar resolvent is respectively $O(\log N)$ or $1/(Kh)$. Neumann inversion for the $O(h)$ perturbation from $\Phi$, with $K$ fixed large, and finite determinant homotopy on $|z|=\rho_0,2$ and the circle $Kh$ select a unique simple eigenvalue $\lambda_B=1+O(h)$ outside $\rho_0$. There is no spectrum outside 2 by the elementary step norm bound. Integrating the resolvent difference on the circle $c/\log N$ gives the rank-one Riesz projector $P_B$ with
$$
                       \|P_B-D\|_\diamond=O(h\log N).
$$
The remaining powers have diamond norm $O(N^{.3}\rho_0^s)$ by the fixed contour. Since $\Theta_B$ preserves Hermiticity, its unique simple exterior eigenvalue is real, positive for large $N$. Its exact CP powers imply that $P_B=\lim_{s\to\infty}\lambda_B^{-s}\Theta_B^s$ is CP (the decaying remainder and finite dimension suffice). Write
$$
                   P_B(X)=\operatorname{Tr}(E_B X)\rho_B
$$
with $E_B\ge0,\rho_B\ge0,\operatorname{Tr}\rho_B=1$. This form follows by taking the nonzero positive output of $I/N$ and normalizing it, then using positivity to identify the resulting scalar functional with a positive effect. The diamond distance to $D$ gives $\|\rho_B-I/N\|_1=O(h\log N)$ after normalization by a trace $1+O(h\log N)$, and $\|E_B-I\|=O(h\log N)$ by testing its output trace on arbitrary input states. Consequently the unnormalized Choi matrix of this rank-one superoperator has operator norm at most $C\log N/N$: it is the tensor product $E_B^T\otimes\rho_B$ up to a fixed index convention.

For $s=\lceil C_1\log N\rceil$ with any sufficiently large fixed $C_1$ (depending on the chosen partition), the diamond remainder in $\Theta_B^s=\lambda_B^s P_B+\text{remainder}$ is $O(N^{-3})$, say, and $|\lambda_B^s|\le2$. The unnormalized Choi matrix of a map has norm bounded by $N$ times its diamond norm (apply the map to the unnormalized maximally entangled projector of trace $N$). Thus for the complete actual finite Weyl word frame, writing $K_{\mathbf b}=B_{b_{s-1}}U_N\cdots B_{b_0}U_N$ and letting $V_\xi$ have columns $\operatorname{vec}(K_{\mathbf b})$,
$$
                 \|V_\xi V_\xi^*\|\le C\log N/N,\qquad
                 \|V_\xi\|\le C\sqrt{\log N/N}.              \tag{1}
$$
The identity of the Choi matrix with the sum of the vectorized Kraus rank-one matrices is exact. This proof did not assume that the Weyl channel itself is precisely bistochastic, or ask its distance from exact depolarization to be of order $o(N^{-2})$. A simpler sufficient bound with one extra square-root logarithm also follows by comparing its entire Stinespring word column to the coherent local subfamily: the latter Choi matrix is positive dominated by the completed exact channel's Choi matrix, and the Weyl/coherent stacked column norm discrepancy $O(s/N)$ gives an HS stack discrepancy $O(s/\sqrt N)$, hence $\|V_\xi\|=O(s/\sqrt N)$. Either argument gives the dimension saving required below.

Every fixed product partition $\xi_{\mathbf a}=\prod_{i=1}^{t}\chi_{a_i}$, for a fixed positive integer $t$, is again a nonnegative Gevrey square partition, since $\sum_{\mathbf a}\xi_{\mathbf a}^2=(\sum_a\chi_a^2)^t=1$. Its support is contained in the support of any one of its factors, hence satisfies the same local box condition. Zero functions cause no difficulty. Therefore (1) holds for each such fixed product partition, using a sufficiently large fixed logarithmic duration for their finite collection.

## 2. Bipartite edge-label tensors: dimension imbalance gives a power saving

Fix a finite bipartite graph with parts $X,Y$ of cardinalities $k,l\ge1$, $k\ne l$, total $k+l\le1000$, every vertex incident to at least one edge. Assign each edge a label $a\in\mathcal A$, independently as a summation index (not as a random physical choice). At each vertex $v$, use the product aperture
$$
                 \xi_{v,\mathbf a}=\prod_{e\ni v}\chi_{a_e}.
$$
Define the actual central finite tensor operator for one date by the sum over all edge-label assignments
$$
       W_G=\sum_{\mathbf a}
                 \bigotimes_{v\in X}(B_{v,\mathbf a}U_N)
                     \otimes
                 \bigotimes_{v\in Y}\overline{(B_{v,\mathbf a}U_N)} ,
$$
where $B_{v,\mathbf a}$ is the truncated Weyl matrix of the true product aperture. For each side, assigning labels to all edges is exactly the same as independently assigning an incident-label tuple to every vertex of that side (each edge has precisely one endpoint per side). Thus its row and column sums of squares factor over the vertex families. Each has bound $1+Ch$ by coherent comparison and its square partition, so the two-side tensor row/column inequality yields $\|W_G\|\le (1+Ch)^{(k+l)/2}$ with a fixed constant for this graph.

For a word of $s$ successive edge assignments, write $K_X$ and $K_Y$ for the corresponding tensor products of vertex word matrices. These chronological matrices factor over vertices. The combined side frame matrices with columns $\operatorname{vec}K_X,\operatorname{vec}K_Y$ are precisely tensor products of the vertex frame matrices, up to fixed reshufflings of coordinates and column labels. By (1), at $s=\lceil C_1\log N\rceil$ large enough for every vertex partition, their operator norms are at most $(C\sqrt{\log N/N})^k$ and $(C\sqrt{\log N/N})^l$. Their cross Gram-shaped matrix
$$
                    M=\sum_{\text{edge words}}
                                  |\operatorname{vec}K_X\rangle
                                  \langle\operatorname{vec}K_Y|
$$
has rank at most $N^{2\min(k,l)}$ and operator norm at most the product of those frame norms. Entry reshuffling turns it exactly into $W_G^s=\sum K_X\otimes\bar K_Y$ and preserves Frobenius norm. Hence
$$
              \|W_G^s\|\le \|W_G^s\|_{\rm HS}
               \le C(\log N)^{(k+l)/2}N^{-|k-l|/2}.          \tag{2}
$$
This is a power saving on the **full edge-label sum**, even if its language has full entropy. It uses no cancellation hypothesis for individual semiclassical phases.

Lift each local product mark by the original uncorrected $\mathcal M_{\xi} E_N$ and tensor on the same graph, keeping conjugation on the $Y$ side. Denote the resulting actual step by $\mathcal W_G$. At constant transverse coefficient its common guiding multiplier is the one defining $W_G$ without the guiding unmarked factors, followed by $E_0^{\otimes k}\otimes\overline{E_0}^{\otimes l}$. The guiding multiplier has the same row/column bound just proved, not an absolute sum over edge labels. The tensor bare complement (at least one nonvacuum factor) has norm at most .3 before the tiny literal perturbation. For explicit safety in the bound $k+l\le1000$, the original adapted norm is $\|v\|_*^2=\|P_0v\|^2+\sum_{j\ge0}.3^{-2j}\|D^j(I-P_0)v\|^2$, so $\|v\|\le\sqrt2\|v\|_*$ and the other original comparison is at most $10^{15}$. Thus the original one-factor constant-coefficient perturbation $10^{44}\tau$ in the earlier Hilbert norm is at most $2\cdot10^{-21}$ in the adapted norm. The bare scalar/complement contours $|z|=1/2,2$ have uniformly bounded adapted resolvents (directly $5+2$ suffices on the inner contour by the orthogonal bare blocks and .3 contraction), so each original coefficient-zero band projector differs from its bare vacuum projector by less than $10^{-17}$ there. Telescoping their tensor products and the bare operators for at most 1000 factors keeps the discrepancy far below .01. Hence the full coefficient-zero complementary compression has norm at most .4, with outer projection the product of the original coefficient-zero Riesz projections. The same argument applies to conjugate copies.

The normalized compressed coefficient-zero moment of every finite word is exactly the physical $W_G^s$ by the ordered central vacuum identity of TRACE-766 on every copy. At short lengths on any fixed logarithmic window physical norms are bounded by the foregoing one-step bound; at and after the long physical block in (2) they are at most $C(\log N)^{(k+l)/2}N^{-|k-l|/2}$ throughout the remaining fixed logarithmic window. The full coefficient-zero lifted moment is estimated by the same exact first/last crossing formulas as in the two-copy moving bound, with one or two geometric $.4^j$ inner tails. This yields uniformly bounded full short powers, and the same small bound at twice the physical block length (the long-inner tails cost $C(1+s).4^{s/2-O(1)}$, arbitrarily small by increasing the fixed block constant). No growing-degree word Taylor expansion is used.

The actual lifted one-step tensor differs from its constant coefficient by $O(N^{-1/2})$ in adapted norm: each factor has the actual fixed-gap first-order mark estimate, and the graph and alphabet are fixed finite. Expanding defects in their chronological locations over the bounded coefficient-zero short powers gives error $O(s/\sqrt N)$ for any such fixed logarithmic block. Consequently
$$
             \|\mathcal W_G^{b_N}\|
                       \le C(\log N)^{(k+l)/2+1}/\sqrt N
$$
at a suitable fixed logarithmic length $b_N$, and its shorter residual powers are uniformly bounded. Exact block multiplication gives for every prescribed fixed $A>0$ an arbitrary-power attenuation
$$
           \|\mathcal W_G^s\|=O(N^{-A})
                  \quad(s\ge C_{A,G}\log N) .                \tag{3}
$$
Each single actual $\mathcal W_G$ is nuclear with norm $O(N^{k+l})$ by the finite tensor ideal estimate.

The same definition can be made with any prescribed graded sector assigned to each copy (conjugated on $Y$). If at least one copy is nontrivial, its vertex mark family has row and column norms at most .25, by the graded proof's column bound and the identical row argument $\sum B E E^* B^*\le\|E\|^2\sum BB^*$ after the $O(\sqrt h)$ collective mark discrepancy. The composite product mark is still a square partition. The ordinary families have row and column norms at most 1.001 by the original adapted bare comparison and fixed-family mark discrepancy. Again labels factor on each side, hence the whole graded graph step has norm at most $.25(1.001)^{999}<.69$ if any copy is nontrivial. Its nuclear norm is $O(N^{k+l})$. Thus (3) and bounded residual powers hold for **all** graded choices. This explicit finite graph size condition only safeguards the tiny adapted tensor perturbation and contraction; no assertion uniform in a number of vertices growing with $N$ is made.

## 3. Exact two-shift intersection with disjoint windows, by swap sewing of one actual orbit

For proportional integer clocks $5N/4\le m,n\le7N/4$, $r<\min(m,n)$, and $r\le d\le n-r$, consider the actual corrected pair polynomial
$$
 I_{N,m,n,r,d}=
 \sum_{F^m x=x,F^n y=y}\beta_{m,x}(N)\overline{\beta_{n,y}(N)}
       \prod_{j=0}^{r-1}p(F^j x,F^j y)p(F^j x,F^{j+d}y).
$$
This is the product of the two relative-alignment affine kernels at the same observed start, not an independent extra orbit. Use the fixed graph with one $X$ vertex and two $Y$ vertices, each joined to that $X$ vertex, giving at every date labels $a,b$, product mark $\chi_a\chi_b$ on $x$, and marks $\chi_a,\chi_b$ on the two $Y$ strips. For every fixed $A>0$ and $r\ge C_A\log N$ with the above disjoint-window bounds,
$$
                              I_{N,m,n,r,d}=O(N^{-A}).       \tag{4}
$$

Here is the exact sewing. Assign the graded sector $e$ to $x$, and the **same** graded sector $f$ to each of the two copies of the $y$ strip. Let $\mathcal W_{e,f}$ be the actual triple step of Section 2 for this graph. In the trace of its $r$th power, insert the unmarked returns
$$
                    E_e^{m-r}\otimes
                          \bar E_f^{d-r}\otimes
                          \bar E_f^{n-d-r},
$$
and the operator swapping the last two identical conjugate packet spaces. For trace-class $A,B$, the elementary tensor identity $\operatorname{Tr}[(A\otimes B)\operatorname{Swap}]=\operatorname{Tr}(AB)$ follows first in finite rank by a common orthonormal basis, and then by trace ideal continuity. Expanding the triple word into its edge-label choices proves that this sewn trace equals the sum over label words of the marked $x$-trace times the conjugate of the **one** $y$-trace with chronological word $E_f^{n-d-r}W_{b,f} E_f^{d-r}W_{a,f}$, by cyclic trace. Here $W_{a,f},W_{b,f}$ are the two $r$-date blocks. Thus the original $y$ orbit is sewn at the prescribed relative shift, not replaced by two independent orbit sums. Both $y$ strips have the same Hilbert space and graded sector, so the permutation is unitary even in the adapted norm.

Sum the resulting traces with sign $\epsilon_e\epsilon_f$, **once** for each original orbit (not a second sign for the auxiliary $y$ strip). The exact one-copy graded identity gives the simplified original corrected pair coefficient and its two marked windows. The $x$ multiplier is the truncated Fourier realization of the product $\chi_a\chi_b$; the $y$ multipliers are individually truncated. Their finite scalar pair polynomial therefore differs from the true smooth product by a superexponentially small error after summing labels, uniformly on the roots: the one-date sum differs by $O(e^{-cN^{9/5}})$ from $p(x_j,y_j)p(x_j,y_{j+d})\in[0,1]$, and a telescope gives the same order times $O(r)$ on the full product. This remains negligible after the squared exponential absolute root mass for proportional clocks.

The trace of each sewn sector is bounded by one nuclear triple step $O(N^3)$, the bound (3) for its remaining $r-1$ steps, the unitary swap and the bounded unmarked powers at clocks up to $2N$ from TRACE-765/graded contraction. It is not necessary to take a nuclear norm of $E^{d-r}$ or $E^{n-d-r}$, which might be the identity at an endpoint $d=r,n-r$. Taking the contraction exponent sufficiently large proves (4). This proof handles all sectors and uses the exact original simplified weights, so it avoids any uncontrolled product of one-copy determinant errors.

## 4. Fixed-strip extension to genuinely overlapping shifted windows

Fix $0<\eta\le1$ with $1/\eta\le400$. If the cyclic shift separation satisfies $\min(d,n-d)\ge\eta r$, then the same conclusion (4) holds for proportional clocks and $r\asymp\log N$ with sufficiently large fixed coefficient (depending on $\eta,A$). In the disjoint case this was proved above. Otherwise by interchanging the two matches and relabeling $y$ cyclically we may take $\eta r\le d<r$, $r+d<n$. Write $r=k d+b$ with $0\le b<d$, where $1\le k\le1/\eta$. Split the two actual orbits into consecutive $d$-date strips in the observed regions: the $x$-region has $k$ full strips and one partial $b$-strip when $b>0$; the observed $y$-region from date zero to $r+d$ has $k+1$ full strips and one partial $b$-strip. The unobserved completions have lengths $m-r$ and $n-r-d$, respectively. Within each residue date $t=0,\ldots,d-1$ of the full strips, $x_i$ is compared to $y_i$ and $y_{i+1}$ through the two edge labels, for all active $i$. Thus the active edge graph is a fixed bipartite path with **one more $Y$ vertex than $X$ vertices**.

If $b=0$ this graph has $k$ and $k+1$ vertices throughout $d$ dates, so its full-word norm is controlled by (3). If $b>0$, the first residue dates $0\le t<b$ have the path with $k+1$ and $k+2$ vertices, all copies active; the remaining $b\le t<d$ have the smaller path on the full strips and the last two partial-strip factors are **identity**, not extra unmarked dynamics. The larger tensor product has at most $2k+3\le803$ copies, within the explicit fixed-size bound. These two consecutive operator phases exactly implement the label product at every original compared date. At least one of the two active phase lengths is at least $d/2\ge\eta r/2$. Its active operator power is $O(N^{-A'})$ for any prescribed fixed $A'$ by (3) and a sufficiently large fixed coefficient of $\log N$. Tensoring with identities in the partial-strip factors, when present, preserves operator norm. The other phase is bounded uniformly because all powers have the same complete block contraction plus bounded residual powers, in every graded choice.

For the trace, assign the same sector $e$ to all $x$ strips and the same sector $f$ to all $y$ strips. Close consecutive $x$ strips by the cyclic permutation of their identical packet spaces, with $E_e^{m-r}$ applied after the last strip. Close consecutive $y$ strips similarly with $\bar E_f^{n-r-d}$ after their last strip. For identical Hilbert factors, the trace of a tensor of trace-class operators times a cyclic permutation is the trace of their product in the corresponding cyclic order, by repeated use of the swap identity (or direct basis summation); choose the permutation orientation to order the strips in increasing original date. Thus trace closure recovers exactly the two original orbit words, even when the observed $y$ windows overlap. In the overlap dates the two incident edge factors on a $y$-vertex form the true product aperture as required; its Fourier truncation is used as above. Sum graded signs $\epsilon_e\epsilon_f$ only once per original orbit. This recovers the original simplified pair coefficient by the exact graded identity, with the same superexponential cutoff replacement for the true smooth polynomial.

When $b=0$, take one fully active step in nuclear norm $O(N^{2k+1})$ and all remaining powers and permutations in operator norm. When $b>0$, take one of the first $b$ fully active steps in nuclear norm $O(N^{2k+3})$; this exists even if $b=1$, and avoids a nuclear norm of any identity partial-strip factor. If that first phase is the long one, remove just this one step from its long contraction (its remaining length is still logarithmic of arbitrarily large coefficient). Otherwise the second phase provides the long contraction untouched. The bounded unmarked completions, unitary permutations and fixed graded sector sums cost only fixed constants. Taking $A'$ large compared to the fixed number of copies gives (4). The case of large disjoint shift requires no strip division and works uniformly over the unused long gaps.

This proves actual signed suppression of simultaneous two-shift matches over the whole label alphabet for all relative offsets separated by a fixed positive fraction of the observed logarithmic window, including overlapping windows. It uses the actual lossless measured-channel depolarization in an unbalanced-copy tensor, not a phase-averaged surrogate. The original weights are preserved by graded sewing. No estimate uniform in a growing number of strips or simultaneous shifts is claimed; in particular shifts with $d/r\to0$ and the full nonlinear all-relative-alignment union remain unresolved. The result is a fixed intersection estimate, so by itself it cannot justify dropping higher inclusion-exclusion orders in a signed pair sum or prove the unrestricted BGS plateau.
