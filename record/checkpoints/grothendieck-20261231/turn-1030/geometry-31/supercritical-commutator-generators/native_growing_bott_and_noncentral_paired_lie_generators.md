# Growing winding Bott flux gives genuine noncentral supercritical holonomy Lie generators at the broad near-mode scale

**Actual physical statement.** The growing-pair estimate (2) of `native_scaled_bott_negative_winding_graph_and_fundamental_pair_gap.md` (SHA fa1f6cbed5987ad593e6b5b3ac8f32788e9c7cee4fa6d2b574e86d8a493a1744) allows an integer index transfer by *incrementing one winding at a time*, without accumulating the large errors of a long power approximation. At any real base in the literal scalar-free family $H_l(x)$, for a fixed label f and every winding $|l|\le N^\alpha$, $0<\alpha<b_*$, the actual commutator of $H_l$ with $H_f$ has small operator distance to I and its Bott integer is exactly the ordinary signed determinant. For actual axes f whose coherent principal trace has strictly positive modulus, this forces a **noncentral normalized HS defect of order $|\det(l,f)|/N$**, with an actual Hermitian log-generator lower bound. On a suitable supercritical sequence of boosted fixed labels of size $N^\alpha$, $\alpha>1/2$, the ordinary commutator is near identity but has noncentral part of order $N^{\alpha-1}$, larger than the natural $N^{-1/2}$ near-mode scale. The full mixed-sign winding library $\operatorname{Ad}H_l\otimes\operatorname{Ad}H_{-l}$ consequently forces genuine same-sign-type paired noncentral Lie-generator constraints on near-invariant two-adjoint vectors. This does not prove that the resulting Lie generators independently span the two factor algebras or yield the full broad gap. The stronger outer graph witness at this scale is an additional consequence; it does not resolve arbitrary four-endpoint modes.

## 1. Exact growing determinant index without power-error accumulation

Use the exact base-dependent scalar-free holonomies $H_l(x)$ and the ordinary deck $G_l$ of the preceding sources, with $\varepsilon_N=(1+\log N)^2 N^{-b_*}$, $b_* > .99$. We proved (with all bases uniform) the global growing-pair bound
\[
 \|H_l H_f -e(-\det(l,f)/(2N))H_{l+f}\|
        \le C(1+|l|)(1+|f|)\varepsilon_N.                            \tag{1}
\]
All fixed real bases are included; charts change only projective scalar for the true dual W family. For fixed f and $|l|\le C_0 N^\alpha$, (1) in the two orders implies
\[
 \|[H_l,H_f]\|\le C_f(1+|l|)\varepsilon_N+C_f |l|/N=o(1).           \tag{2}
\]
In particular $C_{l,f}=H_l H_f H_l^* H_f^*$ is in the principal-log ball, uniformly l in this range. Its integer $I(l,f)=\operatorname{Tr}\log C_{l,f}/(2\pi i)$ is well-defined. Write $s(l,f)$ for the integer index of the ordinary Weyl commutator $G_lG_fG_l^*G_f^*$ whenever $|\det(l,f)|/N$ is small; explicitly $s(l,f)=-\det(l,f)$ in the displayed deck phase convention. Its sign is immaterial to the norm estimates but is fixed consistently.

We show $I(l,f)=s(l,f)$. Take an integer unit-axis path from zero to l of length $O(|l|)$ staying in the fixed-size enlarged box of (2). For each step $l'\to l'+e$ (signed axis direction e), (1) says $H_{l'+e}$ is within $O_f((1+|l'|)\varepsilon_N)=o(1)$ of a scalar times $H_{l'}H_e$ in op norm. The commutators with $H_f$ of both chosen unitaries lie in a small log ball by (2), and the short norm-geodesic between them keeps the commutator inside that ball by ordinary unitary norm telescoping. Thus their indices agree *exactly*, not approximately. The identity
\[
 C(H_{l'}H_e,H_f)=\operatorname{Ad}(H_{l'})C(H_e,H_f)\,C(H_{l'},H_f)
\]
and the principal-log additivity for two near-I unitaries (proved in the preceding scaled Bott source) give $I(l'+e,f)=I(l',f)+I(e,f)$; the index of the product agrees because both factors and their connecting product-log path stay in the ball of radius $1/2$. For two elementary axes the exact leaf norm tails give uniform $O(\tau)$ closeness to their ordinary deck pair, so the elementary integer agrees with the bare flux by the same norm-homotopy argument. For arbitrary fixed f, apply this same **finite** incremental axis and log-additivity argument in the second variable, with e fixed: all label sizes remain fixed constants and their multiplication and commutator errors tend to zero by (1),(2). Thus $I(e,f)$ agrees with the ordinary signed determinant even for large fixed f without a smallness assumption on $\tau|f|$. Start $I(0,f)=0$. Every step has exact integer additivity, so there is no summation of its op approximation errors and no limit exchange of growing power and dimension. Consequently
\[
 \boxed{\operatorname{Tr}\log C_{l,f}=2\pi i\,s(l,f),\qquad
       |l|\le N^\alpha,\quad 0<\alpha<b_*.\ }                    \tag{3}
\]
The same holds for the actual negative pair $(-l,-f)$, whose signed determinant is identical. In the true dual coordinates replace $l,f$ by $Jl,Jf$ from the dictionary; $\det J=1$, and all commutators ignore the chart scalars.

## 2. Positive normalized HS noncentrality from an exact trace identity

Choose a fixed nonzero winding f with uniform actual trace floor
\[ |\operatorname{tr}_N H_f(x)|\ge c_\tau>0 \]
for every base and sufficiently large literal tower levels. For example take the dual physical $e_2$ anchor after the fixed coordinate map: the actual all-base fixed-character comparison and TRACE1878 yield its explicit nonzero complex leading Fourier coefficient; chart scalar does not affect its modulus. This is a fixed map constant, NOT an assertion that the literal small-$\tau$ floor is numerically visible at moderate dimensions.

Let $C=C_{l,f}$ and $m_C=\operatorname{tr}_N C$. The identity $C H_f=H_l H_f H_l^*$ gives $\operatorname{tr}_N(C H_f)=\operatorname{tr}_N H_f$ exactly. Put $D_C=\|C-m_C I\|_{2,N}$, using normalized HS. The exact trace identity and Cauchy--Schwarz give
\[
             |1-m_C|\,|\operatorname{tr}_N H_f|\le D_C.            \tag{4}
\]
Since $\|C-I\|=o(1)$, also $|m_C-1|=o(1)$. Choose the same principal log for this scalar and for C. On the common radius-$1/2$ ball the log power series telescopes in normalized trace norm, giving
\[
 |\operatorname{tr}_N\log C-\log m_C|
     \le C \|C-m_C I\|_{1,N}\le C D_C,\qquad
 |\log m_C|\le C |m_C-1|.                                        \tag{5}
\]
Use (4) and (3) in (5) to obtain the desired noncentral estimate
\[
 \boxed{\ D_C=\inf_{z\in\mathbb C}\|C-zI\|_{2,N}
          \ge c'_{\tau}{|s(l,f)|\over N}.\ }                       \tag{6}
\]
There is no invalid subtraction of a crude $O(\|C-I\|^2)$ scalar error, which could exceed the target for large l. The normalized trace of the logarithm is exact and the scalar comparison is controlled by the **actual projective defect itself** through (4).

Define the Hermitian principal log $K_{l,f}= -i\log C$ and its signed scalar mean $h_{l,f}=2\pi s(l,f)/N$. Its centered part $K_{l,f}^0=K_{l,f}-h_{l,f} I$ obeys
\[
 \|K_{l,f}^0\|_{2,N}\ge c''_\tau |h_{l,f}| .                       \tag{7}
\]
Indeed on the small operator log ball the exponent is Lipschitz in normalized HS between Hermitian arguments by the exact unitary Duhamel integral: $\|e^{iK}-e^{ih}I\|_{2,N}\le\|K-hI\|_{2,N}$. The left side dominates the infimum in (6). In particular when $|s(l,f)|\asymp N^\alpha$ the rescaled traceless Hermitian generator $A_{l,f}=K_{l,f}^0/h_{l,f}$ has normalized HS norm bounded below by a positive literal constant and operator norm at most $C N^{1-b_*}(1+\log N)^2$ from (2) and the principal log (plus an immaterial constant). This is a true physical noncentral generator, not just nonzero scalar Bott flux. For every fixed $\alpha>1/2$ a positive fraction of the ordinary label box of radius $N^\alpha$ has $|s(l,f)|\ge c_fN^\alpha$, so these noncentral lower bounds hold on a macroscopic fraction of that box.

## 3. Actual boosted paired generators and their near-mode constraint

Take an elementary label e whose unstable projection has nonzero determinant with f (any nonzero rational f has this property for a nonzero unstable projection). Set $l=B^j e$ in the dual convention, with $j=\lfloor \alpha\log_\lambda N\rfloor$ (use the corresponding $L^j$ boost of scalar-free labels). Then $|l|\asymp N^\alpha$ and $|s(l,f)|\asymp N^\alpha$; adjust j by a fixed offset to fit the preceding box if necessary. Both $H_l$ and $H_{-l}$ are exactly common-clock conjugates of the fixed $H_e$ and $H_{-e}$. The fast fixed-label multiplicativity gives $H_{-e}=H_e^*+O(\varepsilon_N)$, hence $H_{-l}=H_l^*+O(\varepsilon_N)$ **for this particular boosted fixed label**; similarly $H_{-f}=H_f^*+O(\varepsilon_N)$. This inverse relation is not asserted throughout the (N^\alpha) label box. Therefore
\[
 C_{-l,-f}=(H_lH_f)^* C_{l,f}(H_lH_f)+O_{op}(\varepsilon_N),        \tag{8}
\]
by the exact finite commutator identity for both adjoints and unitary product telescope. Both indices are identical by (3), and their commutators are in the small log ball. The operator-norm log Lipschitz estimate there, followed by rescaling, gives
\[
 A_{-l,-f}=(H_lH_f)^* A_{l,f}(H_lH_f)+O_{op}(N^{1-\alpha}\varepsilon_N).                  \tag{9}
\]
This last error tends to zero for the supercritical range.

On the actual two adjoint tapes put $E_l=(\operatorname{Ad}H_l)\otimes(\operatorname{Ad}H_{-l})$ as in the one-sided digit access theorem. The exact group commutator of $E_l,E_f$ is
\[
 E_lE_fE_l^*E_f^*=(\operatorname{Ad}C_{l,f})\otimes(\operatorname{Ad}C_{-l,-f}).          \tag{10}
\]
Because both commutators are op-close I, their actual Hermitian logs have sufficiently small norm that the principal logarithm of (10) is exactly the sum of the two adjoint generators, i.e. $i(\operatorname{ad}K_{l,f}^0\otimes I+I\otimes\operatorname{ad}K_{-l,-f}^0)$; one may verify this directly in physical eigenbases of the two K's, where every eigenphase sum is of modulus less than $\pi$. Scalar components cancel in each adjoint. If a simultaneous near mode X has $\|(E_l-c_l I)X\|+\|(E_f-c_f I)X\|\le\delta$ for arbitrary unit scalar phases, the group commutator has defect from I on X at most $2\delta$ by the exact unitary product telescope; the scalar phases cancel. The scalar log/phase inequality on the small spectral arc yields an analogous bound for the logarithm on X. Dividing by $|h_{l,f}|$ gives
\[
 \boxed{\ \|(\operatorname{ad} A_{l,f}\otimes I+I\otimes\operatorname{ad} A_{-l,-f})X\|
                      \le C_f N^{1-\alpha}\delta .\ }              \tag{11}
\]
Thus for near modes whose winding observation defect is $O(\operatorname{polylog}N/\sqrt N)$, the right side is $o(1)$ at any fixed $\alpha>1/2$. This supplies actual noncentral paired Lie directions, whose normalized HS size is bounded below independently of dimension. They are true long holonomy commutators, not unproved identifications with local one-step semiclassical rectangles. The product-companion fast digit access permits these polynomial winding observations if its near-Floquet/local hypotheses hold. The result also applies to a finite or suitably controlled set of such choices l,f, keeping their explicit errors.

An additional consequence of (3) is the scaled outer projective graph witness with just **one** growing boosted axis l and a fixed f: by exact transfer of integer indices as in the preceding Bott graph theorem, the negative pair carries the same integers and outer conjugation reverses them. Since $|s(l,f)|\asymp N^\alpha$, its normalized HS graph error is at least $c N^{\alpha-1}$, using trace-log Lipschitz and normalized HS to trace-norm inequality. Sliding centers using true A1 ratios as in that theorem yields average squared outer graph error $\gtrsim N^{-2(1-\alpha)}$ on any broad box containing these offsets with a fixed-width margin. Inner graph error remains constant via TRACE1878. The broad fundamental pair singular-norm gap proved there can therefore be sharpened to $1-c N^{-2(1-\alpha)}$ for any fixed $1/2<\alpha<b_*$ on the same broad box. The two-vector polar whitening proof is unchanged. This power can be chosen very small because $b_*$ is close to one; no dimension-independent gap is asserted for the outer type.

## 4. Boundary for additive generator families

Equations (6)–(11) construct genuine noncentral directions and same-sign-type constraints; they do not prove that directions from distinct boosted labels have independent Lie spans or that their joint paired Lie algebra separates both physical copies. The additive identity for the *integer index* is exact, but the **noncentral logarithm** itself need not obey the same additive rule. A direct operator approximation via $H_{l+w}\simeq H_l H_w$ has error $O((1+|l|)(1+|w|)\varepsilon_N)$; after normalization by $h_{l,f}$ this need not tend to zero even when w is fixed. It cannot be used to replace a long family of Lie generators by a classical linear action derivative or by a sum of independent single-clock curvature terms. The phase quotient and true nonlocal conjugations in (9) remain genuine. Establishing independent mixed-sign Lie action, or a gap for arbitrary correlated four-physical-endpoint vectors from these noncentral directions, is the remaining step. No full mixed adjoint norm gap, unheated signed half-period cancellation or full unmarked BGS conclusion is inferred.
