# BGS-TRACE-813: Actual static Stark comparison and ordered gap transfer at the literal coupling

## Statement, dependence and nonclaim

Let \(p=41,N=p^{33},T=5p^{32},s=N10^{-80}\), zero-character original \(U=e^W M\), \(W=isA\). Use centered exact bare \(M\)-Fourier modes, \(\widehat W_j=T^{-1}\sum_{a=0}^{T-1}e_T(-ja)\operatorname{Ad}_M^a W\), \(j\in[-(T-1)/2,(T-1)/2]\). Fix \(\Lambda=3\cdot10^{30}\), \(R=W_{\le\Lambda}\), \(D=W-R\), and solve \(H_j=D_j/(1-e_T(j))\) for the far modes. Set
\[
 Y=-\tfrac12[H,W]-\tfrac12[H,R]+\tfrac12[W,R]
\]
(the true first-gauge partial quadratic correction, with Wlow equal R). Let \(V=e^{R+Y_{\le\Lambda}}M\), where the **output** of the quadratic correction is also cut at \(\Lambda\). Then
\[
  \left|\operatorname{tr}_N(U^m)-\operatorname{tr}_N(V^m)\right|<.00087
  \qquad(0\le m\le14T,\ m\text{ integer}).
\]
The gauge proof is an actual \(z=1\) finite comparison. The TOTAL generator of V has bare frequency bandwidth at most \(3\cdot10^{30}\), about \(1.48\cdot10^{-22}\) of the bare period (and still an enormous absolute bandwidth). The trace of V is not evaluated here. No claim about fixed-coupling asymptotics, rare scalar size, CUE excess, or adequacy of a small uncorrected protected model.

The sole new analytic ingredient here, beyond the general two-gauge comparison in Section 4, is the following **literal per-mode** uniform HS bound:
\[
    \|\widehat Y_j\|_{2,\mathrm{norm}} <181\,s^2/\sqrt{\Lambda}
      \quad\text{for all }j .
\]
It replaces the earlier indiscriminate total-HS cutoff needed at \(2\cdot10^{41}\). The proof below applies to actual phase coefficients; it does not flatten internal hop products. A slightly sharper, amplitude-weighted finite receipt also proves bandwidth \(2.2\cdot10^{30}\) with trace error <.000945. The simpler \(3\cdot10^{30}\) statement is primary.

## 1. Temporal coefficient conventions and three lag envelopes

Use the native 32 Fourier coefficients \(c_u\) from TRACE-786/806 (direct integer support reproduced in the verifier); \(A=\sum_u c_u W_u\), \(a=1.151>\sum |c_u|\), \(\sigma=\sum|c_u|²=66033/160000\). Exact Weyl Egorov gives \(A_a=\sum_u c_u W_{S^a u}\). Set \(B_*=T/\Lambda\) (the real-valued time-width parameter). With this Fourier convention,
\[
 H=is\sum_u c_u\sum_\ell h_\ell W_{S^\ell u},\qquad
 R=is\sum_u c_u\sum_\ell g_\ell W_{S^\ell u},\quad
 h_\ell=\frac1T\sum_{|k|>\Lambda}\frac{e_T(-k\ell)}{1-e_T(k)},\quad
 g_\ell=\frac1T\sum_{|k|\le\Lambda}e_T(-k\ell).
\]
For \(D_\ell=\operatorname{dist}(\ell,T\mathbb Z)>0\) the high-pass weight obeys
\[
 |h_\ell|\le\min(2,B_*/(2D_\ell)),\quad |h_0|\le1/2,\qquad
 \sum_\ell|h_\ell|²\le B_*/8 .
\]
Pair positive and negative k: the expression is \(T^{-1}\sum_{k>\Lambda}^{(T-1)/2}[\cos(k\theta)+\cot(\pi k/T)\sin(k\theta)]\), where \(\theta=2\pi\ell/T\). For the uniform bound reduce \(|\theta|\le\pi\); sum head \(k|\theta|\le1\) using \(\cot(\pi k/T)\le T/(\pi k)\), giving \(\le1/\pi\), and Abel-sum the remainder where \(k|\theta|>1\) with geometric norm \(\le\pi/|\theta|\), giving \(\le1\). Cos contribution is \(\le1/2\). For decay use monotone positive cot and \(|\sum e_T(-k\ell)|\le T/(2D_\ell)\) on the positive high interval, giving \(1/(2D_\ell)+B_*/(2\pi D_\ell)\le B_*/(2D_\ell)\) since \(B_*\ge2\). Parseval uses \( |1-e_T(k)|\ge4|k|/T\) and symmetric tail \(\sum_{k>\Lambda}k^{-2}\le1/\Lambda\).

For [H,R], group the raw product by relative lag \(d=\ell-\ell'\) modulo T. Then \([W_{S^\ell u},W_{S^{\ell'} v}]=\operatorname{Ad}_M^{\ell'}[W_{S^d u},W_v]\). Projecting onto full output mode j contributes \(e_T(j\ell')\). Therefore the EXACT weight for its projected relative lag is
\[
 F_{j,d}=\sum_{\ell'}h_{\ell'+d}g_{\ell'}e_T(j\ell')
   =\frac1T\!\sum_{\substack{|k|>\Lambda\\|j-k|_T\le\Lambda}}
                  \frac{e_T(-kd)}{1-e_T(k)}.
\]
The subscript on \(|j-k|_T\) means centered reduction modulo T; thus no output wrap is discarded. This is a narrow Fourier intersection, not a time-absolute convolution. There are ≤\(2\Lambda+1\) terms, so \(|F_{j,d}|\le1/2\). The intersection with the high interval \([\Lambda+1,T-\Lambda-1]\) in ordinary residues consists of at most two intervals. On each, \(1/(1-e_T(k))=1/2+i\cot(\pi k/T)/2\); the latter cot is monotone, of sup norm ≤\(B_*/\pi\). For \(D_d>0\), separate the constant and cot and use Abel plus total variation ≤two sup norms. The two intervals give \(|F_{j,d}|\le[1/2+3B_*/(2\pi)]/D_d\le B_*/D_d\). Parseval gives \(\sum_d |F_{j,d}|²\le B_*/8\) uniformly j. Thus the cross weight enjoys \(\min(1/2,B_*/D_d)\), with cap 1/2 also at d=0. For [W,R] the same grouping sets \(\ell=0\), so its relative-lag magnitude is simply \(|g_{-d}|\le(6/B_*)\min(1/2,B_*/D_d)\), with matching square total ≤\((6/B_*)²B_*/8\); use Dirichlet bounds \(\min((2\Lambda+1)/T,1/(2D_d))\) and exact Parseval. This term is negligible in the final bound but is not omitted.

## 2. Orbital multiplicity, including the reduced norm at high valuation

Write \(o_\ell=S^\ell u+v\) for a fixed pair of primitive raw marks, and \(e_\ell=v_p(o_\ell)\) for nonzero output, taking the minimum coordinate valuation. In split coordinates all raw coordinates are units and each such output has S-orbit period \(T/p^{e_\ell}\). The zero output yields zero commutator. For a family \(\sum_\ell \gamma_\ell W_{o_\ell}\) its full-mode HS square is bounded by
\[
  T^{-1}\sum_\ell |\gamma_\ell|² p^{e_\ell}m_{\mathcal O(\ell)},
\]
where \(m_{\mathcal O}\) is the number of input lags within the same full output orbit. Indeed inside an output orbit of period q, each basis label projects to a common unit character vector with norm \(1/\sqrt q\), or projects to zero if the mode is incompatible. Cauchy over contributing lag labels gives factor \(m_\mathcal O/q\), and different output orbits are Weyl-orthogonal.

For primitive output (e=0), put \(x=\lambda^\ell\) and write its exact split norm as constant + \(A x+B/x\) with A,B units. A norm collision at x′ gives \((x'-x)(x'-B/(Ax))=0\bmod p^{33}\), times a unit. The roots are separated by \(r=v_p(x²-B/A)\), also the bracket valuation \(v_p\omega(S^\ell u,v)\). If \(r\le16\), each solution is within one of two classes mod \(p^{33-r}\), hence at most \(2p^r\) solutions. If \(r\ge17\), all solutions agree mod \(p^{17}\) and there are at most \(p^{16}\). Thus \(m_\mathcal O\le2p^{\min(r,16)}\). The event \(r\ge j\) is at most one class mod \(T_j=5p^{j-1}\), since \(x=\lambda^\ell\) and the resident Cartan order is odd so squaring is bijective. No division by a nonunit in these statements.

Nonprimitive output is possible only when the exact raw norms agree (all 12 distinct raw norms have distinct mod41 values) and the inverse alignment is accessible mod41. Then the principal lifts give a unique exact inverse alignment \(\ell_*=0,\pm1\), by the two known native same-orbit alias pairs and ordinary antipodes (also verified by exact modular lift). Put \(x/x_*=1+p^e y\) with y unit if e>0. The output norm after **dividing the output coordinates by \(p^e\)** is
\[
 Q(o_\ell/p^e)=\text{a unit constant}\cdot y^2/(1+p^e y)
             \pmod {p^{33-e}} .
\]
The reduced coordinates are intrinsically defined modulo \(p^{33-e}\); true orbit equality preserves this finer normalized norm, not merely the original norm mod \(p^{33}\). The associated quadratic has at most two unit roots with unit derivative mod p, and \(y\bmod p^{33-e}\) fixes the original \(x\bmod p^{33}\). Hence \(m_\mathcal O\le2\), with no spurious factor \(p^e\). At e=0 in an inverse pair the bracket valuation is 0: the other factor x+x* is a unit because −1 is absent from the odd torus residue track. Thus the same bound applies. Height \(e\ge j\) is exactly \(\ell=\ell_*\bmod T_j\) and the exact center has zero commutator, so it is omitted at every height. This improves the weighted inverse estimate at the only potentially extremely singular lags.

## 3. Weighted lattice audit and exact mode constant

For any progression of step q dividing T, use signed circle representatives. Its nearest point to zero with distance \(D\) contributes at most \(\min(4,B_*²/(4D²))\) for h, and \(\min(1/4,B_*²/D²)\) for F (both ≤1/4 at D=0). **Delete this term only if the exact mod-N bracket vanishes**. All remaining points are bounded by two sequences of distances \((n-1/2)q\), \(n\ge1\). Since \(\sum_{n\ge1}\min(1,b²/n²)\le2b\), the nonnearest squared sum is ≤\(16 B_*/q\) for h and ≤\(4 B_*/q\) for F. This does not assume that a near tangent center is automatically commuting. The exact nearest test for a regular pair is \(\lambda^{2d}=B/A\bmod N\) for the signed least representative d of the congruence mod \(T_j\), computed independently at each j.

Use the layer expansion \(p^t=1+\sum_{j\le t}(p^j-p^{j-1})\) and base Parseval \(B_*/8\). The inverse case sums through j=32 with omitted center; the regular case uses actual p-adic tangent cosets through j=16 and the tested nearest masses. Across all ordered native pairs there are 36 inverse pairs; 316 regular pairs have an accessible mod41 tangent, of which 202 exact nearest residue at the first level happens to commute and 114 do not. The latter are NOT suppressed by convention: for every j the exact Hensel recurrence yields the one residue and its actual nearest test, including these. The standalone rational receipt bounds the resulting weighted squared sums by \(4100B_*\) for h, \(1030B_*\) for F at \(\Lambda=3\cdot10^{30}\), uniformly in j. These factors omit the separate multiplicity factor 2.

Each Weyl commutator coefficient has modulus ≤2, and summing raw pair amplitudes costs <\(a^2\). The orbit projection bound of §2 hence gives
\[
 \|\widehat{[H,W]}_j\|_2 \le 2a^2\sqrt{8200}\,s²/\sqrt\Lambda,\quad
 \|\widehat{[H,R]}_j\|_2 \le 2a^2\sqrt{2060}\,s²/\sqrt\Lambda .
\]
For [W,R], multiply the second envelope by \(6/B_*\). Combining the half coefficients of Y gives \(a²[\sqrt{8200}+\sqrt{2060}(1+6/B_*)]<181\). This is an actual uniform output-mode bound, including resonant outputs, not an independence or flattened-block assumption. The sharper receipt weights each exact raw product separately before summing its square-root factor; at \(\Lambda=2.2\cdot10^{30}\) this proves \(<138\) instead of 181 with the same argument.

## 4. Second high-mode gauge: exact trace error at literal kick

For self-containment the earlier first-gauge estimate is as follows. \(h^2:=s²\sigma_{\max}T/(8\Lambda)\) bounds \(\|H\|_2²\) by exact full native mode masses and the same divisor sum, with \(\sigma_{\max}=\sigma+1/40000\) allowing the signed raw alias pair. The op size \(b=\|W\|+\|D\|\) is bounded by \(125as\) via the finite Dirichlet filter and \(\log T<121\). The exact conjugated block is \(e^{-H}e^We^{H-D}M\). Write the first factorization as an ordered interval with generators \(-\operatorname{Ad}_{e^{-tH}}D\) on t∈[0,1] and \(\operatorname{Ad}_{e^{-H}}W\) on t∈[1,2]. The elementary first two Magnus truncation of these small skew generators costs ≤\(2b^3\) in op, uniformly in the size of \(\|H\|_{\rm op}\). Expand the linear generator in H using double commutator normalized nuclear ≤\(4\|W\|_{\rm op}\|H\|_2^2\) (analogous for D), and replace H by 0 inside the quadratic generator. The result is \(R+Y\) with the stated signs and total per-step unitary trace-norm defect ≤\(2b^3+2bh^2+4b²h\). This follows by unitary Duhamel and HS–HS bounds, not truncation in the global size of \(mH\).

Next let \(Y_h=Y_{>\Lambda}\), \(H_2=\sum_{|j|>\Lambda}\widehat Y_j/(1-e_T(j))\). By the new exact mode bound,
\[
 \|H_2\|_2 \le \frac{181\,s^2 T}{\sqrt8\,\Lambda}.
\]
Put \(d_2=2bh+b\|W\|_2\), \(c=\|W\|_2+d_2\), upper bounds on \(\|Y\|_2,\|R+Y\|_2\). Conjugate \(e^{R+Y}M\) by \(e^{-H_2}\) and compare to \(e^{R+Y-Y_h}M\); two unitary skew Lie product comparisons cost at most \(2\|H_2\|_2 c+cd_2\) in normalized nuclear norm. That bound uses the three commutators \([H_2,R+Y], [H_2,R+Y-Y_h], [R+Y,Y_h]\) each with factor 1/2 and \(\|Y_h\|_2\le d_2\). Trace comparison after m powers follows by unitary telescope with no dimension loss. Writing \(\Gamma=m/T\le14\), the certified error is
\[
 \Gamma T\,\bigl(2b^3+2bh^2+4b^2h+2(181s^2T/(\sqrt8\,\Lambda))c+cd_2\bigr)
 \le .0008665340244 < .00087 .
\]
For weighted \(138,\Lambda=2.2\cdot10^{30}\) the same formula gives .0009438503703. The first exact rational replay companion executes all Hensel, native coefficient, progression weight, upward square-root and numeric guards with Python and -OO. This is a new finite literal trace **comparison**, not the desired spectral evaluation.

## 5. Static comparison at the same bandwidth

Let \(p=41,N=p^{33},T=5p^{32},s=N10^{-80}\), zero-character original \(U=e^{isA}M\). The preceding localized correction supplies the starting comparison: there is an explicit skew \(B=W_{\le\Lambda}+Y_{\le\Lambda}\), \(\Lambda=3\cdot10^{30}\), \(W=isA\), for which the full actual powers of U and of \(e^B M\) have normalized trace difference \(<.0008665340244\) for every integer \(0\le m\le14T\). The bandwidth is measured in centered integer modes of \(\operatorname{Ad}_M\), including the **output** of the quadratic correction Y. There is a cyclic bare-grid seam q, independent of m, such that with \(B_q'\) the exact skew matrix obtained by deleting only its seam-crossing blocks, and with \(R_q\) the integer bare eigenangle lift at that seam, the **static Hermitian** Stark operator
\[
  H_q=2\pi R_q-iTB_q'
\]
has the following **literal physical** comparison:
\[
 \left|\operatorname{tr}_N U^m-\mu_q^m\operatorname{tr}_N e^{\,i(m/T)H_q}\right|<.00087,
 \qquad 0\le m\le14T.
\]
Here \(\mu_q\) is the explicit bare scalar with \(M=\mu_q\exp(2\pi i R_q/T)\); it must be retained for nonrare clocks. For rare \(m=kT\), \(\mu_q^{kT}\) is the original common scalar \(M^{kT}\), independent of q, so the bare-phase-unwound trace is compared directly to \(e^{ikH_q}\). All norms below are normalized Schatten norms. This theorem constructs an actual static spectral comparison; it does not evaluate that static trace or prove a form-factor bound. The original map is unchanged.

### 5.1. One common seam via normalized rank and block HS orthogonality

Take any \(\mu_0\) with \(\mu_0^T I=M^T\); exact Egorov gives the latter scalar. Denote the full bare spectral projections \(E_r=\mathbf1_{M=\mu_0 e_T(r)}\), allowing rank zero and arbitrary multiplicities. At seam \(q\in\mathbb Z/T\), let \(r_q(r)\) be the representative of \(r-q\bmod T\) in \(\{0,\ldots,T-1\}\) and put
\[
 R_q=\sum_r r_q(r) E_r,\qquad \mu_q=\mu_0 e_T(q).
\]
The j-th mode \(B_j\), \(\operatorname{Ad}_M B_j=e_T(j)B_j\), consists of blocks \(E_{r+j} B_j E_r\) with centered \(|j|\le\Lambda<T/2\). Delete a block precisely when \(r_q(r+j)-r_q(r)\ne j\). The deletion is invariant under adjoint (exchange endpoints and j↔−j), so \(C_q=B-B'_q\) and \(B'_q\) are skew. Distinct ordered blocks are orthogonal in HS (including different j, which are unique modulo T); deletion is an orthogonal matrix-block mask, and \(\|B'_q\|_2\le\|B\|_2\). A fixed block crosses exactly \(|j|\) of the T equally likely seams. Thus
\[
 \mathbb E_q\|C_q\|_2^2=\frac1T\sum_j |j|\|B_j\|_2^2\le\frac{\Lambda}{T}\|B\|_2^2.
\]
Both endpoints of every deleted block lie in the two cut-side intervals \(r_q<\Lambda\) or \(r_q\ge T-\Lambda\): positive j goes from the upper interval to the lower, negative does the reverse. If \(Q_q\) projects onto this union, \(C_q=Q_q C_q Q_q\). The normalized rank \(\operatorname{tr}_N Q_q\) averages exactly \(2\Lambda/T\) by translation, even for an uneven bare multiplicity distribution. Therefore
\[
 \mathbb E_q\|C_q\|_1 \le
 \mathbb E_q\sqrt{\operatorname{tr}_N(Q_q)}\|C_q\|_2
 \le \frac{\sqrt2\,\Lambda}{T}\|B\|_2 .
\]
Choose one seam achieving at most this expectation; alternatively take a minimizing seam among the finite T possibilities, with a deterministic tie convention. This choice is simultaneous for all requested m, not tailored to one trace or one Fourier window. Unitary Duhamel and telescope give
\[
 |\operatorname{tr}_N(e^B M)^m-\operatorname{tr}_N(e^{B'_q}M)^m|
 \le m\|C_q\|_1\le 14\sqrt2\,\Lambda\|B\|_2 .
\]
A sharper optional bound is \(14\sqrt{2\Lambda}\,(\sum_j |j|\|B_j\|_2^2)^{1/2}\).

### 5.2. Midpoint control without a terminal trace error

Fix this seam and write \(D_0=2\pi i R_q\). The ascending interaction product of the open-seam dynamics is
\[
  (e^{B'_q}M)^m
  =\left[\prod_{j=0}^{m-1}e^{\operatorname{Ad}_{e^{jD_0/T}} B'_q}\right]M^m .
\]
In each interval \([j/T,(j+1)/T]\) replace left-node sampling by the midpoint. This is **one common unitary conjugation**, \(e^{D_0/(2T)}\), of the entire interaction product and it commutes with the terminal module \(M^m\). Hence the normalized trace is unchanged exactly, with no accumulation of a half-step error.

For the continuous ascending evolution use the right-generator ODE \(E'(t)=E(t)\mathcal A(t)\), \(E(0)=I\), \(\mathcal A(t)=T\operatorname{Ad}_{e^{tD_0}} B'_q\). After opening the seam, every nonzero block has genuine integer difference matching its original centered j on \(R_q\). Consequently
\[
 \|\mathcal A'(t)\|_2=T\|[D_0,B'_q]\|_2\le 2\pi T\Lambda\|B\|_2 .
\]
This follows by HS orthogonality of the ordered spectral blocks, not an operator bound on the large diagonal R. Duhamel on a single interval comparing the exact continuous flow with its constant midpoint generator costs at most this derivative bound times \(\int_{j/T}^{(j+1)/T}|t-(j+1/2)/T|\,dt=1/(4T^2)\). Each constant midpoint flow is exactly the corresponding interaction factor. At \(m\le14T\) the total error is therefore \(\le7\pi\Lambda\|B\|_2\). A sharper optional midpoint bound is \(7\pi(\sum_j j^2\|B_j\|_2^2)^{1/2}\).

### 5.3. Exact static rotating frame and guards

The right-generator evolution has the exact solution
\[
 E(t)=\exp\!\left(t(TB'_q+D_0)\right)e^{-tD_0}.
\]
Differentiate in this order; the right-generator equals \(T\operatorname{Ad}_{e^{tD_0}}B'_q\), as required. At \(t=m/T\), \(M^m=\mu_q^m e^{tD_0}\), so
\[
 E(m/T)M^m=\mu_q^m\exp(i(m/T)H_q).
\]
There is no early/late ordering reversal, and the final identity holds at **every integer m**, not only m multiple of T. Skewness of \(B'_q\) makes \(H_q\) self-adjoint.

Use the earlier exact quantities \(s=N10^{-80}\), \(a=1.151\), \(\sigma=66033/160000\), \(\sigma_{\max}=\sigma+1/40000\), \(b=125as\), \(h^2=s^2\sigma_{\max}T/(8\Lambda)\), and \(d_2=2bh+bs\sqrt{\sigma}\). Native full-bare mode HS masses give
\[
  \|B\|_2\le s\sqrt{\sigma_{\max}(2\Lambda+1)/T}+d_2
      <1.842\cdot10^{-38}.
\]
Thus the additional seam plus midpoint cost is at most \((14\sqrt2+7\pi)\Lambda\|B\|_2<2.31\cdot10^{-6}\). Directed exact rational guards with \(\pi<22/7\) give the more precise envelope .0008688428416954401 after addition to .0008665340243828961. One may tighten with the two weighted bounds above, using \(\|R_j\|_2^2\le s^2\sigma_{\max}/T\), \(\sum |j|=\Lambda(\Lambda+1)\), \(\sum j^2=\Lambda(\Lambda+1)(2\Lambda+1)/3\) and the old HS bound \(d_2\) for the correction. This optional envelope gives .0008680096020187251 but is not needed for the strict .00087 statement. The alternate audited \(\Lambda=2.2\cdot10^{30}\) previous trace model yields a similarly phased static comparison <.000946 with its own seam.

The exact standard-library replay passes in normal and optimized Python with identical output. Static spectral evaluation remains open.

## 6. Transport of cyclically ordered unfolded gaps

The trace comparisons above come from **a one-step normalized nuclear
distance**, after unitary gauge changes, not merely from bounds for
the scalar traces. In particular for the chosen seam \(q\) and a
unitary conjugate \(V\) of the physical \(U\), put
\(V_{\mathrm S}=\mu_q\exp(iH_q/T)\). Exact skew gauges, seam deletion,
and the midpoint comparison at one step give
\[
  \|V-V_{\mathrm S}\|_{1,\mathrm{norm}} < .00087/(14T).
\]
Here the conjugation by the midpoint diagonal commutes with the bare
terminal \(M\) and can be absorbed in \(V\). The seam error was a
one-step Duhamel estimate and the exponent comparison is between
unitaries. The bound at one step is therefore the same per-step bound
from which the preceding estimate for \(m\) was obtained.

For any two finite unitaries \(V_0,V_1\), let \(K=\log(V_0^*V_1)\) be
a skew logarithm with eigenangles in \([-\pi,\pi]\).
The chord-arc inequality gives
\[
 \|K\|_{1,\mathrm{norm}}\le (\pi/2)\|V_0-V_1\|_{1,\mathrm{norm}} .
\]
Along \(V_0 e^{tK}\), choose continuous cyclically ordered lifts
\(\theta_j(t)\) with \(\theta_{j+N}(t)=\theta_j(t)+2\pi\).
This is possible by choosing a cut disjoint from the spectrum on
each sufficiently short time interval and then relabeling cyclically
on overlaps; ordered eigenvalues of the local Hermitian logarithm
are Lipschitz. At points of differentiation, the phase velocities in
a degenerate eigenspace are the first-order eigenvalues of the
compression of \(-iK\) to that eigenspace. This follows by
differentiating the local matrix logarithm on the eigenspace, where
its exponential has scalar value. In particular their total
absolute sum is bounded by the nuclear norm of \(-iK\), by trace-norm
contraction under spectral pinching. Integration gives
\[
 \frac1N\sum_{j=1}^N|\theta_j(1)-\theta_j(0)|
 \le\|K\|_{1,\mathrm{norm}} .
\]
For each fixed index distance \(1\le r<N\), couple the empirical
unfolded gaps \(N(\theta_{j+r}(t)-\theta_j(t))/(2\pi)\) at \(t=0,1\)
using this same index. The endpoint triangle inequality then gives
\[
 W_1(\mathrm{Gap}_r(V_0),\mathrm{Gap}_r(V_1))
 \le (N/2)\|V_0-V_1\|_{1,\mathrm{norm}}.
\]
Common scalar phase and cyclic index choice do not alter these
empirical gap laws. Since \(N/T=41/5\), for the original physical map
and the static Hermitian comparator the right hand side is
strictly below \(.000255\), for every such \(r\), with no simplicity or
occupancy hypothesis. This transfers one-dimensional fixed-index
gap distributions at the stated finite dimension; it does not
evaluate those distributions, control an untruncated sum over all
index distances, or assert a point-process limit.


For a common uniformly distributed origin on the unfolded circle of
length N, the same coupling of matched phases also transfers interval
count laws in total variation. For an interval of any length at most N,
the two origin sets which would include a given matched point differ
by a symmetric difference of length at most twice its circular
displacement. A union bound over matched pairs gives a probability of
different counts at most twice the mean unfolded displacement, below
.000255. The joint count law of any fixed collection of \(b\) intervals
similarly has total variation error at most \(b\cdot .000255\).
This is a finite comparison for the spectrally shifted static model
and the original map; it is not an evaluation of either law.

## 7. A linear static comparator with essentially the same error

There is also a static comparator with only the linear correction retained.
Write the corrected static matrix as \(D+V_R+V_Y\), where \(D=2\pi R_q\),
\(V_R=-iT(W_{\le\Lambda})'_q\), and \(V_Y=-iT(Y_{\le\Lambda})'_q\).
The same seam \(q\) is chosen to minimize the normalized nuclear crossing
term, so it satisfies the sharp weighted seam bound in Section 5. The
prime denotes the same open-seam matrix-block mask in both terms.

From the uniform centered full-M output mode bound of Section 3 every integer \(j\) open-seam block of \(V_Y\) has normalized HS norm \(<C=181s^2T/\sqrt{\Lambda}\). Opening the seam preserves orthogonality and integer differences of all retained blocks. Split \(V_Y=V_{Y,\le J}+V_{Y,>J}\) across those actual integer differences at \(J=10^{14}\), and solve \([D,K]=-V_{Y,>J}\) with \(K_j=-(V_Y)_j/(2\pi j)\) for \(|j|>J\), zero otherwise. Here \(K\) is skew because \(V_Y\) is Hermitian and the sign reverses under taking adjoints. Hence
\[
 \|K\|_2 \le \frac{C}{\pi\sqrt{2J}},\quad
 \|V_{Y,\le J}\|_2 \le C\sqrt{2J+1},\quad
 \|V_Y\|_2\le C\sqrt{2\Lambda+1},\quad
 \|V_R\|_2\le s\sqrt{\sigma_*(2\Lambda+1)T}.
\]
The first bound uses \(\sum_{j>J}j^{-2}\le1/J\), and the last uses the audited native full-mode masses with \(\sigma_*=(66033+4)/160000\). All norms here use normalized Schatten conventions.

Conjugate \(H\) by \(e^{-K}\). In \(e^{-K}De^K\) the exact first commutator is \([D,K]=-V_{Y,>J}\). The second integral remainder, using the unitary adjoints and \(\|[X,K]\|_1\le2\|X\|_2\|K\|_2\), is at most \(\|K\|_2\|V_{Y,>J}\|_2\); there is no factor \(\|D\|\). Conjugating \(V_R+V_Y\) costs at most \(2\|K\|_2(\|V_R\|_2+\|V_Y\|_2)\). Putting the low quadratic term in the error gives
\[
 \|e^{-K}He^K-(D+V_R)\|_1
 \le C\sqrt{2J+1}+\|K\|_2(2\|V_R\|_2+3\|V_Y\|_2).
\]
Apply unitary Duhamel for time \(m/T\); \(m=1\) preserves the normalized nuclear one-step comparison before tracing, with only an extra physical-map conjugation by \(e^{-K}\). This is an actual static Hermitian argument at literal physical coupling, not a perturbative evaluation of the full time-dependent problem without its previous gauges.

Use the weighted seam and midpoint envelope \(<.000868010\) for the original
comparison. The additional static deletion estimate is \(<.000002563\)
for \(m/T\le14\), hence the original normalized power traces, including
the scalar \(\mu_q^m\) explicitly on the static side, compare to the
linear Stark matrix \(D+V_R\) within \(.000870573<.000871\).
This is again a one-step normalized nuclear comparison after unitary
conjugation, with the displayed cap divided by \(14T\). The formula in
Section 6 gives \((41/140)(.000870573)<.000255\) for unfolded gap and
interval count transfer also to the linear static model. More generally
for any nonnegative bounded-variation test \(f\) on the unfolded circle
and the same uniform origin \(o\), the difference of the two expected
\(\exp[-\sum_i f(x_i-o)]\) is bounded by the mean unfolded displacement
times \(\operatorname{Var}(f)\). Indeed integrate the per-point translate
difference using \(\int |f(x+\delta)-f(x)|\,dx\le |\delta|\operatorname{Var}(f)\);
the exponential on the nonnegative axis is one-Lipschitz. This is a
finite local test comparison without occupancy hypotheses, not a limit
law or an evaluation of the static model. In particular the linear
band is still \(\Lambda=3\cdot10^{30}\), not the protected \(|j|\le1\) band.



## 8. Intermediate linear-band comparison
Fix \(p=41,N=p^{33},T=5p^{32},s=N10^{-80}\), the original zero-character \(U=e^{isA}M\), and \(\Lambda=3\cdot10^{30}\). Use the actual localized full-\(M\) comparison, static rotating frame and quadratic deletion in the three notes named below. The bare scalar at the selected seam \(q\) is \(\mu_q\) and its integer energy lift is \(R_q\). For each row of this table one can choose one seam and unitary conjugation so that the actual physical one-step map is within \(\epsilon/(14T)\) in normalized nuclear norm of the **pure linear** Stark model
\[
  \mu_q\exp\!\left[\frac iT \bigl(2\pi R_q+sT(A_{\le J})'_q\bigr)\right].
\]
Here \(A_{\le J}\) is the centered bare-\(M\) spectral band, and the prime means the exact open-seam matrix-block mask. In particular at every integer \(0\le m\le14T\), the actual and static power traces differ by \(<\epsilon\) in normalized trace.
\[
\begin{array}{c|c|c}
J & Q\ \text{(proof-only second gauge threshold)} & \epsilon\\
10^{18}&81\,000\,000&.018\\
4\cdot10^{18}&144\,000\,000&.00616\\
10^{19}&222\,000\,000&.00362\\
10^{20}&689\,000\,000&.00174\\
10^{21}&2\,175\,000\,000&.00129\\
10^{22}&6\,876\,000\,000&.00110
\end{array}
\]
The remaining linear band is still too wide for the protected window simulation. In particular no rare trace, canonical value, or limit is evaluated. At \(J=10^{18}\) the full linear bandwidth is reduced by the factor \(3\cdot10^{12}\) compared to the \(\Lambda\) bridge, at an explicitly quantified finite cost.

### Sources reused exactly

- Sections 1–4, §§2–4: actual 32-mark Fourier amplitudes and the split output orbit multiplicity (regular tangencies and exact inverse centers), uniform centered bare-mode masses with \(\sigma_*=(66033+4)/160000\), dynamic two-gauge comparison.
- Section 5, especially weighted seam and weighted midpoint; bgs_41_n33_full_M_static_Stark_bridge_replay.py.
- Section 7: normalized nuclear deletion of the previous explicit quadratic correction. Its weighted one-step error \(<.000870573/(14T)\) uses an average only in the initial seam piece. We are free to reselect \(q\) by averaging the *sum* of that earlier seam and the new seam pieces. The midpoint and original quadratic deletion bounds are uniform in \(q\). Thus the earlier numerical cap remains valid as the average contribution to one combined bound, not an assumption that several optimal seams coincide.

### 1. First static denominator gauge, with exact treatment of the seam

Let \(\mathcal V=sT A_{\le\Lambda}\) be the cyclic Hermitian linear matrix, \(\mathcal V_l=\mathcal V_{\le J}\), and \(\mathcal V_h=\mathcal V-\mathcal V_l\). Define cyclic skew \(K_j=-\mathcal V_j/(2\pi j)\) for \(J<|j|\le\Lambda\), zero otherwise. Use a subscript \(o\) for the corresponding open-seam matrices. \(D=2\pi R_q\) satisfies \([D,K_o]=-\mathcal V_{h,o}\) since each retained shift has genuine integer eigenenergy difference \(2\pi j\). Exact integration of unitary conjugation twice for \(D\) and once for \(\mathcal V_o\) yields
\[
 e^{-K_o}(D+\mathcal V_o)e^{K_o}
 =D+\mathcal V_{l,o}
  +\int_0^1\operatorname{Ad}_{e^{-uK_o}}
   \big(u[\mathcal V_o,K_o]+(1-u)[\mathcal V_{l,o},K_o]\big)\,du.
\]
Write \(C=[\mathcal V,K]\), \(C_l=[\mathcal V_l,K]\), \(Z=(C+C_l)/2\), all Hermitian. First replace both open commutators INSIDE the exact adjoint by the cyclic commutators. This costs normalized nuclear at most \(2(\|K\|_2\|\mathcal V-\mathcal V_o\|_2+\|\mathcal V\|_2\|K-K_o\|_2)\); the same estimate bounds the low commutator since both corresponding HS masks can only shrink. Unitary adjoint preserves that bound and the convex coefficients sum to one. Only then replace the adjoints on the cyclic commutators by the identity. Unitary integration and \(\|[F,K_o]\|_1\le 2\|K_o\|_2\|F\|_2\) give the additional cost
\[
 \|K\|_2\left(\tfrac23\|C\|_2+\tfrac13\|C_l\|_2\right).
\]
In particular there is no \(\|K\|_{\mathrm{op}}\) factor multiplying seam defects, and no use of HS seam commutators. The resulting comparison Hermitian target is \(D+\mathcal V_{l,o}+Z\). Before the second gauge open the seam in \(Z\), whose centered output bandwidth is \(2\Lambda\).

### 2. Actual cyclic commutator bound: no unitarity surrogate

For \(I=\{k:|k|\le\Lambda\}\) or \(I=\{k:|k|\le J\}\) according to \(C,C_l\), their exact \(\nu\)-mode lag factors, up to an irrelevant sign in the expansion or equivalent sign convention for lag, are
\[
 F_{\nu,d}= -\sum_{\substack{J<|j|\le\Lambda\\ \nu-j\in I}}
             \frac{e_T(-jd)}{2\pi j}.
\]
Indeed \(K=-s\sum_{j}(2\pi j)^{-1}\sum_\ell e_T(-j\ell)\operatorname{Ad}_M^\ell A\), and \(\mathcal V_I=s\sum_{k\in I}\sum_{\ell'}e_T(-k\ell')\operatorname{Ad}_M^{\ell'} A\); substituting \(\ell=\ell'+d\) leaves the \(\nu\)-mode projection in \(\ell'\) and the displayed scalar. Each raw pair contributes \(s^2T\) times that lag factor and the \(\nu\)-projection of its Weyl commutator. Its output orbit is that of \(S^da+b\). Wrap in the frequency intersection is excluded as the indices have actual sums \(|\nu|\le2\Lambda<T/2\).

Let \(B=T/J\), \(D_d=\mathrm{dist}(d,T\mathbb Z)\). Parseval gives \(\sum_d |F_{\nu,d}|^2\le B/(2\pi^2)<B/18\). For the large interval \(I\) the sum index has at most two monotone intervals, one per sign. The triangle bound is at most \(\log(\Lambda/J)/\pi<10\) for \(10^{17}\le J\le10^{22}\). Abel/geometric summation on each interval, with \(|1-e_T(d)|\ge4D_d/T\), gives total envelope \(|F_{\nu,d}|\le\min(10,B/(6D_d))\). For the small interval \(I\), only one sign and one interval of length at most \(2J+1\) survive; its cap is \((\log 3+1/J)/(2\pi)<1/5\), and its envelope \(\min(1/5,B/(12D_d))\). In each formula at zero use the constant cap.

For a progression of spacing \(T_h\), apart from its nearest point, distances are bounded below by the two lists \((n-1/2)T_h\), \(n\ge1\). With a cap \(M\) and denominator bound \(B/(aD_d)\), the excluded-nearest squared mass is at most \((8M/a)B/T_h\), from \(\sum_{n\ge1}\min(1,x^2/n^2)\le2x\). The coefficients are thus \(40/3\) and \(2/15\), respectively. Use the native exact orbit multiplicity facts in the localized quadratic cutoff note:
1. For regular primitive outputs, the lag multiplicity is at most \(2p^{\min(t,16)}\), where each tangent layer \(t\ge h\) is at most one progression of step \(T_h=5p^{h-1}\).
2. In the exact inverse-aligned pairs, the only nonprimitive cases, the lag multiplicity after dividing by the output valuation is at most 2, and the projection increases the orbit averaging weight by \(p^{v_p(o_d)}\). Its layers \(v_p(o_d)\ge h\) are the inverse-center progressions; the nearest point \(0,\pm1\) is an exact zero commutator and is omitted.

Expanding \(p^t=1+\sum_{h\le t}(p^h-p^{h-1})\), each progression tail gets multiplier \((p^h-p^{h-1})/T_h=8\). The at most 16 regular nearest points cost at most \(100p^{16}\) (or \(p^{16}/25\)), less than \(B\) for all listed \(J\). The inverse layers go through 32 and have no nearest term. Thus weighted lag sums, excluding the separate multiplicity factor 2, are \(<3415B\) and \(<35B\), respectively (for example inverse contributions \(B/18+32\cdot 8\cdot (40/3)B\) and \(B/18+32\cdot8\cdot(2/15)B\)). The Weyl commutator phase multiplier is bounded by 2, and the sum of absolute pair amplitudes by \(1.151^2\). The same output-orbit Fourier projection as in the earlier localized cutoff then gives
\[
 \|\widehat C_\nu\|_2 <220\,s^2T/\sqrt J,\qquad
 \|\widehat {C_l}_\nu\|_2 <23\,s^2T/\sqrt J.
\]
All these estimates are on the cyclic exact matrix before any seam selection. In particular \(Z\) has centered modal bound \(c_Z=122s^2T/\sqrt J\), and the previous nested cost is at most \(\|K\|_2\,155s^2T\sqrt{4\Lambda+1}/\sqrt J\).

### 3. Averaged seam costs and second static gauge

For \(\mathcal V\) and \(K\), use exact averaging of squared HS by \(|j|/T\) over seams and take square roots. The original full-mode amplitude ceiling gives
\[
 k_*=\frac{s\sqrt{\sigma_* T}}{\pi\sqrt{2J}},\quad
 v_* = s\sqrt{\sigma_*T(2\Lambda+1)},\quad
 b_v=s\sqrt{\sigma_*\Lambda(\Lambda+1)},\quad
 b_k=s\sqrt{\frac{32\sigma_*}{2\pi^2}},
\]
bounding respectively \(\|K\|_2,\|\mathcal V\|_2\), and the expected seam-crossing HS norms of \(\mathcal V,K\). The harmonic sum in the last bound is at most \(\log(\Lambda/J)<32\). Thus the initial commutator replacement averaged error is bounded by \(2(k_* b_v+v_* b_k)\).

For the opening of \(Z\) itself, the crossing HS square averages at most \(c_Z^2(2\Lambda)(2\Lambda+1)/T\). The crossing support normalized rank averages \(4\Lambda/T\), as both ends lie inside the two \(2\Lambda\)-wide boundary intervals. Cauchy therefore bounds the expected crossing nuclear by \(b_Z=c_Z\sqrt{(4\Lambda)(2\Lambda)(2\Lambda+1)}/T\). Combine these charges **and** the initial physical seam defect in a single nonnegative seam functional and choose one \(q\) minimizing that functional. All other errors are bounded uniformly in \(q\).

The remaining Hermitian matrix is \(D+\mathcal V_{l,o}+Z_o\). Delete \(Z_o\) entirely by the same static denominator argument as the previous quadratic deletion, now at \(Q\) from the table. Use \(k_2=c_Z/(\pi\sqrt{2Q})\), \(v_l=s\sqrt{\sigma_*T(2J+1)}\), \(z_*=c_Z\sqrt{4\Lambda+1}\) and \(z_l=c_Z\sqrt{2Q+1}\). The nuclear defect after the second fixed skew gauge is at most \(z_l+k_2(2v_l+3z_*)\). Summing all charges and using unitary Duhamel gives the bound
\[
 \epsilon \ \text{strictly exceeds}\ .000870573
 +14\left[2(k_*b_v+v_*b_k)+b_Z
  + k_*\,155s^2 T\sqrt{4\Lambda+1}/\sqrt J
  +z_l+k_2(2v_l+3z_*)\right].
\]
For \(m=1\) the new terms are divided by \(14T\); this and the previous midpoint/gauge proof give the spectral operator comparison directly. Powers or traces are not needed to establish one-step nuclear closeness.

## 9. Multistage bandwidth reduction with retained correction
Set \(p=41,N=p^{33},T=5p^{32},s=N10^{-80}\), and keep the original zero-character \(U=e^{isA}M\). Starting from the literal linear Stark bridge at \(\Lambda=3\cdot10^{30}\), successive static denominators give the following finite comparison. For each row, choose one seam \(q\) and a fixed unitary conjugation of \(U\). The resulting one-step unitary is within \(\epsilon/(14T)\) in normalized nuclear norm of
\[
  \mu_q \exp\!\left[\frac iT \bigl(2\pi R_q + (sT A_{\le J})'_q+B'_q\bigr)\right],
\]
where \(B\) is the explicit retained Hermitian quadratic correction defined by the schedule below and both primed masks are opened at that *same* seam. The \(B\) notation is a cyclic Hermitian matrix of actual centered bandwidth \(J\), not a bound on the number of arithmetic terms required to evaluate its entries. In particular every normalized trace at integer \(0\le m\le14T\) compares within \(\epsilon\), retaining \(\mu_q^m\) explicitly.
\[
 \begin{array}{c|c|c}
 J & \epsilon & \text{upper bound for each centered modal }\|B_j\|_2\\
 10^9 & .00191 & .000135\\
 10^8 & .00386 & .000408\\
 10^7 & .01153 & .001333\\
 5\cdot10^6 & .01376 & .001708\\
 4\cdot10^6 & .01519 & .001953\\
 3\cdot10^6 & .01668 & .002128\\
 2\,600\,000 & .01757 & .002225
 \end{array}
\]
For \(J=3\cdot10^6\), the maximum retained shift is \(10^{24}\) times smaller than in the starting \(\Lambda\) model. The ordered unfolded \(k\)-index gap W1 and common-origin one-interval count TV bounds are at most \(41\epsilon/140\) as in Section 6. This holds at literal coupling and is not an evaluation: in particular the retained correction has not been evaluated in computational windows, the global static trace remains unknown, and no implication for a fixed-\(\tau\) infinite subsequence follows.

### 1. Cyclic recursion and one common seam

Use the full proof of Section 8 for the two exact static gauges and its arithmetic orbit factors. We reiterate the one-stage variation, now accompanied by an inherited Hermitian correction. For a stage \(L\mapsto J<L\), the input matrix on the open seam is \(D+\mathcal V'_q+B'_q\), \(D=2\pi R_q\), \(\mathcal V=sT A_{\le L}\), \(B=B^*\) of centered band \(L\) with modal cap \(b\). Initially \(L=\Lambda,B=0,b=0\). Split \(\mathcal V=\mathcal V_l+\mathcal V_h\) at \(J\), and define **cyclic skew** \(K_j=-\mathcal V_j/(2\pi j)\) for \(J<|j|\le L\), zero otherwise. Then \([D,K'_q]=-\mathcal V'_{h,q}\).

The previous exact conjugation identity has integral of the convex combination \(u[\mathcal V'_q,K'_q]+(1-u)[\mathcal V'_{l,q},K'_q]\) under \(\operatorname{Ad}_{e^{-uK'_q}}\). Replacing its open commutators by cyclic commutators first (nuclear seam charge), then removing the adjoints (cyclic HS nested bound), leaves the **actual**
\[
  Z=\tfrac12\big([\mathcal V,K]+[\mathcal V_l,K]\big).
\]
Its centered cyclic bandwidth is \(2L\). The inherited \(B'_q\) may meanwhile be left untransformed at normalized nuclear cost \(\le 2\|K\|_2 b\sqrt{2L+1}\) via exact unitary Duhamel for its conjugation. Now open the seam in \(Z\), charging its crossing nuclear norm. This yields target \(D+\mathcal V'_{l,q}+\mathcal Q'_q\), with cyclic \(\mathcal Q=B+Z\). Use the second static skew gauge based on \(\mathcal Q'_{>J,q}\), dividing each open high-mode entry by \(-2\pi j\) as in the previous proof. Its first commutator with \(D\) cancels exactly \(\mathcal Q'_{>J,q}\); the remainders cost at most
\[
 \frac{b+z}{\pi\sqrt{2J}}
   \left(2\|\mathcal V_l\|_2+3(b+z)\sqrt{4L+1}\right)
\]
in normalized nuclear norm, where \(z\) is the cyclic modal cap of \(Z\). This estimate uses no \(\|D\|\) factor. Crucially, KEEP the low correction:
\[
  B_{\mathrm{next}}=(B+Z)_{\le J},\qquad b_{\mathrm{next}}=b+z .
\]
This recursion is entirely cyclic before taking any mask; each stage's two gauges are skew while \(B,Z,\mathcal Q\) are Hermitian. Their products give a unitary conjugation for the actual one-step comparison.

The seam used in all stages is chosen at once. The initial physical seam and each new open-vs-cyclic commutator and \(Z\)-crossing charge are nonnegative functions of the same seam. Choose a seam minimizing their sum, with uniform mean bounded by the sum of their individual estimates. All other terms, including inherited conjugation and second static gauge errors, use uniform bounds in \(q\). In particular one has not assumed agreement of several minimizing seams. The initial cost .000870573 at time 14 is the earlier combined uniform cost plus its initial seam average (Section 7). Multiply added static Hamiltonian costs by \(m/T\) by ordinary unitary Duhamel, giving the operator comparison even at \(m=1\).

### 2. Modal and seam constants for a stage

Let \(n\) be the least integer with \(L\le2^nJ\), \(M_*=(.694)n/3.14\). Thus the cyclic full commutator \([\mathcal V,K]\) has lag coefficient cap \(\log(L/J)/\pi<M_*\) and tail \(T/(6Jd_T)\), while \([\mathcal V_l,K]\) has cap \(1/5\) and tail \(T/(12Jd_T)\). The latter uses a single sign interval of length at most \(2J+1\) and \((\log 3+1/J)/(2\pi)<1/5\) for the stated stages. Both have Parseval mass bound \((T/J)/18\). On a progression of spacing \(T_h\), excluding the nearest point, the previous exact integrated squared cap bounds give \((8M_*/6)(T/J)/T_h\) and \((2/15)(T/J)/T_h\). The regular nearest terms in the full commutator are \(\le M_*^2p^{16}<T/J\), verified for every stage (the smaller commutator has nearest cap \(p^{16}/25<T/J\)). Inverse-aligned cases omit their nearest center exactly and have at most 32 valuation layers. With the native layer multiplier 8 and orbit multiplicity factor 2 from the earlier proof, modal commutator bounds therefore are
\[
  \frac{s^2T}{\sqrt J}\,c,\quad \frac{s^2T}{\sqrt J}\,23,\qquad
  c=\left\lceil 2(1.151)^2 \sqrt{2(2+342 M_*)}\right\rceil .
\]
The term \(342 M_*\) dominates \(32\cdot8\cdot(8M_*/6)\); the 2 covers the regular nearest term and Parseval. The small cap uses inverse weighted sum \(<35T/J\). Define \(z=(c+23)s^2T/(2\sqrt J)\) and \(d=(2c+23)s^2T/(3\sqrt J)\). The cyclic nested cost is at most \(\|K\|_2 d\sqrt{4L+1}\).

Write \(\sigma_*=(66033+4)/160000\). The native full-mode masses give the bounds
\[
 \begin{split}
 k &=s\sqrt{\sigma_*T/(2J)}/\pi,\ \
 v=s\sqrt{\sigma_*T(2L+1)},\ \
 v_l=s\sqrt{\sigma_*T(2J+1)},\\
 b_v &=s\sqrt{\sigma_*L(L+1)},\qquad
 b_k=s\sqrt{\sigma_*n(.694)/(2\pi^2)},\qquad
 b_z=z\sqrt{(4L)(2L)(2L+1)}/T.
 \end{split}
\]
Here \(k,v,v_l\) bound the HS norms of \(K,\mathcal V,\mathcal V_l\), respectively. \(b_v,b_k\) bound expected seam crossing HS for \(\mathcal V,K\), and \(b_z\) bounds expected seam crossing *nuclear* norm for \(Z\). These follow by exact crossing probability \(|j|/T\) and for \(Z\) by the expected support rank \(4L/T\). Thus total extra time-14 cost of a stage, **consisting of uniform terms plus an average over its seam parts**, is bounded by
\[
 14\left[
 2(kb_v+vb_k)+b_z+k d\sqrt{4L+1}
 +2k b\sqrt{2L+1}
 + \frac{b+z}{\pi\sqrt{2J}}\big(2v_l+3(b+z)\sqrt{4L+1}\big)
 \right].
\]
Add these stage bounds, not a norm sum inside a large exponential.

The companion exact rational replay includes the constants for Sections 8 and 9. It checks finite inequalities, not the numerical spectrum or full form-factor limit.
