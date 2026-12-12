# A negative incidence-only subtotal at the full maximal-run rate

**BGS-TRACE-641**. Independently reviewed analytic source.

12 December 2026. Independent audit and extension. Use X = physical_native_dense_phase_maximal_runs.md (X1–X10, §7), O = physical_native_dense_phase_incidence_only_obstruction.md and A = physical_native_four_switches_intrinsic_cell.md. All clocks, lifts, complex coefficients and the labelled incidence matrix are those of X. No added phase, distance value, goodness flag or root is an input to the selector.

## Statement

Use \(D_0=2\sqrt2,\ \lambda=3+2\sqrt2,\ R=\lambda/\sqrt{2\pi D_0}\) and \(\delta=R/\sqrt N\) in the quotient eigenbasis sup metric. Use the same \(a,\kappa,\eta,H,J,L,W,s\) as X §§1–2, with \(s\) even just below \(c_0m^\eta\). Thus \(\eta=(2+\kappa)/(2+2\kappa)>3/4-10^{-68}\) with the sharp cones. There is a transpose-invariant Boolean indicator \(T_-(E)\), supported on incidence matrices admitting a perfect matching, with
\[
  \sum_{x,y}\overline{\beta(x)}\beta(y)T_-(E)
            \ \le -\exp(c_R m^\eta).
\tag{1}
\]
The sum is exactly real. The same indicator works on ordered distinct primitive orbits in rooted convention. One can even choose it **disjoint** from the homogeneous positive X selector. This is about a selected physical subtotal under a fixed, unmodified operator. No signed statement on arbitrary enlargements or the complete sum is implied.

## 1. Mixed joins, and why there is no grid or extra root convention

Use all connected schedules from X, with target start \(b_i\) of source arc \(i\), successor \(\pi(i+1)\) and cyclic length \(l_i\). Designate any **one unordered transposition** of \(\pi\) as special. Set \(h_j=0\) on its two cut labels and \(h_j=H\) otherwise, so \(h_j=h_{\pi(j)}\). At the target date \(b_j\) the outgoing prediction starts at \(a_j\) and the incoming prediction ends at \(a_{\pi(j)}\).

Require
\[
 E_{a_i+t,b_i+t}=1\qquad(-h_i\le t\le l_i+h_{i+1})
\]
for every arc \(i\). At each join \(b_j\) require the incoming terminal zero
\[
 E_{a_{\pi(j)}+h_j+1,\,b_j+h_j+1}=0 .
\]
Only at the two special joins require also the outgoing initial zero
\[
 E_{a_j-1,\,b_j-1}=0 .
\]
Thus the incoming prediction misses at \(+1\) and the outgoing prediction misses at \(-1\) at a special join. Interchanging the predictions in either zero would contradict an interior hit. Take the Boolean union over all schedules and all \(s\) choices of the distinguished transposition. Half-open arcs give a perfect matching. The inverse schedule is obtained by keeping the same arc labels, exchanging source and target successors \(c\) and \(\pi c\) and then relabelling. Since \(\pi(\pi c)=c\), the same pairs of arc starts are paired, including the designated pair. Start pads, end pads and zero bits are transposed literally. Thus the Boolean union is invariant under transpose, and conjugate symmetry gives an exactly real sum, even before any good-source restriction.

**Uniqueness.** On a good source the X comparison on long common interiors gives a bijection of joins in cyclic order within \(J\), with identical incoming and outgoing offsets at corresponding joins. This argument uses only the unpadded hits and the spacing \(L=100J\). Lift two matched joins locally to \(t,t'\) with \(|t-t'|\le J\), and write \(h,h'\in\{0,H\}\) for their pads. The incoming terminal zero forces
\[
                         t+h=t'+h'.
\]
Indeed if one terminal is earlier, its next zero is a required hit on the other incoming run with the same offset; that run began at least \(L-J-H\) dates further back. If \(h=0,\ h'=H\), this equality gives \(t'=t-H\). The other outgoing run begins its padded hits at \(t'-H=t-2H\) and continues well past \(t\). Its hit at \(t-1\) contradicts the special outgoing initial zero with the same offset. The other order is identical. Thus the pad types agree and \(t=t'\). All cuts, offsets, lengths, the pairing and the special pair now agree. This also excludes any overlap on good sources with the homogeneous positive X description. There is no need to discard cuts near time zero or to give ordinary joins a second zero.

## 2. The special single-pair coefficient

Use X4 at \(H=0\) in both orientations, with auxiliary cut gap \(d(z,v)\le3\delta\), and add the stable-side miss \(d(F^{-1}v_*,F^{-1}R_*)>\delta\) for both triples of X4. Call this cell \(D_*\). Let \(p_*,I_*\) denote its mass and signed integral against the exact \(\nu_h^{\otimes2}\) and X6 kernel, respectively, using the scalar parameter \(h=(2\pi N)^{-1}\) of X. The positive area comparison from X §5 steps 1–2 applies to the extra wall: hold the horizontal label fixed, vary the vertical label, and use the stable dominant component under one inverse iterate. The derivative on either side of the origin is uniformly bounded away from zero. The collar oscillation and enlarged-wall cost are \(O(e^{-cJ})\). Consequently for this **one** factor the h-law integral differs from the area integral by \(O((J/N^2+e^{-cJ})\delta^2+e^{-cJ})=o(N^{-1})\), for both mass and signed kernel. Do not make this substitution on the whole signed product.

In A's normalized oriented product chart write \(v=\Psi_z(\xi,\upsilon)\). The unstable column \(e^u_z\) has unit eigenbasis sup norm; the stable column \(e^s_z\) is symplectically rescaled, **not** of unit norm. Put
\[
  \widehat e^s_z=e^s_z/\|e^s_z\|,\quad
  D(z)=\omega(e^u_z,\widehat e^s_z)=1/\|e^s_z\|,\quad
  X=\sqrt N\,\xi,\quad Y=\sqrt N\,\|e^s_z\|\upsilon ,
\]
\[
       A_+(z)=\|DF(z)e^u_z\|,\qquad
       A_-(z)=\|DF^{-1}(z)\widehat e^s_z\| .
\]
The narrow projective slopes are bounded by \(10^{-68}\), since both derivative matrices in the eigenbasis are within \(10^{-70}\) in operator sup norm of their diagonal linear parts and preserve that narrow cone in the corresponding direction. As the physical eigenbasis has absolute determinant \(2\sqrt2\),
\[
 |D(z)/D_0-1|\le10^{-136},\qquad
             |A_\pm(z)-\lambda|\le10^{-70}.
\tag{2}
\]
The stable orientation may have negative dominant coordinate; all distance bounds use absolute values. The sign orientation only enters through the positive \(D(z)\) in the area formula.

By the uniform \(C^{1,1/2}\) local charts, in the bounded scaled region the two unstable side lengths times \(\sqrt N\) are \(|X|+o(1)\) and their forward images have lengths \(A_+(z)|X|+o(1)\). The two stable lengths and their backward images give \(|Y|+o(1)\) and \(A_-(z)|Y|+o(1)\), uniformly. Hence \(D_*\) converges in scaled symmetric-difference area for each base point, uniformly, to
\[
 \mathcal R_z=\{R/A_+(z)<|X|\le R,\quad R/A_-(z)<|Y|\le R\}.
\]
Indeed all errors are confined to uniformly vanishing strips of finitely many straight walls. The auxiliary gap bound is slack by the triangle through a bracket, or the chart derivative bound. In these variables
\[
 dm_0(v)=N^{-1}(D(z)+o(1))\,dX\,dY,\qquad
 N j_z=D(z)XY+o(1)
\]
by A (4),(6). The remaining logarithm of X6 is \(o(1)\) by Lipschitz \(\phi\), the geometric tails and the sup bounds for the two other scalar observables. It follows that
\[
 N I_*=\int dm_0(z)\ D(z)\int_{\mathcal R_z}e^{-2\pi iD(z)XY}\,dX\,dY+o(1).
\tag{3}
\]
The limiting expression is real by reflection in one coordinate **for each base point**, even at the fixed nonzero coupling. The corresponding formula with integrand 1 holds for \(Np_*\).

For both integrals replace \(A_\pm(z)\) by \(\lambda\) and \(D(z)\) by \(D_0\) at additive cost \(<10^{-60}\) in the scaled answer. Indeed \(R<2,\ D_0<3\), the lower endpoints change by \(<10^{-70}\), all rectangles lie in \([-2,2]^2\), and the phase and density variations are bounded using (2). Put
\[
 J_{\rm Si}=\operatorname{Si}(\lambda^2)-2\operatorname{Si}(\lambda)+\operatorname{Si}(1),
 \qquad \operatorname{Si}(x)=\int_0^x\sin t\,dt/t .
\]
Scaling by \(R/\lambda\) in both directions changes the first-quadrant phase to \(xy\) on \([1,\lambda]^2\). Integration first in \(y\) gives \(\int_1^\lambda\int_1^\lambda\cos(xy)\,dy\,dx=J_{\rm Si}\). Thus
\[
 N I_*=(2/\pi)J_{\rm Si}+O_{\le}(10^{-60})+o(1),\qquad
 Np_*=(2/\pi)(\lambda-1)^2+O_{\le}(10^{-60})+o(1).
\tag{4}
\]
The fixed distortion is **not** an \(o(1)\) at the physical coupling. A coarse analytic sign check is \(\operatorname{Si}(\lambda^2)\le\pi/2+2/\lambda^2\), \(\operatorname{Si}(\lambda)\ge\operatorname{Si}(2\pi)\ge\pi/2-1/(2\pi)-1/(2\pi)^2>1.38\), \(\operatorname{Si}(1)<1\), by two integrations by parts and monotonicity on \([\pi,2\pi]\). The independent series guard below avoids needing the infinite sine integral. It gives \(2J_{\rm Si}/\pi\in(-.20972076111932,-.20972076111931)\), \(2(\lambda-1)^2/\pi\in(14.84196779766782,14.84196779766783)\), and \(-J_{\rm Si}/(\lambda-1)^2>1/72\). In particular eventually \(\Re I_*\le -p_*/72\), \(\Im I_*=o(p_*)\).

## 3. Growing-order product and Boolean union

Use \(D,p_D,I_N\) unchanged from X for the \(s-1\) ordinary factors. At a special join a selected pair has cut gap \(\le2\delta\), at an ordinary one \(\le2\gamma,\ \gamma=\delta b^{-H}\), by the cone estimate with different left/right pads. For the converse shadow comparison use the maximum gap \(3\delta\) for uniform contraction and \(O(\delta)\) tracking. The pad extension remains inside a fixed small lift since \(B^{H+1}\delta=o(1)\) at X's scales. The opposite ends of every closed padded arc control all inner hits by the cone maximum principle; no loss of a special pad invalidates the opposite ordinary endpoint comparison. The isolated bracket matching at all wall offsets, including \(-1\) on special joins, still costs \(O(e^{-cJ})\) by X §4. Scalar and ribbon tails still use the conservative uniform \(O(\delta)\) initial error on all strings. The special local kernel has modulus \(\exp O(\delta+N^{-2}\log m)\), so the cumulative product bound becomes \(\exp O(\delta+s\gamma+sN^{-2}\log m)=e^{o(W)}\); its phase is retained, not assumed small.

For each fixed labelled schedule and designated transposition, X8–X10 consequently give
\[
 e^{mP_h}\big[I_* I_N^{s-1}
           + O(p_* p_D^{s-1}e^{-cJ})\big].
\tag{5}
\]
Indeed \(p_*\asymp m^{-1}\), \(p_D\ge m^{-2}\), so any one ambiguous pair-word wall costs at most the common product of masses times \(O(m^2e^{-cJ})\). A union over \(s\) walls and deletion of at most two pair constraints in the good-source exclusion cost polynomial factors only. These are absorbed by reducing \(c\) and increasing \(A_0\). The products of outer masses have the same control. The absolute boundary and imprimitive corrections \(O(\mathrm{poly}(m)e^{-c'm})\) are negligible since \(s\log m=o(m)\). The ordered inverse calibration X §7 is applied only to the **homogeneous ordinary** kernel at the same \(H,J,L\), giving \(\arg I_N=O(e^{-cJ})\); no symmetry of the special local law is assumed at finite \(N\). X9 gives \(|I_N|^{s-1}\ge p_D^{s-1}e^{-C_2 W}\). Hence, after choosing \(A_0\) sufficiently large, (4)–(5) imply a negative real contribution per schedule of magnitude at least \(c\,p_*p_D^{s-1}e^{-C_2W}\), also after the good-source and primitive restrictions.

On good sources the uniqueness in §1 allows summing all \(s\) choices and all X schedules. Reintroducing arbitrary other accepted pairs costs at most the sum of the absolute exclusion errors above, without any sign assumption. To enforce disjointness from the positive X selector, replace \(T_-\) by \(T_-(1-T_+)\) with \(T_+\) the homogeneous X Boolean union. This removes no good-source pairs and preserves transpose invariance. Finally \(p_D\le C\delta^2\) by its \(3\gamma\) cut-gap restriction and the positive comparison of X §5, so \(p_*/p_D\) is bounded below by a fixed positive constant. The X §6 counting bound multiplied by \(s\,p_*/p_D\) gives (1) with a possibly smaller \(c_R\).

One may instead prescribe the pair containing the smallest source cut. The slightly weaker family still yields (1) for the **real part**, with the factor \(s\) removed. Its transpose invariance is not automatic, which is why the union over distinguished pairs is preferable.
