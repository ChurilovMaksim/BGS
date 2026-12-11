# An explicit analytic kick with simultaneous independence of primitive actions

**BGS-TRACE-491 (scoped).**

11 December 2026. **A different, exactly specified one-parameter family;
not the prescribed fixed BGS symbol.** This note first establishes a
classical action theorem. Its companion applies it to quantized
odd-dimensional trace statistics in the dimension-first order of limits.

Let \(L=\left(\begin{smallmatrix}3&-4\\-2&3\end{smallmatrix}\right)\), let
\(\theta=2^{1/5}>0\), and set
\[
 b(q,p)=\exp\{\cos(2\pi q)+\theta\sin(2\pi q)
              +\theta^2\cos(2\pi p)+\theta^3\sin(2\pi p)\}.
                                                               \tag{1}
\]
For \(t\in(-10^{-100},10^{-100})=:I\), use the analytic symplectic map
\(F_t=\Phi_{-t/(2\pi)}^b\circ L\), with Hamiltonian vector field
\(X_b=(b_p,-b_q)\). Label its primitive geometric orbits by continuation
from the bare cat. On the natural integral prequantum circle bundle let
\(I_P(t)\in\mathbb R/\mathbb Z\) denote the one-turn action at a primitive
geometric orbit \(P\).

**Theorem.** Outside a single countable exceptional subset of \(I\),
for every nonzero finitely supported integer family \((n_P)\),
\[
                     \sum_P n_P I_P(t)\ne0\bmod1.                 \tag{2}
\]
Thus any choice of real action lifts, together with 1, is rationally
independent. In every nonempty open rational subinterval of \(I\) there is
also a *computably specified individual real* \(t\) satisfying (2).
No assertion is made for a predetermined decimal parameter or for the
different original kick, which possesses protected action coincidences.

## 1. An injective exponent on all rational torus points

Let \(K=\mathbb Q^{\rm ab}\), the maximal abelian extension inside \(\mathbb C\).
It contains all roots of unity and \(i\). It does not contain \(\theta\):
\(X^5-2\) is Eisenstein at 2 and \(\mathbb Q(\theta)\) is real and not
normal, whereas each finite subfield of the abelian extension \(K/\mathbb Q\)
is Galois. Since \(K\) contains \(\zeta_5\), \(K(\theta)\) is the
splitting field of \(X^5-2\) over \(K\). Its Galois group embeds into the
fifth roots of unity via \(\sigma\mapsto\sigma(\theta)/\theta\); it is
nontrivial and so has order 5. In particular \(1,\theta,\theta^2,\theta^3\)
are independent over \(K\).

At rational torus points all four sine and cosine coordinates in (1)
lie in \(K\). Distinct points have different four-tuples, hence different
exponents by that independence. These exponents are real algebraic. The
[Lindemann–Weierstrass theorem (independent formal proof)](https://isa-afp.org/entries/Hermite_Lindemann.html)
implies that \(b(x)\) for any finite list of *distinct rational torus points*
are linearly independent over \(\overline{\mathbb Q}\). This concerns
algebraic-linear, not algebraic multiplicative, independence. Bare
periodic points are rational because \(L^m-I\) is nonsingular integral.
Distinct primitive geometric orbits have disjoint point supports.
Consequently their sums \(\sum_{x\in P} b(x)\), taken one turn each, are
also linearly independent over \(\overline{\mathbb Q}\).

## 2. Analytic family and orbit action

The small number defining \(I\) is not optimized. On the tube of half-width
\(0.02\), each sine or cosine in (1) is bounded by \(e^{2\pi\cdot.02}<1.14\)
and \(1+\theta+\theta^2+\theta^3<5.4\), so \(|b|<500\). On the
tube of half-width \(0.01\), Cauchy with radius \(0.009\) gives
\(\|X_b\|_\infty<10^5\) and its real first derivatives are \(<10^8\)
(using smaller nested Cauchy radii for the second derivatives, or the
explicit derivatives of (1)). The displacement \(F_t-L\) on the tube
\(0.001\) is \(<10^{-94}\): \(L\) maps that tube into \(0.007\), and
Picard on the remaining tube gives displacement \(<10^5|t|/(2\pi)\).
Together with Cauchy on a smaller tube (or the explicit ODE variational
equations) this leaves the positive expanding/contracting cones invariant
and unstable expansion at least 5 in the linear eigen-coordinates. Both
multipliers along every periodic orbit are positive. See
[the quantitative cone and cyclic Hessian proof, §§1–3](../spectral_research/proofs/research_continuation_2026_10_20/classical_trace_and_pair_diagonal.md);
the bounds here are strictly smaller than its stated neighborhood thresholds.

For precision about labeling, the lift of the one-step map is globally
twist, since \(\partial_p(F_t)_1\) stays near \(-4\). It has a real
analytic generating action \(A_t(Q,q)=A_0(Q,q)+G_t(Q,q)\),
\(A_0=-(3Q^2-2Qq+3q^2)/8\), on the endpoint cover. The bounded periodic
correction comes from Hamiltonian characteristics, with all its first
two derivatives arbitrarily small at this pin (apply the preceding
strip and inverse estimates to the one-step map). Equivalently,
\(A_Q=P,\ A_q=-p\) and these derivatives are a small perturbation of
their bare linear functions. For a winding vector \((a,c)\in\mathbb Z^2\),
\(q_m=q_0+a\), the cyclic lifted action is
\(\sum_{j=0}^{m-1} A_t(q_{j+1},q_j)-c q_0\). Its bare Hessian is
\(-(6I-R-R^{-1})/4\) for the cyclic shift \(R\); the spectrum is in
\([-2,-1]\) including \(m=1,2\). The sum of one-step Hessian perturbations
has uniformly small row norm independent of \(m\). Hence for every \(t\in I\)
there is exactly one critical point for each winding: strict concavity and
coercivity give existence/uniqueness, since the nonquadratic corrections are
bounded. The critical system interchanges the momenta at successive edges.
The winding classes are \(\mathbb Z^2/(L^m-I)\mathbb Z^2\), as changing the
initial lift adds \((L^m-I)v\). This gives all fixed points exactly once,
and each varies real analytically on \(I\) by nondegeneracy and the implicit
function theorem. Cyclic re-markings and least periods are preserved (local
continuation of each unique point and its iterates, then connectedness).

In coordinates with circle variable \(s\bmod1\), identify
\[
 (q,p,s)\sim(q+a,p+c,s+cq),\qquad (a,c)\in\mathbb Z^2 .
\]
This is a genuine deck action because the composition discrepancy is integral;
\(ds-p\,dq\) descends. For \(L(q,p)=(Q,P)\), its lift adds
\[
 B_L(q,p)=(PQ-pq)/2=-3q^2+8qp-6p^2 .
\]
Indeed \(d B_L=P\,dQ-p\,dq\), and
\(B_L(v+n)-B_L(v)=(Ln)_p Q-n_p q+B_L(n)\) with \(B_L(n)\) integral.
For the negative Hamiltonian kick with time coordinate \(t\), lift the
orbit by \(s'=p q'+b/(2\pi)\); this preserves the same connection form
and commutes with the deck transformations. Thus the closed fibre
rotation in one turn is \(I_P\), independent of starting mark and of
lift. A return traversing \(P\) exactly \(r\) times produces exactly
\(r I_P\bmod1\), with no independence assumption on repetitions.

As a critical value, \(I_P(t)\) admits real analytic lifts on the interval.
The stationary equations cancel the variations of the periodic endpoints;
the remaining derivative is the sum of the time derivatives of the
one-step generating function at fixed endpoints. Hamilton–Jacobi gives
\(\partial_t A_t=b(Q,\partial_Q A_t)/(2\pi)\). Therefore
\[
 I'_P(0)={1\over2\pi}\sum_{x\in P(0)} b(x),\qquad
 |I'_P(t)|\le {|P|\,\|b\|_\infty\over2\pi}.                       \tag{3}
\]
This is the derivative with the **same scalar time** in every kick, not
an orbit-dependent variation. For any nonzero finite integer vector,
the derivative of its lifted action combination is nonzero at zero by
§1. The real analytic function \(e(\sum_P n_P I_P(t))-1\),
\(e(u)=\exp(2\pi i u)\), is not identically zero; its real zero set
on \(I\) is discrete. Countably many finite vectors complete the proof
of (2).

## 3. A constructive, rather than unidentified, fixed parameter

For clarity define an algorithm, not a practical low-cost search. Start
inside the requested open interval with its middle closed rational third.
Choose canonical computable enumerations of bare primitive orbits
(by length and the lexicographically least rational starting point), of
nonzero finitely supported integer vectors \(n^{(j)}\), and of rational
numbers (by denominator then numerator within the evolving bounded interval).
These lists are computable: solve \((L^m-I)x\in\mathbb Z^2\) by its integer
adjugate or Smith normal form, then split the finite rational points into
cycles and quotient their rotations.

At a rational \(t\), the fixed-orbit action phase is computable to
arbitrary certified precision. One implementation integrates the explicit
analytic vector field by interval Picard steps on the above tubes and
solves the one-step endpoint twist by contraction or interval bisection.
For the finite \(m\) critical system, the inverse bare Hessian has
\(\ell^\infty\)-norm at most 1 (strict row diagonal dominance, including
\(m=1,2\)); the map obtained by applying that inverse to the gradient of
the periodic correction is a contraction with ratio \(<1/2\) on the
entire real lift. Thus the exact bare solution and iterated interval
evaluations compute the critical point with a geometric remainder.
Alternatively subdivision of bounded rational boxes with interval Newton
certifies the unique simple root. Lift along the integrated orbit and
subtract \(c q_0\) to evaluate its phase. All input elementary exponential,
trigonometric and algebraic numbers are computable; the preceding estimates
give a stopping bound at each fixed desired precision.

At stage \(j\) dovetail, in order of total indices then lexicographically,
all rational centers \(r\) strictly inside the current interval and all
precisions. Stop at the first certified strict lower bound
\(\left|e(\sum n^{(j)}_P I_P(r))-1\right|>2^{-k}\) (include \(k\)
in the dovetail, and choose the actual certified integer \(k\)).
The search halts: the analytic zero set is discrete, and some such
rational center exists. By (3) the phase derivative has modulus at most
\(500\sum |n^{(j)}_P|\,|P|=:L_j\). Take the next closed interval centered
at \(r\), with dyadic radius chosen as the largest power of 2 no greater
than \(2^{-j-2}\), half the distance to the prior endpoints, and
\(2^{-k-2}/(1+L_j)\). Every point of the new interval misses this resonance.
The nested rational intervals shrink at a prescribed rate. Their unique point
is computable and misses *every* resonance. No complexity, Diophantine
exponent, or numerical reachability of large degrees is claimed.

**Attribution and boundary.** The new ingredient here is the explicit
cyclotomic-separating exponent and its use for all primitive actions at
once, not Lindemann–Weierstrass, analytic continuation of hyperbolic
orbits, or the generic isolation of zeros. In particular the project's
[protected-orbit coincidences](../spectral_research/proofs/research_round13_2026_10_21/orbit_correlations/protected_actions_and_one_step_trace.md)
exclude transplanting (2) to its prescribed symbol. Parameter choice is
not dimension averaging over changing maps: after one good \(t\) is fixed,
it remains fixed in all dimensions in the separate quantum statement.

## 4. An analytic arc actually passing through the project's literal kick

The same result can be made arbitrarily close to the prescribed physical
map, without asserting it for that map. Let \(g\) be its true ordinary
symbol (including the momentum half shift) and \(\tau=10^{-80}\). On
\(s\in(-1/16,17/16)\) define the ordinary Weyl symbol, including coupling,
\[
              B_s=s^2\tau g+s(1-s)\,10^{-100} b .                  \tag{4}
\]
Use \(F_s=\Phi^{B_s}_{-1/(2\pi)}L\) and its ordinary Weyl quantization.
At \(s=0\) these are exactly bare, and at \(s=1\) exactly the prescribed
native fixed-coupling objects. Throughout this interval \(s^2<1.13\)
and \(|s(1-s)|<1\). On the \(.01\)-tube the
[native ordinary symbol estimates](../spectral_research/proofs/research_continuation_2026_10_20/classical_trace_and_pair_diagonal.md)
are \(\|X_g\|_\infty<300\), \(\|DX_g\|_\infty<20000\).
Together with §2 they give displacement on the \(.001\) tube
\[
 \|F_s-L\|_\infty
 \le (1.13\cdot300\cdot10^{-80}+10^5\cdot10^{-100})/(2\pi)
 <10^{-78}.
\]
The real derivative distortion remains \(<10^{-70}\), so all the
fixed-point continuation and classical trace bounds persist on this
single connected interval. The parameter derivative of the cyclic action
now integrates \((\partial_s B_s)/(2\pi)\) along the unit artificial time
in each kick. At zero this is precisely \(10^{-100}\sum_{x\in P} b(x)/(2\pi)\).
It is again nonzero for every nonzero finite integer combination of
primitive orbits. Moreover \(2\pi|I'_P(s)|\le |P|\sup_s\|\partial_s B_s\|_\infty
<500 |P|\), adequate for §3. Hence (2), and the subsequent quantum
consequences, hold off one countable subset of this entire arc.
All approximations mentioned here are in analytic *symbol* norm (or the
classical analytic topology); this is not uniform quantum operator norm
in \(N\) when the kick is multiplied by \(N\). The protected physical
coincidences make \(s=1\) an explicitly exceptional point on (4), not
a case covered by action independence. Choosing rational subintervals
tending to 1 from either side gives arbitrarily close computably specified
comparison maps.
