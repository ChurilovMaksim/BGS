# Deterministic coupling-angle criterion for the positive microscopic pin

**Registry:** BGS-TRACE-1556.

**Status:** conditional native reduction. No bound on the new joint level-set budget is established. No claim of native tightness, signed canonical evaluation, or literature priority. The subsequent nonnative chirp/velocity countermodel is separate and is not required by the statements in this draft.

## 1. Statement

Let \(U=U_N\) be the actual unitary at the literal coupling, in the exact kick eigenbasis, and let \(A=A_N\) be the real diagonal generator in that basis. Only unitarity, \(\|A\|\le C_A\), and the exact port formula of TRACE-1549 enter the comparison below. In fact it holds for any finite unitary and uniformly bounded real diagonal generator. Fix \(a,b>0\) independently of \(N\), and use
\[
 U_s=e^{isA}U,\qquad -b/N\le s\le b/N,\qquad
 r=e^{-a/N},\quad z=re^{i\theta}.
\]
Thus the physical coefficient is \(\tau+s/N\), a corridor of width \(2b/N^2\), not an independently randomized phase torus. Equip the coupling-angle domain with the probability measure
\[
 d\nu=\frac{N}{2b}\,ds\,\frac{d\theta}{2\pi}
      =\frac{dt\,d\theta}{4\pi},\qquad t=Ns/b\in[-1,1].
\]
Write \(R(z,s)=(I-zU_s)^{-1}\) and \(H(z,s)=R+R^*-I\).

For every pair of distinct kick coordinates \(J=\{i,j\}\), ordered with \(i\) first, let
\[
 T_J(z,s)=I-(R(z,s)_{JJ})^{-1}.
\]
This is the strict port return of TRACE-1549 with **all actual phases already inserted**, so its norm is at most \(r\). In the notation \(T=(\begin{smallmatrix}\alpha&\beta\\\gamma&d\end{smallmatrix})\), put \(p=\det T\), \(\Delta=\det(I-TT^*)>0\),
\[
 A_0=1+|d|^2-|\alpha|^2-|p|^2,\qquad B_0=d-\bar\alpha p,\qquad
 \mathcal D=A_0^2-4|B_0|^2>0,
\]
\[
 L=\Delta/\sqrt{\mathcal D},\quad
 f=(\alpha-p)/(1-d)=1-R_{ii}^{-1},\qquad
 h_\star=\frac{2B_0}{A_0+\sqrt{\mathcal D}}.
\]
Use \(P_w(1)=(1-|w|^2)/|1-w|^2\) for scalar \(w\) in the disk. TRACE-1549 gives the exact pointwise identity
\[
 \det H_{JJ}=L\,P_f(1)P_{h_\star}(1),\qquad 0<L\le1.                 \tag{1}
\]
Every quantity depends on \(s,\theta\) and on the chosen pair; none is replaced by a Haar average at the physical pin.

Only simultaneous high-modulus returns require a joint estimate. For integers \(p_1,p_2\ge1\) set \(\epsilon_\ell=2^{-\ell}\), and define the measurable loss cell
\[
 E_{J,p_1p_2}=\left\{ |f|,|h_\star|>1/2,\
 \frac{\epsilon_{p_1}}2<1-|f|\le\epsilon_{p_1},\
 \frac{\epsilon_{p_2}}2<1-|h_\star|\le\epsilon_{p_2}\right\}.
\]
An empty cell has cost zero. Define the positive weighted measure \(\mu_{J,p_1p_2}(S)=\int_{S\cap E_{J,p_1p_2}}L\,d\nu\). Circular distances of phases are in radians, denoted \(|\arg w|_{\mathbb T}\in[0,\pi]\).

**Joint-return level-set hypothesis.** There are nonnegative costs \(C_{J,p_1p_2}\) such that, for every \(\ell,k\ge0\),
\[
 \begin{split}
 \mu_{J,p_1p_2}\big\{
 &|\arg f|_{\mathbb T}\le 2^\ell\epsilon_{p_1},\
 |\arg h_\star|_{\mathbb T}\le 2^k\epsilon_{p_2}\big\}\\
 &\le C_{J,p_1p_2}\,2^{\ell+k}\epsilon_{p_1}\epsilon_{p_2},\\
 &\frac1{N^2}\sum_{i<j}\sum_{p_1,p_2\ge1}C_{\{i,j\},p_1p_2}=O(1).
 \end{split}                                                       \tag{2}
\]
An angular constraint with radius at least \(\pi\) denotes the whole circle. There are only \(O_a(\log^2(2+N))\) nonempty cells per pair. This is a joint small-rectangle estimate on **actual** coupling and spectral angles, weighted by the explicit \(L\) of TRACE-1549; full phase equidistribution is not required.

**Conditional conclusion.** If (2) holds on this bounded physical corridor, then
\[
 \operatorname{Tr} K_{\operatorname{Ad} U}(r^2)=O_{a,b,C_A}(N^2),      \tag{3}
\]
where \(K_Y(t)=(1-t^2)(I-tY^*)^{-1}(I-tY)^{-1}\) for \(0<t<1\). Equivalently, the raw count of ordered Floquet phase pairs of circular angular difference at most \(L_0/N\) is \(O_{L_0}(N)\) for every fixed \(L_0>0\) (the same-label \(N\) pairs may be removed). More precisely, the implication from (3) to all these counts is immediate; the converse for all fixed \(L_0\) uses a unit-bin partition and summability of the Poisson tail. The full phase-pair trace is retained, including multiplicities. No extra \(q>2\) count moment is needed for this **positive upper-bound** transfer on the fixed-width corridor. This is different from the signed canonical or higher-order transfer of TRACE-1477, and does not establish a signed limit.

## 2. Dyadic proof and exact pin transfer

First the scalar harmonic means dispose of all low-modulus cells. At each fixed \(s\), the actual one-port return \(f(z,s)\) is analytic with \(f(0,s)=0\), \(|f(z,s)|\le |z|\); hence \(\int P_f(1)\,d\theta/(2\pi)=1\) by the mean-value property of \(\operatorname{Re}(1+f)/(1-f)\). The first-phase pivot in TRACE-1549 has
\[
 L P_{h_\star}(1)
 =\int_{\mathbb T}\frac{\Delta}{|\det(I-\operatorname{diag}(u,1)T)|^2}\,du
 \le P_d(1)
\]
with normalized Haar \(du\), and \(d(z,s)\) is analytic, vanishes at zero and satisfies \(|d|\le r\). Thus \(\int L P_{h_\star}(1)\,d\theta/(2\pi)\le1\). The identity is used only as a pointwise inequality for the remaining factor; it does not simulate or replace the actual phase. If \(|f|\le1/2\), \(P_f\le3\), and if \(|h_\star|\le1/2\), \(P_{h_\star}\le3\). Their union therefore contributes at most \(6\) to \(\int \det H_{JJ}\,d\nu\), using \(L\le1\) for the second contribution.

For the number of loss cells, \(1-|f|\ge1-r\). For any phase \(v\) define the effective scalar return \(f(v)=(\alpha-pv)/(1-dv)\), which is the one-port return for a unitary with second port phase \(v\), and therefore \(|f(v)|\le r\). The positive denominator in the first-phase Haar pivot is
\[
 D(v)=A_0-2\operatorname{Re}(B_0v)=|1-dv|^2(1-|f(v)|^2).
\]
Since \(|d|\le r\), \((1-r)^2(1-r^2)\le D(v)\le(1+r)^2\). Put \(D_{\min}=A_0-2|B_0|>0,\ D_{\max}=A_0+2|B_0|\). Exactly
\[
 |h_\star|=\frac{\sqrt{D_{\max}}-\sqrt{D_{\min}}}
                 {\sqrt{D_{\max}}+\sqrt{D_{\min}}},
\qquad
 1-|h_\star|\ge c(1-r)^{3/2}.
\]
This also includes \(B_0=0\), and shows that both dyadic indices range over \(O_a(\log(2+N))\) possible values. No microscopic spectral count assumption entered.

On a cell with \(1-|w|\in(\epsilon/2,\epsilon]\), \(|w|>1/2\), elementary circular comparison of
\[
 P_w(1)=\frac{(1-|w|)(1+|w|)}
                   {(1-|w|)^2+4|w|\sin^2(\arg w/2)}
\]
gives the dyadic majorant
\[
 P_w(1)\le \frac C\epsilon\sum_{\ell\ge0}2^{-2\ell}
               {\bf1}_{|\arg w|_{\mathbb T}\le2^\ell\epsilon}.     \tag{4}
\]
To see this, if the argument distance is at most \(\epsilon\), the first term suffices; otherwise take the least \(\ell\) for which it is at most \(2^\ell\epsilon\), use the lower distance \(2^{\ell-1}\epsilon\), and the elementary lower bound for \(\sin(x/2)\) on \(0\le x\le\pi\). All terms are nonnegative. Substituting (4) twice into (1), and then (2), gives
\[
 \int_{E_{J,p_1p_2}}\det H_{JJ}\,d\nu
 \le C C_{J,p_1p_2}\sum_{\ell,k\ge0}2^{-\ell-k}
 \le C' C_{J,p_1p_2}.
\]
Combining low-modulus regions and summing over \(i<j\) establishes \(\int\sum_{i<j}\det H_{JJ}\,d\nu=O(N^2)\).

Let \(\lambda_a(s)=e^{i\theta_a(s)}\) be the eigenvalues of \(U_s\) including multiplicities. The eigenvalues of \(H(z,s)\) are the scalar circular Poisson functions \(p_r(\theta+\theta_a(s))=(1-r^2)/|1-re^{i(\theta+\theta_a(s))}|^2\). The elementary principal-minor identity and exact Poisson convolution give
\[
 \begin{split}
 2\sum_{i<j}\det H_{JJ}&=(\operatorname{Tr}H)^2-\operatorname{Tr}(H^2),\\
 \int(\operatorname{Tr}H)^2\,\frac{d\theta}{2\pi}
 &=\sum_{a,b}p_{r^2}(\theta_a(s)-\theta_b(s))
   =\operatorname{Tr}K_{\operatorname{Ad}U_s}(r^2),\\
 \int\operatorname{Tr}(H^2)\,\frac{d\theta}{2\pi}
 &=N\,\frac{1+r^2}{1-r^2}.
 \end{split}                                                       \tag{5}
\]
The convolution follows by multiplying absolutely summable Poisson Fourier coefficients. The last term is \(O_a(N^2)\). Thus the **actual** coupling average of the full positive trace at \(r^2\) is \(O(N^2)\).

To transfer this upper bound to the pin, no harmonic-phase independence or moment-removal argument is necessary. A continuous lifted eigenangle matching along \(U_s=e^{isA}U\) satisfies individual angular displacements at most \(|s|\|A\|\le bC_A/N\). This follows by the eigenphase derivative formula at simple points and the eigenvalues of the Hermitian generator compressed to the degenerate cluster at multiplicities (or local analytic Hermitian logarithms). Therefore for the matching, shortest circular gap displacements are at most \(2bC_A/N\). Put \(R_0=r^2\) and let \(x_0,x_s\) be any corresponding phase difference. The triangle inequality and \(|1-R_0 e^{ix_0}|\ge1-R_0\) give
\[
 |1-R_0 e^{ix_s}|
 \le |1-R_0 e^{ix_0}|
      \left(1+\frac{2R_0 b C_A}{N(1-R_0)}\right).
\]
Consequently \(p_{R_0}(x_0)\le C_{a,b,C_A}p_{R_0}(x_s)\) uniformly. Summing over all pairs and averaging gives (3) from (5). For \(|x_0|_{\mathbb T}\le L_0/N\), \(p_{R_0}(x_0)\ge c_{a,L_0}N\) for sufficiently large \(N\); this yields the raw pair cap. Conversely a cap for ordered pairs of distance \(O(1/N)\) bounds \(\sum_j n_j^2=O(N)\) for unit-scale unfolded circular bins of length \(2\pi/N\), and at bin offset \(k\) there are at most \(\sum_jn_j^2\) pairs by Cauchy–Schwarz. The positive Poisson bound \(p_{R_0}(\theta)\le C_a N/(1+N^2|\theta|_{\mathbb T}^2)\) and summation over offsets prove (3). No pointwise signed-trace conclusion follows.

## 3. Sufficient weighted coarea budget (a derivative criterion for (2))

Use the normalized variables \((t,\theta)\in[-1,1]\times\mathbb T\). On a nonempty loss cell define
\[
 \Phi(t,\theta)=(\arg f,\arg h_\star)\in\mathbb T^2,\qquad
 J_\Phi=|\det D_{(t,\theta)}\Phi|.
\]
Both phases are smooth locally on the region where \(|f|,|h_\star|>1/2\). Their gradients and absolute Jacobian are independent of the chosen local phase lifts. Split a cell into any measurable good set \(G\subseteq\{J_\Phi>0\}\) and its remaining set \(B\). The latter can include points of small nonzero Jacobian, not only the critical set. It is enough to bound
\[
 \begin{split}
 c^{\rm good}_{J,p_1p_2}
 &=\frac1{4\pi}\operatorname*{ess\,sup}_{\varphi\in\mathbb T^2}
       \sum_{\substack{x\in G\\ \Phi(x)=\varphi}}
                   \frac{L(x)}{J_\Phi(x)},\\
 c^{\rm bad}_{J,p_1p_2}
 &=\frac{\int_B L\,d\nu}{\epsilon_{p_1}\epsilon_{p_2}} .
 \end{split}                                                       \tag{6}
\]
The sum is over preimages counted without extra multiplicity. Indeed the area formula in local torus charts, applied to the nonnegative weight \(L{\bf1}_G/J_\Phi\), says the pushforward on the good set has Lebesgue density given by the preimage sum divided by \(4\pi\). The rectangle of phase radii \(2^\ell\epsilon_{p_1},2^k\epsilon_{p_2}\) has area at most \(4\cdot2^{\ell+k}\epsilon_{p_1}\epsilon_{p_2}\), including the wrap/saturation cases. The bad set contributes at most its whole mass, which is at most \(c^{\rm bad}\epsilon_{p_1}\epsilon_{p_2}\). Hence (2) follows with
\[
 C_{J,p_1p_2}=4c^{\rm good}_{J,p_1p_2}+c^{\rm bad}_{J,p_1p_2}.
\]
In particular a good-set lower Jacobian bound \(J_\Phi\ge j_N>0\), preimage multiplicity at most \(M_N\) (almost every value), and \(L\le\ell_N\) imply \(c^{\rm good}\le \ell_N M_N/(4\pi j_N)\). A uniform good-set ratio satisfying \(\ell_N M_N j_N^{-1}\log^2(2+N)=O(1)\) together with the summed bad-set budget in (2) suffices. One can instead use pair- and cell-dependent bounds and sum their costs, or use (2) directly just for near-zero rectangles, which can be substantially weaker than an essentially bounded full pushforward density. No regular-value, finite-multiplicity, or small-critical-set assertion for the native map is being assumed to have been proved.

## 4. Exact derivative identities from the actual generator

These give a direct way to compute/test the missing derivative condition, rather than substituting a phase-space ensemble. In this section \(R=R(z,s)\) and \(g=R_{ii}\) (for clarity the star always denotes conjugate transpose at the actual \(z,s\)). Differentiating the inverse, using \(zU_sR=R-I\), yields
\[
 \partial_s R=i R A(R-I),\qquad
 \partial_\theta R=iR(R-I).
\]
Here \(R\) commutes with \(U_s\), and no commutation of \(A\) and \(R\) is used. Because \(\operatorname{Re}g\ge1/2\) in the disk,
\[
 \partial_s f=i g^{-2}[R A(R-I)]_{ii},\qquad
 \partial_\theta f=i g^{-2}[R(R-I)]_{ii}.                           \tag{7}
\]
Also \(R_{JJ}\) is invertible, since its Hermitian real part is at least \(I/2\), and differentiation gives
\[
 \partial_\nu T_J=R_{JJ}^{-1}(\partial_\nu R)_{JJ}R_{JJ}^{-1},
 \qquad \nu=s,\theta.
\]
The derivative of the second factor is ordinary smooth real differentiation of the explicit formula for \(h_\star\). For example with \(\Gamma=A_0+\sqrt{\mathcal D}\) one has
\[
 dh_\star=2\Gamma^{-1}dB_0-2B_0\Gamma^{-2}d\Gamma,\qquad
 d\Gamma=dA_0+\frac{A_0\,dA_0-4\operatorname{Re}(\overline{B_0}\,dB_0)}
                              {\sqrt{\mathcal D}} .
\]
On a loss cell both outputs are nonzero and \(\partial_\nu\arg w=\operatorname{Im}((\partial_\nu w)/w)\). In (6) use \(\partial_t=(b/N)\partial_s\), not \(\partial_s\) itself. These are exact finite-dimensional identities.

A useful boundary diagnostic identifies the energy entering the first phase: for \(|z|=1\) away from eigenvalue poles \(R+R^*=I\), hence \(R-I=-R^*\), \(f=-\bar g/g\) and \(fg^2=-|g|^2\). Taking the imaginary part of (7) divided by \(f\) gives
\[
 \partial_s\arg f=\frac{\langle R^*e_i,A R^*e_i\rangle}{|g|^2},
 \qquad
 \partial_\theta\arg f=\frac{\|R^*e_i\|^2}{|g|^2}.                 \tag{8}
\]
The angular derivative is strictly positive. Its ratio with the coupling derivative is a normalized resolvent-vector kick-energy expectation. For two individual scalar returns \(f_i,f_j\), their boundary Jacobian in coordinates \((\theta,s)\) therefore equals the product of their positive angular delays times the difference of these normalized energies (up to orientation). This diagnostic concerns the **two scalar returns**, not a substitution of \(f_j\) for the second physical factor \(h_\star\) in (1). In (6) the actual second phase remains \(h_\star\) at \(r<1\); no boundary regularity of \(h_\star\) is presumed. In particular qualitative distinct eigenphase velocities from TRACE-1056 do not supply a lower bound for (6).

## 5. Alternative exact single-pivot identity and its boundary

For fixed \(i\) write \(E=i^\complement\). At every actual \(z,s\), the inverse Poisson operator is
\[
 H^{-1}=\frac{(1+r^2)I-z U_s-\bar z U_s^*}{1-r^2}.
\]
A positive-block inversion gives its inverse principal exterior block as the Schur complement
\[
 C_i=H_{EE}-H_{Ei}H_{iE}/H_{ii}
   =(1-r^2)[(1+r^2)I_E-z(U_s)_{EE}-\bar z(U_s)_{EE}^*]^{-1}.       \tag{9}
\]
This is independent of independently changing only the output phase at coordinate \(i\), since that phase leaves the exterior compression unchanged. For all \(j\ne i\), the exact relation is \(\det H_{\{i,j\}}=H_{ii}(C_i)_{jj}\). Hence
\[
 \sum_{j\ne i}\det H_{\{i,j\}}=H_{ii}\operatorname{Tr}C_i,\qquad
 \int_{\theta}\operatorname{Tr}C_i\le N-1.
\]
The last bound follows from the one-port Haar pivot of TRACE-1549 and \(\int_u H_{ii}(u)=1\) at each \(\theta\), after integrating \(\theta\). Thus each marginal has controlled angular mean. What is still missing is precisely their simultaneous near-resonance correlation; the product at the physical pin cannot be bounded just by the two mean bounds. Equation (2) gives an explicit weighted dyadic joint-return condition, rather than that unjustified factorization. TRACE-1380 controls individual kick spectral measures on arcs of width comparable to \(1/\log N\), not these joint phase-level sets on the actual corridor.

## 6. Independent finite validation and scope

Read-only validation used NumPy with seed 20261227 and a direct reconstruction of the repo's \(N=41\) kick generator and bare propagator (the literal \(\tau=10^{-80}\) is unresolved in double precision). In particular
\[
 M_{xy}=N^{-1/2}e_N[-8^{-1}(3x^2-2xy+3y^2)],\quad
 r(q)=(1-\cos14\pi q)(1+\cos2\pi q),
\]
\[
 A_{xx}=\cos(14\pi q_x)+r(q_x)(.1+\sin(2\pi q_x)/100)-.1,
 \quad A_{x,x+1}=(-3-4i)r(q_x+(1+1/N)/2)/1000,
\]
with Hermitian conjugate reverse entries and circular indices. Diagonalize \(A\), transform \(M\) into that basis, and use \(U_s=e^{is\operatorname{diag}(A)}M\), the bare-format approximation. For 100 seeded random pairs, angles and \(s\in[-1/41,1/41]\), \(r=e^{-1/41}\), independently evaluate the compressed resolvent, (1), and central finite differences (step \(10^{-6}\)) in \(s,\theta\). Maximum discrepancies observed:

| Check | Error |
|---|---:|
| Exact profile (1), absolute | \(5.63\cdot10^{-12}\) |
| Scalar \(s\)-derivative (7), relative with denominator \(\max(1,|\mathrm{pred}|)\) | \(6.85\cdot10^{-10}\) |
| Scalar angular derivative (7), same relative convention | \(2.52\cdot10^{-10}\) |
| Matrix port return derivative, relative Frobenius | \(8.29\cdot10^{-10}\) |
| Boundary energy derivative (8), relative | \(2.78\cdot10^{-14}\) |
| Boundary angular delay (8), relative | \(4.62\cdot10^{-15}\) |
| Exact exterior compression (9), 20 separate seeded angle/port checks, relative Frobenius | \(1.82\cdot10^{-12}\) |

An algebraic sanity fixture is a diagonal two-by-two background \(U_s=\operatorname{diag}(e^{i(\alpha_1+sA_1)},e^{i(\alpha_2+sA_2)})\): \(T=\operatorname{diag}(zU_{11},zU_{22})\), \(L=1\), \(f=zU_{11}\), \(h_\star=zU_{22}\). The phase Jacobian in normalized \((t,\theta)\) variables is exactly \(b|A_1-A_2|/N\). Thus a distinct relative velocity alone need not supply a dimension-free coarea budget. This sanity check does not impose diagonal structure on the native matrix.

The numerical check validates finite identities and derivative signs only; it does not numerically certify (2) or (6), and it is not an asymptotic calculation at the literal pin. No independent phase ensemble, nonnative chirp, or weak convergence of point-process statistics has been substituted for the needed actual joint-return budget.

**Formalization boundary and proposed independent checks:** the positive dyadic majorant, port loss bounds, summable level-set comparison, and gap Poisson transport are elementary formalization targets. The full weighted area formula and differentiation of complex matrix inverse may need explicit Lean interfaces; do not claim formal verification of analytic hypotheses from checking elementary inequalities. The model-specific missing analytical estimate is (2) (or the sufficient budget (6)) on the physical \(O(N^{-2})\) coefficient corridor. No claim that this condition presently holds.

## Sharp second port loss, alternative analytic phase and weaker budget

In fact the scalar parameter \(h_\star\) in the exact two-port factorization satisfies \(|h_\star|\le r\) whenever \(\|T\|\le r\), not merely the weaker dyadic loss estimate above. To see it, write \(T=rS\), \(\|S\|\le1\). The effective scalar \(f(v)=(\alpha-pv)/(1-dv)=r(a_S+b_S(rv)(1-d_Srv)^{-1}c_S)\) satisfies \(|f(v)|\le r\) for \(|v|<1/r\): feedback is \(y=rv(c_S x+d_Sy)\), and the scalar output of the contraction \(S\) has modulus at most \(|x|\) after subtracting \(\|y\|^2\) using \(|rv|\le1\). For \(r<|v|<1/r\), the real-on-circle denominator Laurent polynomial has the analytic factorization
\[
 A_0-B_0v-\bar B_0/v=(1-dv)(1-\bar d/v)(1-f(v)\overline{f(1/\bar v)}).
\]
All three factors are nonzero there by the scalar bound and \(|d|\le r\). Its inner root is \(\overline{h_\star}\) (from the exact formula), so \(|h_\star|\le r\), with the constant case immediate. Diagonal port matrices with \(|d|=r\) attain equality. Thus both dyadic depths are \(O(\log N)\) with the same loss floor \(1-r\).

An exact alternative avoids the nonanalytic second profile: the first phase pivot gives
\[
 \det H_{JJ}=W P_f(1)P_d(1),\qquad
 W=\frac{\Delta}{(1-|f|^2)(1-|d|^2)}\in(0,1],
\]
where \(f\) is the effective scalar first port with the other phase fixed at one and \(d=T_{jj}\). The inequality follows from the Schur pivot before angular integration. Both \(f,d\) are contractive analytic returns at fixed coupling, vanishing at zero. The same dyadic/coarea proof may be run for these two analytic arguments, with weight \(W\); this is not replacing either with an unrelated scalar resolvent.

The joint rectangle budget also remains sufficient if its right side is weakened from \(2^{\ell+k}\epsilon_p\epsilon_q\) to \(2^{(1+\eta)(\ell+k)}\epsilon_p\epsilon_q\) for any fixed \(0<\eta<1\): the dyadic Poisson majorant then sums the geometric weights \(2^{-(1-\eta)(\ell+k)}\). This is worthwhile even in the diagonal clock benchmark with generator zero. The original linear rectangle cost need not be bounded in normalized sum despite the actual clock having a bounded positive pin. In that case \(L=1, f=z\lambda_i, h_\star=z\lambda_j\), loss \(\epsilon\asymp N^{-1}\), and pairs of circular separation \(\delta\asymp k/N\) contribute original rectangle cost \(\gtrsim 1/\delta\), giving a logarithmic divergence. For the relaxed cost the intersection length of the two arcs is at most \(C\epsilon 2^{\min(\ell,k)}\) and nonemptiness requires \(\epsilon 2^{\max(\ell,k)}\gtrsim\delta\), hence the cost is bounded by \(C\epsilon^\eta/\delta^{1+\eta}\), i.e. \(C N/k^{1+\eta}\) for distinct gap rank k. Summing over pairs and normalizing by \(N^2\) is bounded. This explicit benchmark establishes that the relaxed criterion is not merely the original overly stringent linear joint budget. No such relaxed budget is established for the literal noncommuting map.
