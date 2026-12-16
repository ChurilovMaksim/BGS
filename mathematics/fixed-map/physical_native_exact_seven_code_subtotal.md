# The exact seven-cell code of the physical map and its geometric form-factor subtotal

**Claim:** `BGS-TRACE-799`. **Date:** 16 December 2026.

## Statement and scope

Let \(L=\begin{pmatrix}3&-4\\-2&3\end{pmatrix}\), \(\lambda=3+2\sqrt2\), and \(\tau=10^{-80}\). We use the ordinary-midpoint Hamiltonian \(g\) and the original fixed-strength map
\[
F=\Phi_g^{-\tau/(2\pi)}\circ L,\qquad
U_N=e^{iN\tau A_N}M_N,
\]
with odd \(N\) and zero boundary character. These are the map and quantization in [FM-001, equations (1) and (4)](fixed_model_symmetry_theorem.md#1-the-unchanged-quantum-operator-and-the-physical-symbol). Put \(B=\tfrac12+\tfrac17\mathbb Z\pmod1\), and let \(C_k\), \(k\in\mathbb Z/7\), be the half-open position arcs centered at \(k/7\), with endpoints in \(B\). The bilateral sharp native name of \(z\) is the sequence of arcs containing the position coordinates of \(F^t z\), \(t\in\mathbb Z\). The same conclusions below hold for the sharp native chain arcs whose endpoints differ from these exact cuts by \(O(N^{-1})\) (for all sufficiently large odd \(N\)); their relation to the original Jacobi chain indexing is stated in [TRACE-551, Scope](physical_native_sharp_chain_forbidden_itineraries_20261211.md).

**Theorem.** Let \(H\) be the near-identity structural conjugacy \(FH=HL\), and put \(v=(0,1/4)\).
1. If \(H(x)\) and \(H(y)\) have the same bilateral sharp native name, then either \(y-x\in\{0,v,2v,3v\}\), or both \(x,y\in\operatorname{Fix}(L^{12})\). Thus a name containing a nonperiodic point or an orbit of least period exceeding \(12\) has at most four preimages.
2. The exact seven-cell partition has injective bilateral coding on a set of full normalized area. The conclusion persists for the \(O(N^{-1})\) endpoint shifts just specified.
3. In the exact **geometric** trace expansion of the unmodified \(U_N\), retain the ordered pairs of periodic roots whose physical sharp native words agree **up to cyclic shift**, counting each ordered pair only once. For the canonical squared tent \(w(t)=16(1-4|t-\tfrac32|)_+^2\), this part of the normalized form factor tends to \(4\). Its pairs on different geometric orbits have exponentially small total absolute weight, uniformly in the canonical clock band.

The last assertion concerns physical periodic-root coefficients in the exact unmodified trace. It does not evaluate the trace of a product with sharp coordinate projections, and it does not assert a value for the full form factor.

## 1. Rigidity of synchronized names

By [FM-001, equation (6)](fixed_model_symmetry_theorem.md#31-hyperbolicity-and-a-quantitative-conjugacy), \(H\) has a periodic lift with \(\|H-\mathrm{Id}\|_\infty\le8400\tau/(2\pi)\). Write \(\epsilon\) for this bound plus the largest allowed endpoint displacement, and take \(\epsilon\le10^{-5}\). For two points with the same name, denote their bare positions by \(q_t,q'_t\) and center \(d_t=q'_t-q_t\pmod1\). Both bare positions lie in the same cut arc enlarged by \(\epsilon\), so
\[
 |d_t|\le D=\tfrac17+2\epsilon<0.143.
\]
There is no ambiguity in this centered difference. Since \(L+L^{-1}=6I\), the numbers
\[
 j_t=6d_t-d_{t-1}-d_{t+1}
\]
are integers, and \(|j_t|\le8D<2\). Put \(r=\lambda^{-1}\) and \(a=(4\sqrt2)^{-1}\). The unique bounded solution is
\[
 d_t=a\sum_{s\in\mathbb Z} r^{|t-s|}j_s.                                      \tag{1}
\]
Indeed the kernel inverts \(6I-S-S^{-1}\) (where \(S\) in this operator denotes the time shift), and a bounded homogeneous solution is zero by \(6\|d\|_\infty\le2\|d\|_\infty\).

Adjacent \(+1\)'s in \(j\) are impossible. At a positive digit \(d_t\ge(1-2D)/6\), so two adjacent positive digits would give \(1\le 7D-(1-2D)/6<0.883\). Change signs to exclude adjacent negative digits. Suppose \(j_t=1,j_{t+1}=0\). Then \(j_{t-1}=-1\); otherwise (1) gives \(d_t\ge a-2ar^2/(1-r)>0.164\). Thus \(j_{t-2}\ge0\). If \(j_{t-2}+j_{t+2}\ge0\), (1) now gives \(d_t\ge a(1-r)-2ar^3/(1-r)>0.144\), again impossible. Consequently the five digits at \(t-2,\ldots,t+2\) must be \((0,-1,1,0,-1)\). The sign and time reversals give the rules for the other zero/nonzero adjacencies. Starting with \((1,0,-1)\), the rule on \((0,-1)\) forces the next \((1,0)\), and the rule on \((1,0)\) forces the next \(-1\); the reflected argument propagates backward. Thus any zero/nonzero adjacency forces exactly a three-cycle. Without such an adjacency the sequence is all zero or contains no zero, in which case signs alternate. Hence the only possibilities for \(d\) are
\[
 d=0,\qquad d_t=\pm(-1)^t/8,\qquad
 d \text{ periodic with one of the six permutations of }(0,1/7,-1/7).            \tag{2}
\]
For the last two claims apply \(6I-S-S^{-1}\) to the alternating and zero-sum three-periodic vectors: their eigenvalues are \(8\) and \(7\).

**The three-periodic displacement.** At both nonzero residues of a grazing displacement in (2), the two bare positions are \(\epsilon\)-close to opposite endpoints of their common exact arc. This follows by choosing representatives in the common enlarged real interval and using their exact distance \(1/7\). At the remaining residue the recurrence \(q_t\equiv6q_{t+1}-q_{t+2}\pmod1\), and \(6B-B=B\pmod1\), put \(q_t\) within \(7\epsilon\) of \(B\). The same holds for \(q'_t\). Snap each bare position to the closest point of \(B\). Its difference from the original position is at most \(7\epsilon\); the recurrence defect of the snapped sequence is a multiple of \(1/7\) modulo one and lies within \(56\epsilon<1/7\) of an integer. It is therefore zero modulo one. The bounded errors obey the homogeneous real recurrence and vanish. Thus both position sequences lie exactly on \(B\) at all dates.

A bare orbit with all positions on \(B\) has at most \(49\) choices of \((q_0,q_1)\) and at most four associated momenta, since \(4p_0\equiv3q_0-q_1\pmod1\). Both position numerators in denominator \(14\) are odd, so \(p_0\) has denominator dividing \(28\). Direct multiplication gives \(L^6\equiv I\pmod {28}\). Both grazing partners therefore belong to \(\operatorname{Fix}(L^6)\).

**The alternating displacement.** Write \(d_t=\sigma_t/8\) with \(\sigma_t=\pm(-1)^t\). For each date choose the lower exact boundary \(b_t\) of the common arc if \(\sigma_t=1\) and its upper boundary if \(\sigma_t=-1\). In compatible lifts the first position is \(q_t=b_t+\sigma_t e_t\), with
\[
 -\epsilon\le e_t\le 1/56+\epsilon .
\]
This uses \(1/7-1/8=1/56\). Because the boundary positions lie in \(B\), the bare recurrence gives
\[
 R_t=6e_t+e_{t-1}+e_{t+1}\in\tfrac17\mathbb Z\cap[-8\epsilon,1/7+8\epsilon]
 =\{0,1/7\}.
\]
If \(R_t=0\), each neighbor \(e_{t\pm1}\le7\epsilon\). At either neighbor \(R\le42\epsilon+2(1/56+\epsilon)<1/7\), so zero propagates. Either \(R\equiv0\) or \(R\equiv1/7\). Bounded invertibility (equivalently, changing signs on alternating dates in the homogeneous equation) gives \(e\equiv0\) or \(e\equiv1/56\), respectively. Thus one of the two bare orbits has all its positions on \(B\): the first when \(e=0\), the second when \(e=1/56\), since then \(q'_t=b_t+\sigma_t/7\). This orbit belongs to \(\operatorname{Fix}(L^6)\). The relative vector has coordinates
\[
 (d_0,\Delta p_0)=(\pm1/8,\ \pm1/8+k/4)
\]
with the same signs, by the first row of \(L\). Directly \(L^4=I\pmod8\), and \(L^2\) changes the relative momentum by \(1/2\) modulo one. The other orbit belongs to \(\operatorname{Fix}(L^{12})\).

Finally \(d=0\) gives \(4(p'_0-p_0)=0\pmod1\) from equality at the next position date. This proves part 1, including the case of nonperiodic competitors.

## 2. A strict mismatch for each nonzero quarter translate

It is necessary here to distinguish the actual nonlinear map from \(L\), for which the horizontal coordinates of all quarter translates coincide. The following explicit witness uses a finite orbit only. The bare root \((1/14,31/35)\) has consecutive positions and momenta
\[
 (5,62),\ (47,36),\ (67,14),\ (5,48),\ (33,64),\ (53,56)\pmod {70},
\]
where each pair is divided by \(70\). The orbit closes after six steps, and the date-zero position is the exact native boundary \(1/14\). For translate \(\ell v\), the momentum at the \(j\)-th date changes by \(3^j\ell/4\pmod1\). Let
\[
 \alpha_j=-g_p(z_j)/(2\pi),\qquad \beta_j=g_q(z_j)/(2\pi)
\]
on the translated bare cycle. From
\(Q_{j+1}=3Q_j-4P_j+\alpha_{j+1}\) and
\(P_{j+1}=-2Q_j+3P_j+\beta_{j+1}\), eliminating \(P\) gives the first-order horizontal correction
\[
 Q^{(\ell)}_0=\sum_{j=0}^5
   \frac{a(r^j+r^{6-j})}{1-r^6}\,
      (3\alpha_j+4\beta_j-\alpha_{j+1}).                                      \tag{3}
\]
Here the index is cyclic and \((Q,P)\) differentiates with respect to \(\tau\), not to \(\tau/(2\pi)\).

The following directed arithmetic enclosures are in units of \(10^{-8}\):
\[
\begin{array}{c|rrrr}
\ell&0&1&2&3\\ \hline
10^8Q^{(\ell)}_0&
[1342344,1342345]&[397186,397187]&[-1847105,-1847104]&[-901947,-901946].
\end{array}                                                                  \tag{4}
\]
For reproducibility, set \(R(q)=(1-\cos14\pi q)(1+\cos2\pi q)\) and
\(W(q)=(1+\cos14\pi q)(1-\cos2\pi q)\), and substitute
\[
 \alpha_j=\tfrac1{100}W(q_j)\sin(2\pi p_j-\alpha_*),\quad
 \beta_j=-7\sin(14\pi q_j)+\tfrac1{10}R_1(q_j)
  +\tfrac1{100}\bigl(R_1(q_j)\sin(2\pi q_j)+R(q_j)\cos(2\pi q_j)
                 +W_1(q_j)\cos(2\pi p_j-\alpha_*)\bigr),
\]
where \(R_1=R'/(2\pi)\), \(W_1=W'/(2\pi)\), \(\cos\alpha_*=-3/5\), and \(\sin\alpha_*=4/5\). For example \(R_1=7\sin(14\pi q)(1+\cos2\pi q)-(1-\cos14\pi q)\sin2\pi q\); \(W_1=-7\sin(14\pi q)(1-\cos2\pi q)+(1+\cos14\pi q)\sin2\pi q\). No interval evaluation of \(\alpha_*\) itself is needed. A rational replay uses a fixed-point scale \(D_*=10^{62}\), rounds every endpoint outward after addition, multiplication and positive reciprocal, encloses \(\sqrt 2\) by consecutive multiples of \(D_*^{-1}\) from the integer square root of \(2D_*^2\), and encloses \(\pi=16\arctan(1/5)-4\arctan(1/239)\) between consecutive alternating partial sums (30 and 12 terms, respectively). In each sine and cosine reduce the argument in turns to \([-1/2,1/2]\), use 18 Taylor terms and enlarge the interval by \(4^{36}/36!\) on each side. The cosine polynomial has degree 34 but its degree-35 coefficient vanishes, so this same Taylor error is valid for both sine and cosine. Apply interval addition to (3) and round outward to \(10^{-8}\). This yields (4). The [exact replay](../../computations/verification/replay_native_seven_code_rigidity.py) independently verifies these enclosing boxes using scale $10^{70}$ and wider Taylor truncation, along with the local Green gaps, modular periods and binary code checks.

The first-order signs imply strict signs at the literal coupling. To see the quantitative margin, denote by \(\delta_\tau\) the periodic displacement of \(\Phi_g^{-\tau/(2\pi)}\). [FM-001, equation (5)](fixed_model_symmetry_theorem.md#3-quantitative-proof-and-complete-symmetry-classification) gives
\(\|\delta_\tau\|_\infty\le400\tau\),
\(\operatorname{Lip}\delta_\tau\le6000\tau\), and
\(\|\delta_\tau+\tau X_g/(2\pi)\|_\infty\le600000\tau^2\) for \(0\le\tau\le10^{-8}\) by flow integration. In maximum Euclidean norm on the periodic six-tuples the inverse of \((u_{j+1}-Lu_j)_j\) has norm at most
\(\sqrt2((1-\lambda^{-1})^{-1}+(\lambda-1)^{-1})=2\), using the stable and unstable geometric series. The periodic continuation is the unique fixed point for the displacement equation in the proper lattice lifts, since its contraction constant is at most \(84000\tau\). It has displacement at most \(800\tau\), and comparison with its linear term gives the error
\[
 2(6000\cdot7\cdot800+600000)\tau^2<10^8\tau^2 .
\]
The continuation agrees with \(H\) on this orbit by uniqueness. Thus at date zero the translates \(\ell=0,1\) lie strictly on one side of \(1/14\) and \(\ell=2,3\) on the other. The pairs \((1,2)\), \((0,2)\), and \((0,3)\) witness mismatch for the three nonzero displacements \(v,2v,3v\), respectively. By continuity, for each such displacement there is a fixed nonempty open set on which the initial positions have different native labels, with uniform positive distance from the relevant endpoints on a smaller open set. These witnesses also work for the displaced cuts once \(N\) is sufficiently large.

Define \(T_\ell=H\circ(x\mapsto x+\ell v)\circ H^{-1}\). Because \(L^2v=v\), \(F^2\) commutes with each \(T_\ell\). An equal-name pair \((z,T_\ell z)\) must therefore have its entire even orbit avoid the corresponding open mismatch set. The map \(F^2\) is mixing for physical area by the area-equilibrium and Markov coding inputs of [stability-weighted periodic equidistribution, §§1–3](weighted_periodic_equidistribution.md). In particular it is ergodic, so the set avoiding any one of these open sets has area zero. There are only three of them, and all non-quarter coincidences lie in the finite set identified in part 1. Removing this null union gives injective bilateral coding. This proves part 2. Injectivity is an almost-everywhere statement, not a claim that every periodic name has only one realization.

## 3. Exact geometric subtotal at the canonical weight

Let \(\mathcal F_m=\operatorname{Fix}(L^m)\). Write the exact rooted orbit expansion of the literal matrix as
\[
 \operatorname{Tr}U_N^m=\sum_{x\in\mathcal F_m}\beta_{N,m}(x),
\]
absorbing into \(\beta_{N,m}\) a common scalar phase when needed. The expansion and the deck and cyclic action identities are in the [exact odd orbit trace, §§3, 5–9](../spectral_research/proofs/research_continuation_2026_10_20/odd_trace_and_algebraic_rigidity.md). Denote by \(\mathcal E_m\subseteq\mathcal F_m^2\) the **Boolean** event that the two sharp geometric words of \(H(x),H(y)\) agree up to some cyclic shift. Repeated witnesses are not counted. Put
\[
 Z^{\mathrm{code}}_{N,m}=\sum_{(x,y)\in\mathcal E_m}
               \beta_{N,m}(x)\overline{\beta_{N,m}(y)},\qquad
 V_N^{\mathrm{code}}=N^{-2}\sum_m w(m/N)Z^{\mathrm{code}}_{N,m}.                 \tag{5}
\]
The normalization and weight are those of [TRACE-672](physical_native_plateau_deficit_7power.md).

**All nonrotation pairs.** If the cyclic match is realized by a shift \(s\), use \(L^s y\) as the synchronized root. If \(x,y\) lie on different geometric cycles, then \(v'=L^s y-x\ne0\). The classification in §1 applies also to nonprimitive periodic roots. Its full list bounds the possible synchronized \(v'\) by a fixed finite set: quarter deck displacements; alternating displacements with denominator \(8\); grazing displacements with denominator at most \(28\). In particular each such \(v'\) is fixed by \(L^m\) and has a positive least period at most \(12\). This is a relative statement in bare coordinates, not a claim that translating a physical orbit by a fixed physical vector preserves the orbit.

For \(v'\in\mathcal F_m\), let
\[
 W_{N,m}(v')=\sum_{x\in\mathcal F_m}
           |\beta_{N,m}(x+v')\beta_{N,m}(x)|.
\]
[The support-sensitive affinity estimate, §1 equation (2)](physical_arithmetic_radical_suppression_20261204.md#1-support-sensitive-physical-affinity) applies to every such \(v'\), not only to directions in the arithmetic radical. It bounds this **positive** sum by \(C\exp(Cm/N^2-c_\tau\sigma(v'))\), where \(\sigma(v')\) is the number of nonzero winding digits of the centered orbit of \(v'\). A nonzero rational displacement cannot have all winding digits zero: that would give a bounded periodic real orbit of the hyperbolic linear map. Since its least period \(p\le12\) divides \(m\), some winding digit recurs at least \(m/p\) times, so \(\sigma(v')\ge m/12\). For every fixed \(s\), the modulus of \(\beta_{N,m}(y)\) can be replaced at uniformly bounded cost by that at \(L^s y\). Indeed the [periodic modulus formula, §1 equations (1), (3), (4)](physical_primitive_diagonal_phase_modulus_joint_20261208.md#1-exact-sector-inputs-and-replication-in-integer-dimension) is a uniform relative estimate with a cyclically invariant leading modulus in \(N<m<2N\). Summing over the finite displacement list and using the upper union bound over the at most \(m\) shifts proves
\[
 \sum_{\substack{(x,y)\in\mathcal E_m\\ y\notin\{L^s x:s\in\mathbb Z\}}}
   |\beta_{N,m}(x)\beta_{N,m}(y)|=O_\tau(e^{-c_\tau' m}),\qquad N<m<2N.           \tag{6}
\]
Multiplicity is used only in this positive upper bound, not in defining (5).

**Rotation pairs, including proper-divisor roots.** If the least period of \(x\) is \(p(x)\), there are exactly \(p(x)\) distinct roots on its cycle, all admitted by \(\mathcal E_m\). The amplitude formula just cited has cyclically invariant leading magnitude
\(r_m(x)=\exp(-S_m\phi_\tau(x)/2)\), subprincipal Birkhoff sum, and action and winding character (the latter exact identities are in [the odd orbit trace, §9](../spectral_research/proofs/research_continuation_2026_10_20/odd_trace_and_algebraic_rigidity.md#9-deck-transformations-and-cyclic-action-phases)). In particular, uniformly for those rotation partners,
\[
 \beta_{N,m}(x)\,\overline{\beta_{N,m}(L^s x)}
                  =r_m(x)^2(1+O_\tau(N^{-1})).
\]
This uses the relative approximation and does not require the coefficient-level remainder itself to be exactly cyclic. The [pressure partition sum, §3 equation (6)](physical_primitive_diagonal_phase_modulus_joint_20261208.md#3-the-gaussian-marginal-under-true-periodic-diagonal-weights) gives \(\sum_{\mathcal F_m} r_m^2=1+O(e^{-c m})\). The same section gives an exponentially small \(r_m^2\) mass for the proper-divisor roots: there are at most \(O(m\lambda^{m/2})\) such roots and the expanding multiplier at each step exceeds \(5\), so \(r_m^2\le C5^{-m}\). Consequently replacing \(p(x)\) by \(m\) in the weighted rotation sum costs \(O(m e^{-c' m})\). Together with (6) this proves
\[
 Z^{\mathrm{code}}_{N,m}=m\bigl(1+O_\tau(N^{-1})+O_\tau(e^{-c_\tau''m})\bigr)
 \quad\text{uniformly on the support of } w(m/N).
\]
Using the original \(N^{-2}\) normalization in (5), the Riemann sum yields
\[
 \lim_{N\to\infty\atop N\ {\rm odd}} V_N^{\mathrm{code}}
 =\int t\,w(t)\,dt
 =\tfrac32\int w(t)\,dt
 =4.                                                                         \tag{7}
\]
The last equality uses the symmetry of the squared tent about \(3/2\) and its integral \(8/3\). This proves part 3.

**Related estimates and boundary of comparison.** [TRACE-497](physical_native_shadow_code_pressure.md) encodes bare position-difference winding centers, rather than equal words of the original sharp geometric position partition; its winding and affinity inputs are compatible with (6). [TRACE-652](physical_native_raw_synchronized_diagonal.md), when comparing formulations, uses a smooth synchronized geometric filter rather than the Boolean native-cell criterion in (5). The actual quantum observable obtained by inserting the sharp position projectors \(P_k\) at every time is different in definition: synchronized sharp quantum paths give
\(\operatorname{Tr}_{\mathrm{HS}}[(\mathcal D_P\operatorname{Ad}_{U_N})^m]\), where \(\mathcal D_P(X)=\sum_kP_kXP_k\). This follows by expanding the superoperator and using \(\operatorname{Tr}_{\mathrm{HS}}\operatorname{Ad}_K=|\operatorname{Tr}K|^2\) for arbitrary \(K\), with \(\operatorname{Ad}_K(X)=KXK^*\). No equality of that observable, or of its cyclic-shift variants, with (5) is proved here. Nor does (7) prove a limit for the full form factor. If its canonical value were to tend to \(8/3\), the complementary geometric subtotal, for roots with different cyclic native words, would have to tend to \(-4/3\). This is an exact decomposition constraint, not an estimate of that remaining signed term.

