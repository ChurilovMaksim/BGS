# The full peak-curvature inverse problem and two ordinary Clark weight lists

**Candidate, exact finite mathematical scope; no claim of independent priority.** The conclusions apply in all dimensions to simple circular spectra, in particular the literal zero-characteristic native tower at the physical coupling by BGS-FM-008. This is a different observable from the root values of the reciprocal secular derivative in BGS-TRACE-2071/2072. Everything in the unmarked peak statement is intrinsic to the actual secular polynomial. There is no spectral smoothing, ensemble hypothesis, or evaluation of the native microscopic limit.

## 1. Curvature coordinates: an all-dimension unmarked statement

Let \(n\ge2\), let \(0=x_1<x_2<\dots<x_n<2\pi\) be the ordered eigenangles after a common rotation, and write \(x_{n+1}=2\pi\), \(P(z)=\prod_i(z-e^{ix_i})\). In gap \(i\) let \(y_i\) be the unique local maximum of \(L(t)=\log|P(e^{it})|\). Define
\[
 K_i=-L''(y_i)>0,\qquad q_i=\frac{n}{4K_i}.
\]
Then \(\sum q_i=1\). The map \((x_i)\mapsto(q_i)\) with cyclically ordered labels is a real analytic diffeomorphism of the open configuration simplex onto the **entire** open probability simplex. Thus positive candidate curvatures \(K_i\) occur precisely when \(\sum_i K_i^{-1}=4/n\), and they then identify the spectrum uniquely modulo rotation. The clock gives \(q_i=1/n\), and only the clock does. The labels of the peaks matter: a histogram does not resolve their cyclic order.

There is a global, dimension- and gap-independent error estimate. For ordered reconstructions from \(q,q'\), respectively, there is a real \(b\) for which
\[
 \left(\frac1n\sum_i (x'_i-x_i-b)^2\right)^{1/2}
 \le 2\min\!\left\{\sqrt{\chi^2(q'\Vert q)},\sqrt{\chi^2(q\Vert q')}\right\},
 \qquad \chi^2(v\Vert u)=\sum_j (v_j-u_j)^2/u_j.
 \tag{1}
\]
Here \(x\) and \(x'\) are the positively ordered real lifts starting at the same chosen label; this is a common rotation and does not permit independent relabeling. The constant 2 is sufficient; optimality is not asserted. In particular (1) with clock reference \(u\) gives RMS error at most \(2\sqrt{n\sum q_i^2-1}\). For any integer \(h\) it gives
\[
 \left|\,|n^{-1}\operatorname{Tr}U^h|-|n^{-1}\operatorname{Tr}{U'}^h|\,\right|
 \le 2|h|\min\{\sqrt{\chi^2(q'\Vert q)},\sqrt{\chi^2(q\Vert q')}\}.
 \tag{2}
\]
This follows using the same scalar rotation and \(|e^{iu}-e^{iv}|\le |u-v|\). In particular finite source precision controls genuine unmarked trace observables at their indicated time scale; no such precision for the unknown native curvatures is assumed.

## 2. Two ordinary boundary probability vectors determine a marked unitary

Let \(U\) be any simple \(n\)-dimensional unitary with cyclic unit vector \(v\), and
\[
 U_\phi=(I+(e^{i\phi}-1)vv^*)U,\qquad 0<\phi<2\pi,\qquad c=\cot(\phi/2),\quad s=\sin(\phi/2)>0 .
\]
Let \(p_i=|\langle v,u_i\rangle|^2\) and \(q_k=|\langle v,u'_k\rangle|^2\) be the two **ordinary** spectral weight lists of the same \(v\) at \(U,U_\phi\), ordered with \(x_k<y_k<x_{k+1}\) and \(y_n<2\pi\) when \(x_1=0\). No inverse secular derivative weights, eigenangles, phases of eigenvector overlaps, or spectral moments are given in these lists.

For fixed \(\phi\), every pair of strictly positive unit-sum vectors \(p,q\) is realized by a unique ordered angle pair \(x,y\) up to common rotation. Consequently the original cyclic marked pair \(U,v\) is determined up to unitary equivalence and common scalar phase by these data with the prescribed labels. The correspondence between \((x_2,\ldots,x_n,p)\) and \((p,q)\) is real analytic with real analytic inverse, throughout both open simplices. If \(n=1\) the lists are both \((1)\) and the two phases differ by \(\phi\); hence the statement extends trivially. This is a fixed-phase theorem: at an unknown perturbation angle the weights do not in general determine \(\phi\) (uniform data already demonstrate this). It is not asserted for zero weights or a degenerate spectrum. For the actual native simple tower it applies to any cyclic seed. For example BGS-TRACE-1115 supplies the two specific position-site seeds under that result's conditions; for the unmarked corollary the flat seed is only spectral-dependent, not a required experimentally accessible site.

**Elementary forward laws.** In an eigenbasis of \(U\), the determinant lemma gives, off its eigenvalues \(z_i\),
\[
 \frac{\det(z-U_\phi)}{\det(z-U)}
 =1-(e^{i\phi}-1)\sum_i p_i\frac{z_i}{z-z_i}.
 \tag{3}
\]
On the circle \((z+z_i)/(z-z_i)=-i\cot((t-x_i)/2)\). The equation \(\sum_i p_i\cot((t-x_i)/2)=c\) has one root in each open gap: its derivative is strictly negative and its endpoint limits are \(+\infty,-\infty\). These \(n\) distinct solutions exhaust the characteristic polynomial. No eigenvector of \(U_\phi\) is perpendicular to \(v\): if it were, the inverse perturbation would leave its eigenvector an eigenvector of \(U\) perpendicular to \(v\). Thus the actual \(q\) is strictly positive. Undoing the perturbation gives the reverse equations. In terms of
\[
 C_{ik}=\cot((y_k-x_i)/2)
\]
the forward and reverse systems are exactly
\[
 \sum_i p_i C_{ik}=c\quad(1\le k\le n),\qquad
 \sum_k q_k C_{ik}=c\quad(1\le i\le n).
 \tag{4}
\]
Also \(\sum_k(y_k-x_k)=\phi\) by determinants and strict interlacing: the positive sum is strictly below \(2\pi\).

**Variational existence and uniqueness.** For any prescribed \(p,q>0\) of sum one maximize
\[
 E(x,y)=\sum_{ik} p_i q_k\log|2\sin((y_k-x_i)/2)|
          -\frac c2\left(\sum_k q_k y_k-\sum_i p_i x_i\right)
 \tag{5}
\]
on \(0=x_1<y_1<x_2<y_2<\cdots<x_n<y_n<2\pi\). Every boundary sequence approaching the closed chamber boundary collides at least one cross pair, possibly at wraparound; positive weights then give \(E\to-\infty\) because all other logs are bounded above and the linear term is bounded. An interior maximum exists. If \(u_i,v_k\) denote real test **velocities** (the latter are not the cyclic vector), the exact Hessian is
\[
 -D^2E[(u,v),(u,v)]
  =\frac14\sum_{ik} p_i q_k\csc^2((y_k-x_i)/2)(v_k-u_i)^2 .
 \tag{6}
\]
It is positive except at a common constant velocity, by the connected complete bipartite graph. On the anchored chamber it is positive definite, hence (5) has a unique maximizer. The first-derivative equations are (4) except possibly for the anchored \(x_1\) equation, which follows since \(E\) is invariant under common translation. Varying \(p,q,\phi\) gives a real analytic maximizer by the implicit function theorem. Conversely starting with \(x,p\), construct \(U=\operatorname{diag}(e^{ix_i})\), cyclic vector of coordinates \(\sqrt{p_i}\), and apply (3). The actual \(y\) coincide by the forward root equations; the actual \(q\) coincide by uniqueness of the reverse equations **at these fixed nodes**. Indeed if \(d_k\) is the difference of two putative reverse mass lists, \(\sum d_k=0\), and the rational function \(\sum_k d_k(z+e^{iy_k})/(z-e^{iy_k})\) vanishes at all \(n\) distinct \(e^{ix_i}\), has denominator degree \(n\) and numerator degree at most \(n-1\). Hence it is zero, and each residue forces \(d_k=0\). Analyticity of the forward map follows from the strict real root equations and the formula for \(q\) below; phases of diagonal eigenvectors play no role.

## 3. Exact orthogonality identity and quantitative inversion

For distinct \(i,j\), the cotangent subtraction identity gives
\[
 C_{ik}C_{jk}+1=\cot((x_j-x_i)/2)(C_{jk}-C_{ik}).
\]
The reverse equations in (4) show \(\sum_k q_k C_{ik}C_{jk}=-1\) off diagonal. Sum this Gram matrix down column \(j\) with weights \(p_i\); by both equations in (4) the result is \(c^2\). Thus its diagonal is \((1+c^2)/p_j-1\). Interchanging the roles of the lists gives the column version. Writing \(H=C-c\mathbf1\mathbf1^T\), we have the exact centered identities
\[
 H\operatorname{diag}(q)H^T=s^{-2}(\operatorname{diag}(p)^{-1}-\mathbf1\mathbf1^T),\qquad
 H^T\operatorname{diag}(p)H=s^{-2}(\operatorname{diag}(q)^{-1}-\mathbf1\mathbf1^T).
 \tag{7}
\]
They include
\[
 q_k^{-1}=s^2\sum_i p_i\csc^2((y_k-x_i)/2),\qquad
 p_i^{-1}=s^2\sum_k q_k\csc^2((y_k-x_i)/2).
 \tag{8}
\]
Equation (7) is an exact isometry up to \(1/s\) between weighted mean-zero cotangent scores and Fisher length of a mass perturbation, not an estimate involving a smallest gap.

Write
\[
 Q_{p,q}(u,v)=\inf_b\left[\sum_i p_i(u_i-b)^2+\sum_k q_k(v_k-b)^2\right].
\]
Then \(\sum_{ik}p_iq_k(v_k-u_i)^2=\operatorname{Var}_p u+\operatorname{Var}_q v+(\bar v_q-\bar u_p)^2\), whereas \(Q\) has coefficient \(1/2\) on the last square. Formula (6) therefore gives \(-D^2 E\ge Q/4\) throughout the chamber. For **any** valid trial ordered pair in the chamber let
\[
 R^2=\sum_i p_i\left(\sum_k q_k C_{ik}-c\right)^2+
      \sum_k q_k\left(\sum_i p_i C_{ik}-c\right)^2
\]
using its own cotangents. The derivative of (5) is bounded by \(R\sqrt Q/2\) by weighted Cauchy--Schwarz after subtracting the common mean velocity (the derivative annihilates simultaneous translations). Integrating the Hessian on the segment from the exact maximizer to the trial pair in the convex lifted chamber yields the **global a posteriori bound**
\[
 \sqrt{Q_{p,q}(x-x_*,y-y_*)}\le 2R . \tag{9}
\]
Indeed the gradient vanishes at the exact pair and minus the trial derivative tested on this displacement is at least \(Q/4\). This certificate is evaluable directly from the input lists and trial nodes, even far from the inverse solution.

At fixed \(\phi\) vary the data differentiably with \(\sum_i dp_i=\sum_k dq_k=0\). Insert the old exact angles as a trial for the changed data in (9), divide by the data path increment, and pass to the limit. The two residuals are exactly first-order \(C\,dq,C^T dp\\); projecting out the constants does not change them, and (7) evaluates their squared norm without a dimension factor. Thus
\[
 \sqrt{Q_{p,q}(dx,dy)}\le\frac2s
 \sqrt{\sum_i dp_i^2/p_i+\sum_k dq_k^2/q_k}. \tag{10}
\]
More strongly, for a **finite change in the second list only** from \(q\) to \(q'\) at fixed \(p,\phi\), the exact old angles are a trial set, the column residual is identically zero, and the row residual has squared norm exactly \(s^{-2}\chi^2(q'\Vert q)\) by (7). Therefore
\[
 \sqrt{Q_{p,q'}(x'-x,y'-y)}\le (2/s)\sqrt{\chi^2(q'\Vert q)}. \tag{11}
\]
Reversing the roles gives the other divergence for the closed-angle component whose masses \(p\) are unchanged; these estimates require no relative lower bound between the two data sets. For imperfectly known inputs on **both** lists, (9) remains valid; (10) is a differential, not a claim that two arbitrary endpoints obey (11) in a single fixed metric without a weight comparison.

## 4. Intrinsic secular maxima and native scope

At the flat choice \(p_i=1/n\) and \(\phi=\pi\), \(c=0,s=1\), \(L'(t)=\frac12\sum_i\cot((t-x_i)/2)\\) and \(L''(t)=-\frac14\sum_i\csc^2((t-x_i)/2)<0\\). The unique forward roots are precisely the gap maxima; equation (8) identifies their **ordinary** reflected weights with \(q_i=n/(4K_i)\). The determinant formula (3) gives the reflected secular polynomial \(2zP'(z)/n-P(z)\\); its unit-circle roots are these maxima, not the generally interior roots of \(P'\) itself. The probability simplex conclusion follows from the global inverse (5), and (11) gives (1). For equally spaced \(x\) the positive gaps are equal, the maxima lie at their midpoints, and symmetry gives uniform \(q\). In the reverse direction, uniqueness gives the clock. Unlike the derivative-amplitude result this remains true in even dimension (rectangles with constant root derivative magnitudes do not have identical peak curvatures).

The angle field of the native characteristic polynomial supplies well-defined, exact ordered \(q\), even without a physical aperture. We do not obtain its actual values, asymptotic law, entropy divergence, or a proof/disproof of the fixed-physical microscopic statistic. In particular the dimension-free angle estimate is in ordinary radian units, so probing frequencies of order \(n\) still requires appropriately vanishing data error. The diagonal flat observer is used only to prove the unmarked representation, not identified with a coordinate seed. Standard ingredients (rank-one determinant lemma, elementary unitary Clark interlacing, log-sine second derivative, and strict concavity) carry no claim of novelty. A related earlier project result BGS-TRACE-1563/1564 uses a flat observer and the *compressed* polynomial \(P'/n\) for a different exterior energy observable.
