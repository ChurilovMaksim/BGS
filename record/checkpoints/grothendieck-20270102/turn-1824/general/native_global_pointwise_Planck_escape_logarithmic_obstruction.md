# Actual logarithmic obstruction to a global pointwise positive Planck escape drift

**Native scope and precise limitation.** Let \(F\) be the actual smooth area-preserving Anosov map of the fixed BGS model, with the verified topological conjugacy \(K S K^{-1}=F\) (or the inverse orientation), \(S=\begin{pmatrix}3&4\\2&3\end{pmatrix}\), and a fixed positive Hölder exponent \(\beta>0\) of \(K\). Consider the genuine compact doubled classical phase space \(\mathbb T^2\times\mathbb T^2\), with dynamics \(F\times F\). Let \(a_N(x,y)\ge0\) be a positive Planck relative mark which is at least a fixed \(a_*>0\) on a nonempty fixed scaled plateau: for some base point \(x_*\), some nonzero relative vector \(v_*\in\mathbb R^2\), and fixed small \(\eta>0\), it has this lower bound whenever
\[
  \operatorname{dist}(x,x_*)<\eta,\qquad
  |\sqrt N (y-x)_{\rm lift}-v_*|<\eta ,
\tag{1}
\]
where the lift is the unique small relative lift. This includes any fixed nonnegative smooth nonidentity Planck aperture \(\chi(\sqrt N J^{-1}(y-x))^2\) having positive interior plateau, with the actual Weyl convention's fixed invertible rotation \(J\). It also includes a midpoint-dependent mark with a positive joint plateau, by continuity and the \(O(N^{-1/2})\) endpoint-midpoint difference.

Then **every global single-valued real classical drift inequality**
\[
 b_N(Fx,Fy)-b_N(x,y)\ \ge\ c\,a_N(x,y)-\epsilon_N
       \qquad\text{for all }(x,y)\in\mathbb T^2\times\mathbb T^2
\tag{2}
\]
with \(c>0\) fixed necessarily satisfies
\[
 \boxed{\quad \epsilon_N\ge c'/\log N\quad}
\tag{3}
\]
for all sufficiently large \(N\), with a positive constant depending on the fixed map and plateau. There is no boundedness, smoothness or semiclassical construction assumption on \(b_N\) beyond it being finite and single-valued on the phase-space pairs (so its increments telescope on periodic cycles). The same obstruction holds for a fixed positive integer iterate \(F^j\times F^j\) in (2). In particular a global pointwise classical positive escape drift cannot have an \(O(N^{-1})\) uniform negative error on the actual compact doubled phase space. Local unwrapped cotangent escape tensors can have nonnegative drift, but such a global extension through the high-modulus relative wrap is obstructed at logarithmic order.

This is an actual pointwise classical obstruction, **not** a counterexample to a quantum positive-commutator estimate exploiting interference, a phase-weighted trace estimate, or the desired native \(O(N^{-1})\) centered Planck spectral mass. No scalar BGS value is inferred.

## 1. Exact even-period bare root mesh

Let \(\lambda=3+2\sqrt2>1\). For \(m=2t\), the bare periodic group \(G_m=\{z:(S^m-I)z\in\mathbb Z^2\}\) in the torus has lift lattice \((S^{2t}-I)^{-1}\mathbb Z^2\). Since \(S^t\in SL(2,\mathbb Z)\) permutes the integer lattice bijectively and all powers commute,
\[
 (S^{2t}-I)^{-1}\mathbb Z^2
     =(S^{2t}-I)^{-1}S^t\mathbb Z^2
     =(S^t-S^{-t})^{-1}\mathbb Z^2 .
\tag{4}
\]
In the fixed real eigenbasis, \(S^t-S^{-t}\) has diagonal eigenvalues \(\lambda^t-\lambda^{-t}\) and \(-(\lambda^t-\lambda^{-t})\). The basis conditioning is fixed; therefore
\[
 \|(S^t-S^{-t})^{-1}\|_{op}\le C\lambda^{-t}.
\]
For every lifted point \(z\in\mathbb R^2\), round \((S^t-S^{-t})z\) coordinatewise to the nearest integer vector \(n\). The point \((S^t-S^{-t})^{-1}n\) is a bare period-\(2t\) label by (4), with Euclidean distance at most \(C\lambda^{-t}\) from \(z\). Thus the bare periodic root net has mesh \(O(\lambda^{-t})\), uniformly everywhere on the torus. This uses actual algebraic hyperbolic eigenvalues and the exact integer lattice, not a random root density assertion.

The true conjugacy sends these bare labels bijectively to the actual period-\(2t\) fixed-point set (orientation reversal leaves the fixed set unchanged), and Hölder continuity gives actual physical mesh \(O(\lambda^{-\beta t})\). The structural conjugacy and its Hölder regularity are the already authenticated hyperbolicity inputs of the literal frozen map; no differentiability of \(K\) is asserted.

## 2. A true periodic pair intersects any prescribed Planck plateau in logarithmic time

Choose any fixed \(\delta>0\) and \(t_N=\lceil(1/(2\beta)+\delta)\log_\lambda N\rceil\), \(m_N=2t_N=O(\log N)\). Then the actual fixed set of \(F^{m_N}\) is an \(o(N^{-1/2})\)-net by §1. Choose two targets \(x_*\) and \(x_*+v_*/\sqrt N\) (in one small coordinate lift). There exist true roots \(x_N,y_N\in\mathrm{Fix}F^{m_N}\) respectively within \(o(N^{-1/2})\) of the targets.

They are distinct for all large \(N\) because \(v_*\ne0\); their scaled relative coordinate tends to \(v_*\) and their first base point tends to \(x_*\). Thus \(a_N(x_N,y_N)\ge a_*\) by (1). The actual doubled orbit through \((x_N,y_N)\) closes after \(m_N\) iterates (its geometric period may be a divisor, which only helps). All other mark values on this finite orbit are nonnegative by assumption. Summing (2) along the exact length-\(m_N\) doubled periodic orbit telescopes its left side to zero and gives
\[
 0\ge c\sum_{d=0}^{m_N-1}a_N(F^d x_N,F^d y_N)-m_N\epsilon_N
    \ge c a_*-m_N\epsilon_N.
\]
Hence \(\epsilon_N\ge c a_*/m_N\ge c'/\log N\), proving (3). For any fixed power \(F^j\), the same pair is periodic under the powered doubled map after at most \(m_N\) steps, so the exact telescope again works; no assumption on minimal periods or full-cycle equidistribution is needed.

## 3. Meaning for the quantum Planck Fejér frontier

A local hyperbolic cotangent escape symbol can increase with every unwrapped iterate, because its expanding cotangent component flows to infinity and its contracting component to zero. A global compact doubled-space symbol cannot retain such pointwise positive drift with a negative reset budget below logarithmic order: the actual near-Planck periodic pair constructed above forces the reset. This is stronger than merely noting that a radial escape range has logarithmically many scales; it identifies a real short periodic orbit obstruction on the literal classical dynamics for every chosen nonzero Planck plateau.

Consequently any successful passage to the quantum \(T\asymp N\) compressed Fejér estimate must use something beyond a global pointwise classical drift inequality, e.g. cancellation or quantum localization constraints that remove the exceptional paired cycles, or a phase-weighted estimate specifically on the actual quantum stationary vector rather than an unrestricted operator-order lower bound derived from a uniform classical symbol. The proof does not imply that these classical cycles support quantum eigenoperators with comparable mass, and their positive Gibbs measure can be very small. No negative statement about the desired signed scalar limit follows.
