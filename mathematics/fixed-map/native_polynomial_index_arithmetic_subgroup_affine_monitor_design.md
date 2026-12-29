# Actual polynomial-index arithmetic subgroup monitors: affine gaps and phase-marked design on every prescribed residue coset

**Registry:** BGS-TRACE-1979. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Native arithmetic strengthening.** The previous affine triple theorem constrains a single residue modulo N of the exact collective total-hop coordinate. Here it suffices to observe its congruence modulo K=N/h, where h can grow as a fixed sub-square-root power of N. The corresponding hard projector contains h distinct phase residues spaced by K, rather than a contiguous coarse interval. A high-carrier commutator restores pairing support even when the initial character oscillates at growing h. Together with the exact grid-frequency estimate and the native logarithmic pairing-distance argument, this gives full fixed-order balanced and unbalanced design for marks independently randomized **within arbitrary prescribed cosets of the arithmetic subgroup** h(Z/N). Further surjective linear conditioning on the free subgroup coordinates is permitted. No uniformity for tensor order growing with N, arbitrary contiguous coarse masks, or deterministic fixed pin is asserted.

## 1. Statement and conventions

Fix $0<\beta<1/2$. Let N be odd, h=h_N a positive divisor of N with $ h\le N^\beta$, and $ K=N/h$. Use the unchanged literal $ U_N=e^{iN\tau A_N}M_N$, $\tau=10^{-80}$, and $ Z=W_{v_0}$, $ v_0=(0,1)$, all in the native Weyl convention. For fixed nonnegative p,q, p+q≥1, let
\[
 \begin{aligned}
 &\mathcal W=R_{p,q}(U_N),\quad D_0=R_{p,q}(Z),\\
 &R_{p,q}(U)=U^{\otimes p}\otimes\overline U^{\otimes q},\\
 &P^{[h]}_c=\frac1K\sum_{j=0}^{K-1} e_K(-cj)D_0^{h j},
                    \quad c\in\mathbb Z/K .
\end{aligned}
\tag{1}
\]
The exact P's project to the phase eigenspaces of $D_0^h$, equivalently the union of the h complete $ D_0$phase residues in a fixed congruence modulo K. Their rank is $ N^{p+q}/K=hN^{p+q-1}$ by the modular sum of ± coordinate labels: after fixing every other coordinate, exactly h of the N last coordinate labels meet the prescribed residue. No field arithmetic is assumed.

At each date allow a deterministic residue offset $b^0_j\in\{0,\ldots,h-1\}$ (the coset representative), giving a unitary factor $D_0^{b^0_j}$ besides the subgroup phase mark. For any three residues c_0,c_1,c_2 and adjoining coset offsets b^0_0,b^0_1, define the hard triple
\[
         P^{[h]}_{c_2}\mathcal W D_0^{b^0_1}P^{[h]}_{c_1}
                      \mathcal W D_0^{b^0_0}P^{[h]}_{c_0}.              \tag{2}
\]
A unitary $D_0^{b^0_2}$ at the left endpoint has no effect on its norm.

**Theorem 1.** Uniformly in every allowed divisor, all affine residues and coset representatives, for sufficiently large N:
* If p≠q, (2) has full norm at most a fixed $\rho_{p,q,\beta}<1$.
* If p=q=r, (2) has norm at most $1-c_{r,\beta}/(\log N)^2$ on the complement of the collective physical permutation span $\mathscr P_{r,N}$. On that span it is identity if all c_j=0, otherwise zero. In particular with any nonzero c_j the norm bound is on the full space. The invariant projector is the actual Haar balanced projector Π of rank r! for N≥r. All coset factors reduce and fix its range exactly.

**Theorem 2.** Let $b_j=b^0_j+h u_j$, $ u_j$independent uniform in $\mathbb Z/K$, j=0,…,d−1. Condition on any surjective homomorphism $\Lambda:(\mathbb Z/K)^d\to(\mathbb Z/K)^k$ with any target. The translated phase-marked product is the genuine
\[
                 Y=(Z^{b_{d-1}}U_N)\cdots(Z^{b_0}U_N).
\]
For every fixed degree, its conditional unbalanced moment operator has norm at most $K^k\rho_{p,q,\beta}^{\lfloor(d-1)/2\rfloor}$; its balanced moment operator differs from Π by at most $ K^k e^{-c_{r,\beta}\lfloor(d-1)/2\rfloor/(\log N)^2}$. The mixed trace moments are correspondingly δ_{p=q}p! with errors bounded by those rates times $ N^{p+q}/K$. Thus when $ d/(\log N)^3\to\infty$and $ k=o(d/(\log N)^3)$ all fixed mixed trace moments and the complex trace law converge to the standard circular complex Gaussian, uniformly over all divisors, arbitrary deterministic coset sequence and all such linear maps/targets. In particular every time's residue modulo a polynomially growing divisor h may be prescribed, unlike merely conditioning a sparse list of full phase values. This still leaves a growing free subgroup alphabet K at every date.

## 2. Full powers and the high-carrier pairing-support principle

The proof is an adaptation of the independently reviewed actual TRACE1939 uniform affine monitor and TRACE1932 all-fixed-order logarithmic gap. We supply the changes needed for the new arithmetic grid and its initial high character; using the old fixed-character weak support assertion directly at growing h would be invalid.

Suppose a sequence of hard triple near-survivors has initial unit vector $x\in\operatorname{ran}P^{[h]}_{c_0}$ and two-step squared loss L→0. Let $V_1=\mathcal W D_0^{b^0_0}$, $ V_2=\mathcal W D_0^{b^0_1}$, and $ D'_{-j}=(V_j\cdots V_1)^*D_0(V_j\cdots V_1)$(j=0 gives D0). Set $ x_1=P^{[h]}_{c_1}V_1 x$, $ x_2=P^{[h]}_{c_2} V_2 x_1$. Orthogonal discarded norms add in square, so $\|V_j\cdots V_1x-x_j\|\le\sqrt{2L}$. Exact eigenspace comparisons give for every integer n,
\[
          \|(D'_{-j})^{h n}x-e_K(c_j n)x\|\le2\sqrt{2L},\quad j=0,1,2.       \tag{3}
\]
There is no accumulation in the power. The associated classical one-point groups $\widetilde G_j^u$ are the original physical $G_j^u$ of TRACE1917/1939, with additional deterministic translations of size at most h/N in the conjugating fixed number of maps. This follows directly by writing $V_i$ as the tensor representation of $U_N Z^{b^0_i}$; primitive Weyl powers quantize exact translations by $ b^0_i/N$, and $ U_N=M_N$followed or preceded by its fixed native kick according to the same convention as the existing full-power proof. Consequently for every fixed derivative order and |u|≤1 their classical maps and inverses differ from the original G_j by $ O(h/N)$ in that derivative norm. The constants are independent of b^0_i and h. This is smooth dependence on only the two small conjugating translations in fixed products, not a long-time dynamical estimate.

Use the actual fixed-time full-power Egorov on each physical endpoint with the incoming transpose convention, and extract a subsequential limit of the positive finite Gaussian-frame Husimi probabilities. Equation (3) and the dense grid u=n/K (K≥N^{1−β}→∞) imply invariance of every limit ν under the original $G_j^u$ applied identically to all physical endpoints. Indeed for any fixed u choose a grid approximation, the extra translations tend uniformly smoothly to zero, Egorov for fixed smooth tests is uniform in the fixed group time interval, and the scalar phases in (3) cancel in expectations. We now show every such limit has balanced actual multiset support when p=q, and is impossible if p≠q.

### Bounded h subsequences

If h stays bounded, pass to a constant h=h_0 subsequence. The exact initial phase eigenstate of the physical collective $D_0^{h_0}$ implies a fixed smooth circle constraint
\[
       e\left(h_0\sum_i n_i v_0\cdot z_i\right)=e(a)                 \tag{4}
\]
for ν-a.e. z after a further subsequence of centered $c_0/K$, with charges n_i=+1 outgoing, −1 incoming, and e(u)=exp(2πiu). This is exactly the original proof's fixed-character test applied to its h_0-th power. Invariance under $ G_1^u$, differentiation along its flow on a common rational-time full-measure set and continuity imply $\sum_i n_i F(z_i)=0$, where $ F=v_0\cdot J\nabla\theta_1$ is the actual nonconstant real charge derivative appearing in TRACE1939. Indeed multiplication by nonzero h_0 is harmless. No smooth phase claim with h_N growing is used here.

### Growing h subsequences: high-carrier cancellation

Suppose instead h→∞. We establish the same charge relation without taking a weak limit of the initial high character. For any fixed real t choose an integer n such that $s=n/K$ is the nearest grid time to t/h. Then
\[
                  |hs-t|\le h/K=h^2/N\longrightarrow0.             \tag{5}
\]
In particular $|s|\le C_t/h$ eventually. The exact high-carrier unitary commutator
\[
             (D'_{-1})^{-h n}D_0^h(D'_{-1})^{h n}D_0^{-h}             \tag{6}
\]
fixes x up to norm $O(\sqrt L)$, by (3) for both signs of the powers and telescoping; the projective scalars of the four factors multiply to one. It acts on the physical p outgoing and q incoming endpoint factors by the corresponding one-point commutator (with conjugate representation on incoming factors). Crucially, after cancelling the high carrier, its symbol tends to the **fixed smooth** function $ e(\pm t\sum_i n_i F(z_i))$, sign depending on the consistent pullback orientation and immaterial below. We justify this operator-norm comparison at growing h explicitly.

On one outgoing endpoint the high character is $e(h\phi)$, $\phi(z)=v_0\cdot z\bmod1$, whose Weyl is the exact $ Z^h$ (or its inverse for the chosen orientation). The conjugating group in (6) is a fixed number of native kick conjugations, exact translations and bare covariances, including the small coset translation. The standard exact one-point Weyl sine commutator estimate gives Egorov residual bounded by
\[
             C N^{-2}\sup_{f_\ell}\sum_{k}(1+|k|)^3|\widehat f_\ell(k)|.       \tag{7}
\]
Here f_ℓ ranges over symbols along the fixed finite products and bounded kick time integrals. These are all exponentials $e(h\psi_\ell(z))$ of smooth circle-valued phases with **uniform fixed derivative bounds**, because the composing maps and all their fixed derivatives are uniformly bounded in the bounded group time interval, including coset translations. At any positive fixed integer a, the symbol has H^a norm O_a((1+h)^a), by the chain rule in local lifts (the exponential is globally periodic). For every fixed $\epsilon\in(0,1)$, interpolation of H^4 and H^5 by Fourier Hölder gives H^{4+ε} norm O((1+h)^{4+ε}); Cauchy with the summable Fourier weight $ (1+|k|^2)^{-1-\epsilon}$in dimension two then bounds the sum in (7) by $ C_\epsilon(1+h)^{4+\epsilon}$. The underlying sine/Duhamel estimate is the same exact finite Weyl estimate used in TRACE1932: for each fixed kick Fourier label the cubic sine error is $ O(N^{-2}|k|^3)$; propagation for a fixed kick time and exact translation covariance give (7) using operator norm bounded by Fourier ℓ¹. Choose ε so that $\beta(4+\epsilon)<2$. Then the Egorov error in (7) is $ o(1)$ uniformly, at this growing frequency. This uses one-point error and a tensor product of a fixed number of physical endpoint factors, not a dimension-dependent Sobolev loss on the full p+q endpoints.

The symbol after this conjugation is of the form
\[
         e(h\phi\circ\widetilde G_1^{\pm s})=e(h\phi) A_{h,s}(z),\quad
         A_{h,s}=e\{h(\phi\circ\widetilde G_1^{\pm s}-\phi)\}.      \tag{8}
\]
The phase difference in braces is a well-defined real periodic function for the near-identity group time s in local lifts. Since $\widetilde G_1^{\pm s}-\mathrm{id}=O_{C^a}(s)$ for every fixed a, with uniform constants, and h s is bounded, $A_{h,s}$ has uniformly bounded smooth norms of every fixed order. More precisely Taylor and the $O(h/N)$ difference of native/coset generating fields in each fixed smooth norm give
\[
        h(\phi\circ\widetilde G_1^{\pm s}-\phi)
           \longrightarrow \pm t\,v_0\cdot J\nabla\theta_1=\pm t F
                                      \quad\text{in every fixed }C^a,        \tag{9}
\]
because $h s\to t$, $ h s^2=O(1/h)$and $ h|s|\,h/N=o(1)$. The precise translation and Weyl factors in the original group convention give the signed orientation displayed; F is exactly the same nonconstant native derivative as in the original proof.

Finally multiply the quantization in (8) by the inverse exact Weyl $W_{-h v_0}$ at the right of (6). In the ordinary Weyl character calculus this simply cancels the carrier and multiplies each Fourier term of $A_{h,s}$ by the scalar product phase with modulus-one difference from unity at most $C h|k|/N$. Indeed the integer Weyl label of that term before cancellation is $ k+h v_0$; its alternating pairing with $-h v_0$ equals that of k with $-h v_0$. Ordinary-half Weyl phases, or the prescribed equivalent integer-lift rephasing in the native calculus, give exactly this small argument; no spurious modular-half parity sign is dropped. This is the ordinary integer-label Weyl calculus on smooth symbols used in the original Egorov estimates. Therefore the product differs from $\operatorname{Op}_N A_{h,s}$ by at most $C h/N\sum_k|k||\widehat A_{h,s}(k)|=o(1)$. This comparison does not require the carrier itself to be small in ℓ¹. By (9), one obtains norm convergence to the quantization of $ e(\pm t F)$ in fixed smooth symbol norms. Tensorize with incoming conjugate/transpose signs, exactly as for TRACE1939 physical supports. This proves the claimed approximation of (6).

Since (6) approximately fixes the state, the limit ν obeys $e(t\sum_i n_i F(z_i))=1$ almost everywhere, for every rational t. A common full-measure set for the countable rational list gives $\sum_i n_i F(z_i)=0$. This recovers the *real* charge derivative constraint at growing h, rather than an unsupported limit of (4). It uses the two rate margins $ h^2/N\to0$and $ N^{-2}h^{4+ε}\to0$, not a full-power error multiplied by N.

### Actual multiset pairing support

In either subsequence, condition ν on the finite exact equality pattern strata of physical endpoints, which are invariant under the common native group action. Each equality class representative is Haar and every pair of distinct representatives is product Haar by the maintained native distinct-pair invariant uniqueness (as in TRACE1939). Indeed the one-point conclusion follows also by taking its product with Haar, which gives zero coincidence mass; two distinct classes stay distinct and their conditional pair law has that same uniqueness property. The real F is nonconstant by native first stripe $k_*=(7,-5)$ of $\theta_1$ (the nonzero coefficient survives the actual τ error, and $v_0\cdot Jk_*=7$). Thus the charge relation's variance on a normalized equality stratum is $\operatorname{Var}_{m_0}(F)\sum_C (\sum_{i\in C}n_i)^2$, by pairwise product Haar. It must vanish, forcing every class separately balanced. No higher-order independence of representatives is assumed. If p≠q this contradicts total charge, proving the uniform strict norm gap (2) by compactness. If p=q=r it implies exact multiset pairing support, including all coincidence intersections, for every near-survivor limit. Both bounded and unbounded h possibilities have been covered, so the gap and support scope are uniform across the allowed divisor range.

## 3. Quantitative low-Weyl delocalization on the arithmetic time grid

For p=q=r identify the operator Hilbert space with r-copy tensor Weyl coefficients, and use the exact finite centered Weyl cube. Let $Q_N f$ be the quantum Weyl quantization of a smooth symbol on the $2r$-dimensional r-point phase space, in the normalized HS convention of TRACE1932. As in that proof for any fixed integer a>r,
\[
        \|Q_N f\|_{HS}\le\|f\|_2+C_{r,a}N^{-a}\|f\|_{H^a},             \tag{10}
\]
with exact isometry for symbols supported inside the centered cube. This is the quantum frequency alias estimate on the dimension-N grid; it has not changed when the subgroup mark alphabet K is reduced.

Use the subgroup-grid twisted average of the three exact conjugate powers,
\[
 T_{N,c,b^0}=\tfrac13\sum_{j=0}^2 K^{-1}\sum_{n\bmod K}
                              e_K(-c_j n)(D'_{-j})^{hn}.             \tag{11}
\]
In operator vectorization this is the corresponding adjoint action; (11) is a positive self-adjoint average of exact eigenspace projectors. For the original classical groups denote the similarly weighted circle integral by $T_c=\frac13\sum_j\int_0^1 e(-c_j u) (G_j^u)^{\otimes r}\,du$, with c_j the centered integer representative modulo K (take either consistent representative at the endpoint; K odd here). The reviewed stable classical pair-to-tensor gap of TRACE1932/1939 applies to these integrals uniformly in all integer twists: on the centered space their norm is at most q<1 (scalar phase cancels in the HS dilation comparison), and on the constant line they act by the fraction of zero c_j. Hence for any nonzero c_j they have norm at most $ q_*:=\max(q,2/3)<1$ on the whole symbol space; for all-zero c_j use the centered complement. Their H^s norm for any fixed s is bounded uniformly in twists by a constant depending on s,r from the same bounded smooth group compositions.

We record precisely the modified comparison. At each grid time n/K the fixed-product quantum-to-classical adjoint comparison in TRACE1932 has normalized HS error $C N^{-2}(\|f\|_{H^3}+N^{-a}\|f\|_{H^{a+3}})$, now to the coset-perturbed groups $\widetilde G_j$. The same constant can be used uniformly: these groups have only additional exact translations, with smooth bounds in all used fixed derivative orders, and the same fixed number of native kick Duhamel comparisons and the same quantum alias estimate (10). At a classical grid time replace $\widetilde G_j$ by $G_j$. Their fixed smooth map difference $ O(h/N)$ and a parameter differentiation of the pullback along the intervening short translation paths give
\[
 \|(\widetilde G_j^u)^{\otimes r}f-(G_j^u)^{\otimes r}f\|_{H^b}
                   \le C_b(h/N)\|f\|_{H^{b+1}}                     \tag{12}
\]
for every used fixed integer b≥0. This can be seen by the integral of the derivative in each of the two translating parameters, a first-order smooth differential operator on f conjugated by bounded smooth diffeomorphisms; the chain rule, bounded Jacobians and fixed compositions give the norm bound, uniformly in u. Apply (10) to include this error in HS.

It remains to compare the *weighted* subgroup grid to the original classical circle integral. No derivative of the variable character $e(-c_j u)$ is taken. For $F_j(u)=(G_j^u)^{\otimes r} f$, smooth 1-periodic in u with values in H^b, integration by parts twice gives $\|\widehat F_j(v)\|_{H^b}\le C_b(1+|v|)^{-2}\|f\|_{H^{b+2}}$ for integer v, by the fixed smooth first-order group generator and bounded composition. Absolute time-Fourier summation holds. The weighted grid is exactly the sum of coefficients at $c_j+K\ell$, $\ell\in\mathbb Z$; the integral picks only $ c_j$. For centered $ c_j$and nonzero ℓ we have $|c_j+K\ell|\ge K|\ell|/2$. Consequently the uniform error in H^b is $ C_b K^{-2}\|f\|_{H^{b+2}}$. This is precisely where the arithmetic grid K replaces N; no estimate assumes that c_j stays small. Quantize using (10) with b=0,a. Altogether,
\[
 \begin{split}
 \|T_{N,c,b^0}Q_N f-Q_N T_c f\|_{HS}\le C_{r,a}\big[&
      N^{-2}(\|f\|_{H^3}+N^{-a}\|f\|_{H^{a+3}})\\
       &+K^{-2}(\|f\|_{H^2}+N^{-a}\|f\|_{H^{a+2}})\\
       &+(h/N)(\|f\|_{H^1}+N^{-a}\|f\|_{H^{a+1}})\big].           \tag{13}
 \end{split}
\]
Every constant is fixed independently of c_j, h and b^0_j throughout the specified range. The last term is absent for the zero coset representatives but is retained here.

Choose once
\[
                \tfrac12<\alpha<\min(\tfrac23,1-\beta),\qquad
                         M=\lfloor N^\alpha\rfloor .                \tag{14}
\]
Such a choice exists for every β<1/2. For symbols restricted to the low Weyl cube of radius M all three main errors in (13) cost, respectively, $O(N^{-2}M^3)$, $ O(K^{-2}M^2)$and $ O((h/N)M)$times the L² norm. Their exponents are strictly negative uniformly by (14): $-2+3\alpha<0$, $-2+2\beta+2\alpha<0$, $\beta-1+\alpha<0$. The high Sobolev alias counterparts include an extra $ O((M/N)^a)$.

Iterate the average $n_*=\lfloor c_*\log N\rfloor$ times only on those low test symbols, with a sufficiently small fixed $c_*>0$. For fixed r,α,a, the uniform H^s growth of T_c on the finitely used orders through a+3 is at most $ B^{n_*}$, B≥1 fixed; choose c_* so this growth is smaller than one fourth the available negative powers in all three errors, and smaller than one fourth $ a(1-\alpha)$for the final alias estimate. The telescoped comparison uses only contraction of the exact quantum average and (13) for $ T_c^j f$. The classical L² norm decays $ q_*^{n_*}$on the chosen centered or fully twisted symbol space. Applying (10) at the final classical iterate gives for some $\eta>0$
\[
        \|T_{N,c,b^0}^{n_*}Q_N f\|_{HS}\le C N^{-\eta}\|f\|_2         \tag{15}
\]
for every low-cube f, centered if all c_j=0 and otherwise arbitrary. The small c_*,η are independent of all permitted divisors and coset offsets. This is a fixed-degree artificial average iteration, not Egorov for an N-growing chronological map power.

Equation (3) makes $\|(I-T_{N,c,b^0})x\|\le2\sqrt{2L}$. Self-adjointness, telescoping $ n_*$ such differences, and testing (15) yield low-cube projection norm
\[
        \|L_M x\|\le C(\log N\sqrt L+N^{-\eta})                    \tag{16}
\]
if all c_j=0 and x is centered, or for arbitrary x if some c_j≠0. Right multiplication of the r-copy operator by every physical factor permutation $R_\pi$ commutes with collective U_N, Z powers, coset factors and all subgroup powers, since each is a tensor power of the same one-body unitary. If x is orthogonal to the entire invariant permutation span, $xR_\pi$ is centered for every π; in the nonzero-c case no such initial orthogonality is needed. Consequently (16) holds simultaneously in **each permutation chart** $xR_\pi$, with the same bound. The initial centered restriction in (16) is used only in the all-zero case and is guaranteed by the theorem's complement. No conclusion that all high Weyl coefficients are individually tiny is made.

## 4. Logarithmic distance contradiction at the new grid and coset scales

Suppose the balanced part of Theorem 1 fails uniformly. Choose a sequence of allowed h, coset offsets, affine residues and unit states in the specified invariant complement with $L(\log N)^2\to0$; if testing the full norm for a triple with some c_j≠0, no initial invariant restriction is needed (the uniform full-space version of (16) applies). By §2 every weak Husimi limit has actual multiset-pairing support, and on each invariant equality pattern all distinct representative endpoint pairs are product Haar.

Use exactly the finite list of sixteen native one-point group words, fixed independent of N, from TRACE1931/1932. Their average logarithmic small-chord stretch is at least g>0 at every base point and tangent direction; the maps and inverses have a common Lipschitz bound B, and this positive mean stretch holds for the combined Euclidean length of any fixed list of chords by concavity of log. For each permutation π pairing the r outgoing to the r incoming endpoints, denote the adapted combined torus chord length by $R_\pi$. Use the same capped log sum of the fixed-chart tests
\[
 a_\delta(z)=\sum_{\pi\in S_r} f_\delta(R_\pi(z)),\qquad
 f_\delta(R)=-\int_\delta^{r_0}\chi(R/s)\,ds/s,qquad
                 \delta=M/(C_1N),                                 \tag{17}
\]
with C_1 large fixed, small fixed r_0>0, smooth cutoff χ equal to one on [0,1/2] and zero on [1,∞). The standard TRACE1932 estimate is $\|\operatorname{Op}_N a_\delta\|=O_r(|\log\delta|)$; the change of each capped log under any actual fixed word is bounded by log B. The symbol Fourier ℓ¹ norms for a scale-s cutoff and pullbacks by these fixed words, weighted by Fourier degree j, are $ O_r(s^{-j})$: rescale relative coordinates d=s b, use bounded derivatives of the rescaled quotient $[F(z+sb)-F(z)]/s$ on fixed compact b-support, and sum Fourier bounds as in that proof. Fixed perturbations of word parameters change these estimates by an extra O(parameter change), with an extra s^-1 allowed for the difference test. This applies also to the small translations in coset-perturbed word conjugators, whose uniformly smooth derivatives were checked in §2. There is no new growth in word length.

Realize each word with the **actual subgroup quantum generators**: round every original group time to a multiple of 1/K, retain the actual coset-perturbed conjugated groups $D'_{-j}$, and use the corresponding h-multiple quantum powers. Their physical test comparison with the original classical word now costs at most
\[
                 C_r(N^{-2}\delta^{-3}+K^{-1}\delta^{-1}) ,          \tag{18}
\]
from the exact Fourier sine residual for fixed kick products and the rounded-time and coset-translation perturbations of size O(h/N)=O(1/K). This is the original scaled TRACE1932 estimate with the sole substitution K for N in parameter rounding, justified by the smooth rescaled quotient above. Both errors tend to zero: $N^{-2}\delta^{-3}=O(N^{1-3\alpha})$, $ K^{-1}\delta^{-1}=O(h/M)\le C N^{\beta-\alpha}$. The coherent-frame anti-Wick comparison remains $ O(N^{-1/2}\delta^{-1})=O(N^{1/2-\alpha})\to0$by the unchanged finite Gaussian moments. Every exact word from the subgroup generators fixes x up to a unit scalar and $ O_r(\sqrt L)$from (3) and its finite length. Therefore the expectation change of the capped log observable is $ O_r(\sqrt L\log N)=o(1)$, regardless of those scalar phases. Equations (17)–(18) give the same zero average classical capped-log drift in the positive Husimi probabilities as in TRACE1932.

The lower cap of each pairing chart is negligible by (16) and the exact paired coherent ambiguity convolution: with C_1 large fixed, measured $R_\pi\le B\delta$ forces all true Weyl labels of the paired expansion of $xR_\pi$ into radius M, or an ambiguity displacement of size at least M/2. The reference ambiguity law has centered squared moment O(N), hence by Chebyshev and the finite r union the probability is bounded by
\[
                    \|L_M(xR_\pi)\|^2+C_r N/M^2=o(1).             \tag{19}
\]
Here α>1/2 is essential. No future support inference from a fixed physical coordinate alone is used.

Finally choose r_0 so small that the weak limit mass where a nonzero diagram distance is below $2B r_0$ is arbitrarily small. This follows exactly as in TRACE1932: on every equality stratum two distinct representative points are product Haar, so such bad mass is $O_r(B^2r_0^2)$; at least one diagram vanishes by actual multiset pairing support. The open good set where every chart distance is either $<r_0/(2B)$ or $>B r_0$, and at least one is small, has liminf mass at least $1-O_r(B^2r_0^2)$. Remove all lower-cap exceptional sets (19). On each remaining small chart the word average increases its capped log by at least g (both distances in its exact logarithmic range), and every large chart contributes zero. Outside the good set the total drift is at least $-r!\log B$. By the fixed choice of r_0 the liminf drift is therefore ≥g/2, contradicting its o(1) value. This completes the uniform logarithmic norm bound (2) for the balanced permutation-complement space. Failure of a full bound when any c_j≠0 is treated by the same argument using the full (16). On the invariant span the factor actions are exactly known, as stated. All parameter choices admit the same positive α,η and word list for the entire indicated β range.

## 5. Exact affine conditioning within every coset

For independent u_j uniform modulo K, summing $R_{p,q}(Z^{b^0_j+h u_j}U_N)$ with the normalized character $e_K(-c_j u_j)$ gives exactly $D_0^{b^0_j} P^{[h]}_{c_j}\mathcal W$, since D0 powers commute. For any surjective $\Lambda:(\mathbb Z/K)^d\to(\mathbb Z/K)^k$, fibre probability is $ K^{-k}$and its normalized indicator is $\sum_{\xi\in(\mathbb Z/K)^k}e_K(\xi\cdot(t-\Lambda u))$. Thus the conditional tensor operator is the exact sum over ξ of chronological products of the above factors with $ c=\Lambda^{\mathsf T}\xi$, times the target scalar. The transpose is injective by surjectivity (if $\Lambda^T\xi=0$, pair ξ with every element in the image), valid also at composite K. The invariant term on the balanced permutation span is therefore precisely Π from the unique zero calendar; for the remaining complement use triangle over the $ K^k$terms of this exact finite character sum. Group the internal transitions into $\lfloor(d-1)/2\rfloor$ triples, sharing idempotent midpoint projections as in the actual affine theorem; all adjoining coset powers commute with their own midpoint projector and are unitary. Theorem 1 gives the rates in Theorem 2. At every individual calendar, including after subtracting Π on its zero calendar, the range is contained in the last affine projector, so the trace error carries rank at most $N^{p+q}/K$ times that term's norm. Summing termwise gives the stated trace moment bounds. Thus balanced limit moments p!, unbalanced zero; moment tightness, higher-even-moment UI and Gaussian determinacy proceed exactly as TRACE1939. Since $\log K\asymp_\beta\log N$, the stated growth corridors overcome both the $ K^k$ and fixed trace-dimension costs. No independence of marks after conditioning, no vector-space rank over a nonfield, and no inferred pin value from the smaller algebraic alphabet.

**Scope.** The new control concerns arithmetic congruence projections with h separated entire phase residues and coset marks of size K=N/h still tending as a power of N. The earlier actual coarse contiguous strip obstruction does not conflict: the support of a fixed high-character congruence is a widely separated lattice of phases, not a short interval, and its high-carrier commutator is load-bearing. The theorem does not evaluate arbitrary subsets of h residues, larger divisor exponent, growing tensor order, nor conditioning the entire free-coordinate word to the pin. The coset sequence may be prescribed completely at the constrained low residues while the high subgroup marks remain random; this does not assert fixed U_N^d Gaussian statistics.

**Dependencies.** Actual TRACE1939 affine triple gap, projective all-power relation, twisted classical pair-to-tensor average gap and finite character conditioning; TRACE1932 fixed-degree alias, full-power Egorov, all-r low-Weyl and scaled compensated-log pairing proof; TRACE1917 true classical stripe derivative and distinct-pair invariant rigidity; exact ordinary integer-lift Weyl product from the odd trace and algebraic rigidity proof, §§2 and 5, and finite Gaussian-frame covariance from those sources. The arithmetic subgroup, high-carrier support and new grid/coset error rates are given above; existing low-frequency support on its own does not imply this growing-h theorem. Finite and Lean kernels concern the integer-grid and carrier/rate bookkeeping only, not the native semiclassical gap or unrestricted BGS.
