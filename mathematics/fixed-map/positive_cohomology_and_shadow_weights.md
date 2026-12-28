# Positive cohomology representative of every normalized mixing Hölder potential

**Companion to BGS-TRACE-1892.** Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Companion to the uniform block-cost lemma and prospective local Gibbs shadow-packing theorem.** Retain exactly the hypotheses of that lemma: a mixing positive-entropy hyperbolic toral automorphism \(A\), a real Hölder potential \(\phi\) and \(P_A(-\phi)=0\). Its proof gives \(a=\min_{\nu\ {\rm invariant}}\int\phi\,d\nu>0\), and a finite integer \(t\ge1\) for which \(t^{-1}S_t\phi(x)\ge a/2\) everywhere. The following explicit cohomology identity means that no proof of the original positive-potential packing theorem needs to be changed at all.

Set
\[
 g(x)=\frac1t\sum_{j=0}^{t-2}(t-1-j)\phi(A^jx),\qquad
 \phi_+(x)=\frac1t\sum_{j=0}^{t-1}\phi(A^jx).
\]
(The sum defining \(g\) is empty for \(t=1\).) Each term is Hölder, and direct telescoping of the coefficients yields
\[
 \phi_+=\phi+g\circ A-g\ge a/2>0.
\]
The added coboundary integrates to zero against every invariant measure, so the variational principle gives \(P_A(-\phi_+)=0\), the same equilibrium, and the same pressure of every real scalar multiple. More strongly, for every \(m\ge1\) and \(A^m x=x\),
\[
 S_m\phi_+(x)=S_m\phi(x)+g(A^m x)-g(x)=S_m\phi(x).
\]
Thus every finite periodic-root weight, every product over finitely many roots, every weighted sum over any prescribed carry/shadow event, and every normalized periodic-root probability are **identical**, not merely asymptotic. The earlier theorem for a positive pointwise potential applies verbatim using \(\phi_+\); this proves the generalization for \(\phi\) without revisiting any omitted-block or seam argument. Nonperiodic segment weights differ by at most \(e^{2\|g\|_\infty}\) multiplicatively but the periodic statement needs no such loss.

A genuinely nonpositive pointwise example within the same toral class is \(\phi=H+u\circ A-u\), with \(H=h_{\rm top}(A)>0\) and a real smooth \(u\) chosen to have a sufficiently large negative drop at some \(x\) with \(Ax\ne x\). Its pressure is zero and every periodic weight is precisely that of the constant potential \(H\), even though \(\phi(x)<0\). This exact cohomology transfer has no implication about relative quantum phases or the pinned spectral target.
