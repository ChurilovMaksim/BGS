# Exact pointwise Hölder exponent of the original primitive edge at nonzero coupling

**10 December 2026. A fixed-model obstruction, not a perturbative conclusion.** Write \(0<|\kappa|\le10^{-12}\), \(\tau=2\pi\kappa\), \(\lambda=3+2\sqrt2\), \(G=S\circ\Phi_g^\kappa\), with the original midpoint symbol and \(S=((3,4),(2,3))\). Let \(\Phi_\tau\) be the real [primitive-edge phase](physical_full_pair_equivalence_two_primitive_marks_20261209.md), with the expression in [the edge normalization](primitive_edge_normalization.md). In this note \(\Phi_g\) denotes the kick flow and \(\Phi_\tau\) the edge phase; they are not the same object.

Choose one original fixed point and its original horizontal Hessian entry as follows:
\[
 (p,b)=\begin{cases}
 ((0,0),-19606\pi^2/125),&\kappa>0,\\
 ((1/2,0),24306\pi^2/125),&\kappa<0 .
 \end{cases}
\]
Then the full two-dimensional pointwise exponent, in the convention \(\sup\{\beta:\ |f(x)-f(p)|=O(d(x,p)^\beta)\}\), is
\[
 \boxed{\operatorname{Hol}_p(\Phi_\tau)=\operatorname{Hol}_p(e^{i\Phi_\tau})
 =\frac{\log\lambda}{\log\Lambda}<1,\qquad
 \log\Lambda=\operatorname{arcosh}(3-2\kappa b).}                    \tag{1}
\]
Thus the primitive edge is not Lipschitz at the specified point of the **actual** fixed-strength model. For the literal positive \(\tau=10^{-80}\), \(1-\operatorname{Hol}_p(\Phi_\tau)\) is approximately \(9.88311473913\cdot10^{-79}\); rounding the multiplier to six in ordinary floating point would erase the distinction. This conclusion is different from the logarithmic Sobolev law for the edge's zero-coupling derivative. It gives no global Sobolev threshold at fixed nonzero coupling, signed trace bound, or local spectral law.

## Discounted edge and fixed multiplier

Put \(u=(1/2,-1/(2\sqrt2)),\ s=-\lambda^{-1}(1/2,1/(2\sqrt2))\). For a real displacement \(w\), put
\[
 Q_w(x)=\int_0^1 w\cdot\nabla g(\Phi_g^{b'\kappa}x)\,db' .
\]
The [relative-kick argument](primitive_edge_normalization.md) gives, with uniform convergence,
\[
 \Phi_\tau/\tau=E+L,\quad
 E(x)=\sum_{j\ge0}\lambda^{-j}Q_u(G^j x),\qquad
 L(x)=\sum_{j\ge0}\lambda^{-j}Q_s(G^{-j-1}x).                       \tag{2}
\]
By the [original fixed-point calculation](fixed_model_symmetry_theorem.md#32-fixed-points-and-topological-candidates), \(\nabla g(p)=0\), \(D^2g(p)=\operatorname{diag}(b,0)\); both the autonomous flow and \(G\) fix \(p\). Hence \(Q_u(p)=Q_s(p)=E(p)=L(p)=0\). The exact trace of \(DG(p)\) is \(6-4\kappa b>6\), and its determinant is one. This proves \(\Lambda>\lambda\) independently of a subtraction of nearly equal floating numbers. Identities (1)–(2) are insensitive to an overall convention reversing the sign of the edge phase.

## A sign-coherent unstable segment

Use local lifted coordinates \((q,p_2)\) relative to the chosen fixed point, with \(q\) horizontal. The original model estimates give \(\|\nabla g\|\le400,\ \|D^2g\|\le3000,\ \|D^3g\|\le200000\) globally (Euclidean norms). Thus
\[
 \|DG-S\|_2\le7(e^{3000|\kappa|}-1)<2.2\cdot10^{-8}=:\eta .
\]
The rising cone of slopes \(|t-1/\sqrt2|\le10^{-7}\) is strictly invariant. Indeed the bare slope map \((2+3t)/(3+4t)\) fixes \(1/\sqrt2\) and has derivative \((3+4t)^{-2}<1/25\) there and throughout the cone. Applied to \((1,t)\), the perturbation adds at most \(2\eta\) to numerator and denominator separately; since the bare denominator is greater than 5 and the bare slope is less than 1, the quotient changes by less than \(4\eta/(5-2\eta)\). This plus \(10^{-7}/25\) is less than the cone radius. On the cone the horizontal expansion of \(DG\) is between 5 and \(\lambda(1+10^{-7})\).

The positive branch of the unstable manifold through \(p\) is tangent to this cone everywhere. One may start from the local unstable manifold: the unstable eigendirection at \(p\) is strictly in the cone by the invariant projective interval and expansion, and a small initial branch lies in it. Forward iterations on the universal cover preserve the cone, retain the graph orientation and expand its horizontal length by at least five. Thus the branch contains the graph segment \(0\le q\le10^{-4}\), including all intervening points independent of the size of the original chart. Select its last point \(y\), and let \(y_j=G^{-j}y\) along the branch, with horizontal coordinates \(q_j\). Integrating the horizontal expansion between \(p\) and \(y_j\) gives
\[
  10^{-4}[\lambda(1+10^{-7})]^{-j}\le q_j\le10^{-4}5^{-j}.         \tag{3}
\]

The derivative of \(Q_u\) along this graph has the sign of \(b\) and modulus at least 600. To see it, differentiate the integrand in direction \((1,t)\). At \(p\) its untransported comparison is \(D^2g(p)[u,(1,t)]=b/2\), of magnitude greater than 700. For all points of the segment, \(|x-p|\le1.3\cdot10^{-4}\), \(|\Phi_g^{b'\kappa}x-x|\le400|\kappa|\), so the Hessian differs from its fixed-point value by less than 27. Meanwhile \(\|D\Phi_g^{b'\kappa}-I\|\le e^{3000|\kappa|}-1<3.1\cdot10^{-9}\), \(|u|<0.62, |(1,t)|<1.3\). The two errors total less than 30, well within the sign margin. This proves \(\operatorname{sgn}(b)Q_u(y_j)\ge600q_j\) for all \(j\).

## Noncancellation and equality of exponents

On the invariant leaf, \(q_j/q_{j+1}\to\Lambda\): this is the derivative of the restricted horizontal graph map at its fixed point in the true unstable eigendirection. Thus \(q_j=O(a_0^{-j})\) for some \(a_0\) strictly between \(\lambda\) and \(\Lambda\) (the bound can depend strongly on \(\kappa\)). Since \(Q_u\) is Lipschitz and vanishes at \(p\), the series \(\sum_{j\ge1}\lambda^jQ_u(y_j)\) converges absolutely. By (3) and the sign bound, **each** of its first 40000 summands has the same sign and magnitude at least
\(0.06(1+10^{-7})^{-40000}>0.03\); all remaining summands have this same sign. On the other hand \(\|E\|_\infty\le400|u|/(1-\lambda^{-1})<300\). Consequently
\[
 D=E(y)+\sum_{j\ge1}\lambda^jQ_u(y_j)\ne0
 \quad\text{(indeed } |D|>900\text{)}.                               \tag{4}
\]
This explicit sign test is needed: formal comparison of multipliers alone would also apply to special smooth coboundaries for which the coefficient cancels.

Iterating \(E-\lambda^{-1}E\circ G=Q_u\) gives exactly
\(\lambda^n E(y_n)=E(y)+\sum_{j=1}^n\lambda^jQ_u(y_j)\to D\).
Since \(Q_s\) is Lipschitz and vanishes at \(p\), all distances in the expression for \(L(y_n)\) are bounded by \(C5^{-j-1}q_n\) at inner iterate \(j+1\) by the same graph estimate. Hence \(L(y_n)=O(q_n)\), and \(\lambda^n L(y_n)\to0\). In particular
\(\lambda^n\Phi_\tau(y_n)/\tau\to D\). The logarithmic distance rate is \(\lim_n n^{-1}\log d(y_n,p)=-\log\Lambda\) by the successive ratio and bounded cone slope. This gives the upper bound on the exponent in (1).

Conversely, in the fixed norm given by the eigenbasis of \(DG(p)\), both \(DG(p)\) and its inverse have norm \(\Lambda\). For each \(\Lambda_+>\Lambda\) there is a small convex neighborhood of \(p\) in lifts on which both \(G,G^{-1}\) have Lipschitz bound \(\Lambda_+\). For \(d=d(x,p)\) in this norm and a smaller fixed radius \(r\), the iterates through \(n=\lfloor\log(r/d)/\log\Lambda_+\rfloor\) stay in the local chart and move at most \(d\Lambda_+^j\) away in either direction. Sum the Lipschitz forcings in (2) to this time and bound the remaining uniform tail by \(C\lambda^{-n}\); the late-end shift by one is absorbed by starting its tail one index earlier. Since \(\Lambda_+>\lambda\), the result is \(O_r(d^{\log\lambda/\log\Lambda_+})\). Equivalence of norms and \(\Lambda_+\downarrow\Lambda\) prove the matching lower bound in the supremum convention. At \(p\), continuity and \(\Phi_\tau(p)=0\) make \(|e^{i\Phi_\tau(x)}-1|\) comparable to \(|\Phi_\tau(x)|\). No uniform bound *at* the endpoint Hölder index is required.

**Context and boundary.** Competition between base expansion and decay in an invariant graph is classical; compare [Hadjiloucas, Nicol and Walkden, *Regularity of invariant graphs over hyperbolic systems* (2002)](https://www.cambridge.org/core/journals/ergodic-theory-and-dynamical-systems/article/abs/regularity-of-invariant-graphs-over-hyperbolic-systems/97ABCEC6B51661E832EE4B58333A7A42). The calculation here is the explicit noncancellation of the original two-ended phase, its true fixed points, and the resulting exponent at the specified coupling; no priority is asserted for the general mechanism. A single nonsmooth point gives no lower bound for an averaged second moment. To attack a **fixed-nonzero-coupling** global critical Fourier or signed trace law, one would still need quantitative control on the density and correlations of such defects or a direct estimate of the signed Heisenberg-time quantum returns. Replacing the pointwise result by the zero-coupling Green–Kubo coefficient does not supply that input.

## Propagation: the upper exponent obstruction holds on a dense set

In fact at every \(x\in W^s_G(p)\) and for every \(\beta>\alpha=\log\lambda/\log\Lambda\), neither \(\Phi_\tau\) nor its unit complex exponential satisfies a pointwise \(\beta\)-Hölder bound at \(x\). Thus no nonempty open set admits such a uniform bound. This does **not** make the dense stable manifold have positive area.

Here are details avoiding a differentiable-holonomy assumption. Let \(a_n=G^n x\to p\); in its unstable graph, pick \(z_n\) at horizontal displacement exactly \(10^{-4}\) in the positive direction from \(a_n\), and set \(x_n=G^{-n}z_n\). These graphs exist uniformly and converge locally to the graph at \(p\) by continuity of the Anosov unstable plaques. If a smaller uniform plaque chart is used, first pull back a fixed number of steps near \(p\), use the local plaques there, and expand by at least five per iterate as in the graph construction above. Thus \(z_n\to y\). Let \(I_{n,k}\) be the backward image under \(G^{-k}\) of the unstable segment from \(a_n\) to \(z_n\), with horizontal span \(h_{n,k}\) in lifts. Its base endpoint is \(G^{n-k}x\), \(0\le k\le n\). Globally \(h_{n,k}\le10^{-4}5^{-k}\) and length is at most \(1.3h_{n,k}\), by the cone bound. Lifts do not affect these short segment lengths.

For each \(\Lambda'\) strictly between \(\lambda\) and \(\Lambda\), continuity of \(DG\) and the true unstable direction gives horizontal expansion greater than \(\Lambda'\) on unstable tangents in a fixed neighborhood of \(p\). For some \(K_0,k_0\), whenever \(n-k\ge K_0\) and \(k\ge k_0\), the base endpoint lies inside a smaller neighborhood and the entire segment lies in the preceding one. Hence \(h_{n,k}\le h_{n,k-1}/\Lambda'\) at these steps: integrate the forward expansion on \(I_{n,k}\). At the at most \(k_0+K_0+2\) exceptional steps use the global factor five. For all \(n,k\),
\[
   h_{n,k}\le C_{x,\kappa,\Lambda'}(\Lambda')^{-k}.                  \tag{5}
\]
No uniform-in-coupling bound on this constant is claimed.

Iterate the early-edge difference:
\[
 \lambda^n(E(x_n)-E(x))=E(z_n)-E(a_n)
    +\sum_{k=1}^n\lambda^k[Q_u(G^{-k}z_n)-Q_u(G^{n-k}x)] .
\]
For fixed \(k\) the summand tends to \(\lambda^k Q_u(y_k)\); (5) and the Lipschitz bound for \(Q_u\) dominate all summands by a constant times \((\lambda/\Lambda')^k\). Therefore the right side tends to the **same nonzero** \(D\) in (4). The late edge is Lipschitz on each short unstable segment, uniformly in its base, because \(G^{-j-1}\) reduces its horizontal span by \(5^{-j-1}\) under each term of (2). Thus \(\lambda^n|L(x_n)-L(x)|\to0\). Since \(d(x_n,x)\le C(\Lambda')^{-n}\), choosing \(\Lambda'\) with \((\Lambda')^\beta>\lambda\) excludes a \(\beta\)-Hölder bound. The exponential has the identical local obstruction by continuity of the real phase. Finally the original structural conjugacy carries the dense stable line of the linear cat through \(p\) to \(W^s_G(p)\); its irrational slope proves density. Equality of *pointwise* exponents has only been established at the named fixed point, not at every point of the dense stable manifold.

**The original coherent two-mark average.** The principal symbol of the symmetric pair of opposite insertions is \(\cos\Phi_\tau\), not \(e^{i\Phi_\tau}\). At the chosen fixed point, \(1-\cos\Phi_\tau\asymp |\Phi_\tau|^2\), so its point-*difference* exponent in the stated convention is exactly \(2\alpha\), not \(\alpha\). In the stated regime \(2\alpha>1\) (for instance \(6<\operatorname{tr}DG(p)<7\) forces \(\Lambda<7<\lambda^2\)), so its derivative at that point is zero. Nevertheless \(\{x:\sin\Phi_\tau(x)\ne0\}\) is open dense: if its complement had interior, continuity would make \(\Phi_\tau\) locally constant on an open ball, contrary to the dense obstruction just proved. On its intersection with the dense stable manifold, the map \(t\mapsto\cos t\) is locally bi-Lipschitz in the range of the phase. Thus the original averaged symbol also admits no local \(\beta\)-Hölder bound on any nonempty open set for any \(\beta>\alpha\), in particular no local Lipschitz bound. A smooth scalar test of the phase with nonvanishing derivative at the point's phase value has the same implication there.


**Baire-category qualification.** For any one of the three continuous functions
\(f=\Phi_\tau,e^{i\Phi_\tau},\cos\Phi_\tau\), fix \(\beta>\alpha\).
For integers \(j,k\ge1\), let \(A_{jk}\) be the points \(x\) such that
\(|f(y)-f(x)|\le j d(x,y)^\beta\) whenever \(d(x,y)<1/k\).
Each \(A_{jk}\) is closed: pass to the limit at any \(y\) satisfying
the strict distance inequality. If it had interior, its restriction to a
ball of diameter smaller than \(1/k\) would give a uniform Hölder bound,
which has just been excluded. Thus the set of pointwise \(\beta\)-Hölder
points is meagre. Intersecting the residual complements for a countable
sequence \(\beta\downarrow\alpha\), the point-difference exponent is at
most \(\alpha\) on a residual subset of the torus. This assertion is
topological, not an assertion about area.
