# Full synchronized language with the unchanged TRACE-765 periodic weights: direct signed deletion by defect expansion

Inherit the actual full-language physical collision nuclear cap, the uncorrected multiplicative fixed Gevrey mark construction, and the original TRACE-765 corrected lift. Fix a finite family \(\chi_a\) of sufficiently small supported local symbols with Gevrey Fourier decay, \(0\le\chi_a\), \(\sum_a\chi_a\le1\), and with a fixed nonempty open loss set where \(\sum_a\chi_a^2\le1-\epsilon_0\). Plateaux equal to one are allowed. Let
\[
        c(x,y)=\sum_a\chi_a(x)\chi_a(y),\qquad
        \beta_{m,x}=\frac{a_{m,x}e^{B_{m,x}/N}}{\sqrt{|\det(I-DF^m(x))|}}
\]
be the ordinary shared-label probability at two positions and the unchanged original explicit TRACE-765 corrected weight. There is a fixed \(C_*>0\) and \(\delta>0\) such that at \(r=\lceil C_*\log N\rceil\), uniformly for integer \(5N/4\le m,n\le7N/4\),
\[
 \sum_{F^m x=x,F^n y=y}\beta_{m,x}\overline{\beta_{n,y}}
       \prod_{j=0}^{r-1} c(F^j x,F^j y)=O(N^{1-\delta}).      \tag{1}
\]
The same bound holds when all same-geometric pairs are excluded, including different comparable clocks and repeated rooted points. At equal clocks the canonical weighted energy of this full-language synchronized rooted pair sector is \(o(1)\). Neither any extra correction to the marks nor a low-entropy or repeated-pattern restriction is present. The loss condition remains essential; no claim about a square-normalized collision with exact identity stationary direction is made. This is the explicit TRACE-765 corrected representation, not an asserted pointwise equivalence with the implicit W6 coefficients.

## 1. Physical Weyl full-language bound

For the proof intermediate cutoff let \(B_a=\operatorname{Op}_N(\chi_{a,N})\) with the fixed Gevrey cutoff \(|d|_\infty\le N^2\) of the uncorrected theorem. It differs from the actual coherent \(A_a\) by \(O(h)\), \(h=N^{-1}\), by the fixed-symbol comparison; both are Hermitian. For the finite family the one-step column operators \(v\mapsto(A_aU_Nv)_a\) and \(v\mapsto(B_aU_Nv)_a\) differ by \(O(h)\); the first has norm at most one by \(\sum A_a^2\le I\), the second at most \(1+Ch\). Iterating into the direct sum of all word histories (each old component receives the corresponding column operator) gives difference \(O(sh(1+Ch)^s)\) between the two whole word-column operators. Summing its squared action on an orthonormal input basis shows that the aggregate Hilbert--Schmidt difference norm over all words of length \(s=O(\log N)\) is \(O(\sqrt N sh)\). Thus the physical collision theorem's aggregate HS mass bound \(O(N^{1-\delta_0})\) holds equally for the Weyl words.

The joint moving WKB rank proof also applies to the actual Weyl marks: omit the coherent heat-symbol correction, retain the same exact plane propagation and Fourier action, and telescope each actual Weyl operator error using \(\|B_a\|\le1+Ch\) over the logarithmic window. The principal symbols and all joint derivative/support estimates are exactly unchanged. One may first use the fixed full smooth Weyl symbol, then replace by its cutoff using the superexponentially small operator norm error; at the polynomial number of words this costs less than any inverse power even in trace norm. The same arbitrary fixed-order WKB/Fourier rank approximation and aggregate HS estimate therefore give
\[
  \sum_{|w|=s}\|B_{a_s}U_N\cdots B_{a_1}U_N\|_1^2
          \le C N^{1-\delta_1},\quad
  \lceil\log_{5.5}N\rceil\le s\le C_0\log N                 \tag{2}
\]
for every fixed upper logarithmic window, with a fixed positive saving. In particular the physical guiding synchronized transfer \(G_N=\sum_a (B_aU_N)\otimes\overline{(B_aU_N)}\) has \(\|G_N^s\|_1\le CN^{1-\delta_1}\) there, and \(\|G_N^s\|\le (1+Ch)^s\) for all \(s\) by the Kraus row inequality and \(\sum B_a^2\le I+Ch\). This is an aggregate statement, not an entropy-bound per-word triangle.

## 2. Coefficient-zero doubled transfer has uniformly bounded powers and long nuclear bounds

Use the original TRACE-765 packet space and uncorrected multiplication \(M_a\) by \(\chi_{a,N}\), \(T_a=M_aE_N\). Its coefficient-zero operator in the transverse Taylor expansion is \(T_{a,0}=(B_a\otimes I)E_0\). Put
\[
       C=\sum_a T_a\otimes\overline{T_a},\qquad
       C_0=\sum_a T_{a,0}\otimes\overline{T_{a,0}}.
\]
The unmarked coefficient-zero transfer \(E_0\) has outer annular projector \(\Pi_0\), and TRACE-765's vacuum coefficient identities give \(C_{\rm vac}\Pi_0 J=I\) exactly. With \(P=\Pi_0\otimes\overline{\Pi_0}\), \(Q=I-P\), the arbitrary-central-word degree-zero identity of TRACE-766, separately on both copies and both annular contours, gives **exactly**
\[
               \Phi_0 P C_0^s P\Phi_0^{-1}=G_N^s             \tag{3}
\]
for every integer \(s\ge0\), with uniformly conditioned doubled identification \(\Phi_0\). This identity is coefficientwise exact for each finite word, so summing synchronized words introduces no remainder. It does not assert that the full coefficient-zero transfer equals its outer compression.

In the adapted tensor norm the bare vacuum complement of \(D\otimes D\) has norm at most .3, and the exact guiding synchronized Kraus sum has norm at most \(1+Ch\). The coefficient-zero unmarked kick and projector differ from their bare counterparts by literal tiny fixed perturbations as in the direct uncorrected theorem. Since \(C_0=(\sum_a B_a\otimes\overline B_a\otimes I)(E_0\otimes\overline E_0)\), the prefactor is one CP guiding matrix rather than the sum of separate norm bounds. Thus \(\|QC_0Q\|_*\le.4=q\) for large \(N\). No nuclear bound on \(C_0\) itself is needed.

The exact first/last crossing formulas (the three block identities of the direct uncorrected theorem) apply with \(C_0,P,Q\). By (3) the outer compression norm is bounded for all \(s\le2N\) using \((1+Ch)^s\), and the Q powers contract geometrically. Summing the one- and two-crossing convolution with \(q^j,q^{i+j}\) therefore proves \(\sup_{s\le2N}\|C_0^s\|_*\le C\). In particular there is no growing factor \((1+\text{tiny})^s\) in the following defect expansion.

Let \(t=\lceil\log_{5.5}N\rceil+b\) with fixed harmless offset and let \(t_{\rm big}=\lceil4\log N\rceil\); set \(s_*=t+2t_{\rm big}+2\). For \(s_*\le s\le C_0'\log N\), split the terms in the same crossing identities into \(L_s\), those with an outer interval of length at least \(t\), and \(R_s\), the remaining ones. In every term of \(L_s\), (2),(3) give a nuclear bound \(CN^{1-\delta_1}\) on that outer interval, all other factor norms uniformly bounded. Every term in \(R_s\) either is all-inner or has a complementary interval of length at least \(t_{\rm big}\). Bound it by \(Cq^{t_{\rm big}}\) in operator norm. There are \(O((\log N)^2)\) terms, so with fixed \(\delta_3>0\),
\[
        C_0^s=L_s+R_s,\quad \|L_s\|_1\le CN^{1-\delta_3},
                    \quad \|R_s\|\le CN^{-3},              \tag{4}
\]
since \(4\log(2.5)>3\). This is sufficient after multiplication by the actual unmarked return, and avoids any use of nuclearity of the coefficient-zero unmarked model.

## 3. Defect expansion gives the unchanged actual pair observable

The actual uncorrected multiplication displacement expansion at fixed radius gaps, together with the original one-step lift Taylor expansion, gives \(\|T_a-T_{a,0}\|=O(\sqrt h)\); the actual and zero marked steps are uniformly bounded. The Gevrey displacement bound is uniform even at cutoff \(N^2\), as proved previously. Consequently the doubled defect \(D_C=C-C_0\) satisfies
\[
                         \|D_C\|=O(\sqrt h)              \tag{5}
\]
by tensor product norm bounds and the fixed alphabet sum. This estimate is for the actual uncorrected base-identity mark, not a rescaled corrected branch construction.

Let \(H=E_N^{m-r}\otimes\overline{E_N}^{n-r}\) be the actual long unmarked return. Its norm is uniformly bounded by the original band comparison; its nuclear norm is \(O(N^2)\) by the actual one-step original nuclear bound and uniform remaining powers, since both return lengths are comparable to \(N\). Choose \(r=3s_*+2=O(\log N)\) (a larger fixed multiple works). Expand \(\operatorname{Tr}(C^rH)\) without commuting factors; group maximal runs of \(C_0\). Terms with \(j\le2\) defects have at least one free run of length at least \(s_*\). Split it as (4). In its \(L_s\) term, take that factor in nuclear norm and \(H\) in operator norm; for its \(R_s\) term take \(H\) in nuclear norm and \(R_s\) in its small operator norm. Other free runs are uniformly bounded, and each defect costs (5). Summing \(O(r^2)\) terms preserves a positive power saving over \(N\). For \(j\ge3\), take \(H\) in nuclear norm, all free runs uniformly bounded, and all defects in operator norm. The total trace bound is
\[
 CN^2\sum_{j=3}^r\binom rj(C\sqrt h)^j=O(N^{1/2}(\log N)^3)=o(N).
\]
Thus \(|\operatorname{Tr}(C^rH)|=O(N^{1-\delta})\) for a fixed positive \(\delta\), without a degree-two parity error of size \(N\), without assuming coefficient-zero nuclearity and without mark-dependent corrections.

## 4. Exact old-weight graph observable

For each common alphabet word, use the exact uncorrected multiplicative graph traces on the two original orbits, with the original unchanged feedback fibres. Their product is exactly the corresponding term of the doubled trace. Dropping each one-side extra graph factor costs \(O(.54^m)\) or \(O(.54^n)\) after absolute summation on that side, since each cutoff base product is bounded by 2. Multiply this exponential error by the **signed** other-side word trace, bounded polynomially by the adapted one-step bound for logarithmic duration and one nuclear return. The number of common alphabet words is polynomial since \(r=O(\log N)\). Therefore the total paired simplification costs exponentially small error, without multiplying by an unsigned second orbit count. Summing the resulting exact old stationary weights over the common alphabet words factorizes their base products into \(\prod_{j=0}^{r-1}\sum_a\chi_{a,N}(F^j x)\chi_{a,N}(F^j y)\). The uniform cutoff error in this full product is superexponentially small \(e^{-cN^{9/5}}\) times a polynomial, so it remains negligible after the two exponential rooted orbit weight sums. This proves (1) at the displayed deterministic logarithmic duration (or a sufficiently large fixed nearby multiple). The product is anchored on the two rooted sequences; it is not the full union of all pairs of shared run starts. No additional primitive-root normalization is asserted. The following separately removes the same-geometric contributions.

## 5. The same-geometric positive correction is smaller at the canonical scale

Put \(c_0(x)=\sum_a\chi_a(x)^2\). Pointwise Cauchy--Schwarz gives \(c(x,y)\le\sqrt{c_0(x)c_0(y)}\). Let \(L_{m,r}(x)=\prod_{j=0}^{r-1}c_0(F^j x)\). The actual positive pressure-zero rooted periodic law has the bound
\[
        \sum_{F^m x=x}|\beta_{m,x}|^2 L_{m,r}(x)
                    \le C(e^{-c r}+e^{-c' m}).             \tag{6}
\]
Indeed the fixed open loss set contains a fixed Markov cylinder, since centered cylinders shrink and the loss set is open (if the stated inequality defines a set containing a nonempty open subset, use that subset). Use the mixing finite Markov coding and Gibbs prefix conditional extension to this cylinder within a fixed next block, as in the paired repeated-marker diagonal proof. Conditional hitting probability is uniformly positive for every admissible preceding prefix by the fixed Gibbs bounded distortion constants and mixing bridges. Each hit costs a factor at most \(1-\epsilon_0\) in the product, while all other factors are at most one. Iterating conditional expectation on disjoint complete blocks within the prescribed interval gives \(Ce^{-c r}\). Rooted periodic cylinder dominance of the true positive inverse determinant weight and exponentially small boundary exceptions transfer this bound as in the maintained weighted periodic theorem. The unmarked feedback has unit modulus, so \(|\beta|^2\) is exactly this inverse determinant weight. This argument concerns a single anchored interval and has no factor \(m\) from union of starts.

For pairs of roots from the same geometric orbit there are at most \(2N\) partners of either root at these clocks. By the product Cauchy bound and ordinary AM--GM,
\[
 |\beta_{m,x}\beta_{n,y}|\prod_{j<r}c(F^j x,F^j y)
       \le \tfrac12(|\beta_{m,x}|^2 L_{m,r}(x)
                      +|\beta_{n,y}|^2 L_{n,r}(y)).          \tag{7}
\]
Summing (7) over the same-geometric pairs and using (6) gives \(O(N(e^{-cr}+e^{-c'N}))=O(N^{1-\delta_4})\) for a fixed positive saving at the chosen logarithmic duration. This holds for repeated roots and different comparable clocks as well as equal clocks; no equality of least period and clock was used. Thus subtracting the same-geometric sector from (1) retains its \(o(N)\) and fixed power saving. The result is a direct synchronized full-language **distinct-geometric signed pair-sector** deletion at the canonical scale, rather than a statement involving an unremoved positive same-orbit component. It does not evaluate arbitrary pairs outside this shared-occupancy window: the marker/plateau union of all starts, no-loss square-normalized collision, primitive-only convention, and the full signed complement remain separate questions. The full fixed-pinned BGS law remains open.
