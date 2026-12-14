# Contact order for common zero-position lifts (BGS-TRACE-737)

**14 December 2026. Scoped analytic proof.** Consider the positive-clock comparison in [the anchored overlap](physical_native_anchored_short_overlap.md) with \(k=s\ge2\) and no path modulations. Both endpoints have coordinate \(x\). The same image word and internal Poisson correction are used in both actions: equivalently, restrict the free lifted action, including its linear Poisson terms, to the constrained subspace. This adds the linear coefficients within each identified class and retains any endpoint term. All displacements are zero. We require that the **unconstrained internal** stationary positions at \(x=0\) are identically zero. Impose at least one additional nontrivial equality beyond the tied endpoints; other coincidences are allowed. Let \(F_{\rm gap}(x)\) denote the constrained convex critical value minus the free convex value. The convex action is the negative of the sum of the generating phases, with the corresponding linear terms.

**Classification.** At the zero chain there are four possible free stationary words: constant image \(0\), constant image \(2\), alternating images \(1,3\) or \(3,1\). If all extra identifications are interior mirror pairs \(i\sim s-i\), the contact order is four for the two constant words and also for the alternating words of even length. In all other cases (in particular, alternating words of odd length with any extra relation) the order is two. All leading coefficients are strictly positive in the convex-gap convention and are at least \(t^2\exp(-Cs)\) for \(t=\tau/(2\pi)\). Thus no higher-order contact occurs in this class. Tied endpoints alone, without any further relation, do not give a nonzero gap.

## 1. Which words and which jets?

At \(q=Q=0\) with one-step image \(a\in\{0,1,2,3\}\), the pointwise fixed line of the kick gives incoming momentum \(3a/4\) and outgoing momentum \(a/4\). The interior Poisson correction is integral iff \(3a_{i+1}\equiv a_i\pmod4\), precisely the four words stated. One must impose the *free* stationarity condition here, not just stationarity on the constrained quotient. The contact is at zero even if each absolute diagonal derivative is nonintegral: the two derivatives agree, and the difference has zero derivative.

Use the [ordinary midpoint symbol](physical_native_weyl_column_morse.md), §Q1a, with \(\exp(i\alpha)=(-3+4i)/5\), and the [exact one-step Hamilton–Jacobi equation](../spectral_research/proofs/research_continuation_2026_10_20/exact_amplitude.md), (2). Write \(t=\tau/(2\pi)\). The relevant symbol at output momentum \(v=a/4\) has expansion
\[
 g(Q,v+P)=g_0+A_aQ^2+B Q^3+D_a Q^2P+O((|Q|+|P|)^4),
\]
where
\[
 A_a=(-78.4+.04\cos(2\pi v-\alpha))\pi^2,\quad
 B=3.92\pi^3,\quad D_a=-.08\pi^3\sin(2\pi v-\alpha).
\]
Indeed \(r(Q)=196\pi^2Q^2+O(Q^4)\), \(r(Q+1/2)=4\pi^2 Q^2+O(Q^4)\), and the fixed-line jet has no constant or linear momentum dependence at \(Q=0\). Thus the four \(A_a/\pi^2\) in order \(a=0,1,2,3\) are -78.424, -78.368, -78.376, -78.432, and \(D_a/\pi^3\) are .064,.048,-.064,-.048.

In \(F_t(Q,q+a)\) the linear term in the output is \(vQ\) and the homogeneous degree-two term is exactly \(F_{0,2}+t A_a Q^2\). Therefore the exact degree-three term from \(\partial_t F=g(Q,F_Q)\) is
\[
 b_a Q^3+c_a Q^2 q,\qquad
 b_a=t(B-3D_a/4)+D_a A_a t^2,\quad c_a=D_a t/4.
\]
The linear shifts and a constant have no impact on the Hessian or third derivatives; this is a jet identity at the fixed literal t, not an asymptotic in t.

## 2. First variation and quadratic cases

Let \(J_i\) be the free tangent for the common endpoint \(x\). Then \(J_0=J_s=1\) and
\[
 J_{i-1}+J_{i+1}=\gamma_i J_i,\qquad
 \gamma_i=4d_i=6-8t A_{a_i}\in(6,7).
\]
Extend the period-two sequence \(\gamma\) to all integers, including for constant words. Put \(\chi=\sqrt{\gamma_{\rm even}\gamma_{\rm odd}}\), choose \(\rho\in(0,1/5)\) with \(\rho+1/\rho=\chi\), and set \(L_i=\sqrt{\gamma_i}J_i\). Then \(L_{i-1}+L_{i+1}=\chi L_i\). Hence
\[
 J_i=\frac{\sqrt{\gamma_0}U_i+\sqrt{\gamma_s}V_i}{\sqrt{\gamma_i}},
\quad U_i=\frac{\rho^i-\rho^{2s-i}}{1-\rho^{2s}},\quad V_i=U_{s-i}.
\]
In particular \(U_i+V_i=(\rho^i+\rho^{s-i})/(1+\rho^s)\). For \(s\ge2\) and \(h_i=\min(i,s-i)\) this gives \(.8\rho^{h_i}\le J_i\le2.2\rho^{h_i}\). As \(1/7<\rho<1/5\), positions of distinct depths cannot have equal tangents, and their tangent gap is at least \(\exp(-Cs)\).

For a constant word or for even \(s\) the tangent is reflection symmetric. In an alternating odd word put \(R=\sqrt{\gamma_s/\gamma_0}\), so \(|R-1/R|\ge c t\) by the distinct image coefficients. For \(i<s/2\),
\[
 J_i-J_{s-i}=\begin{cases}(R-R^{-1})V_i&i\ \text{even},\\
 (R^{-1}-R)U_i&i\ \text{odd}.\end{cases}
\]
For interior pairs the corresponding kernel is positive and at least \(\exp(-Cs)\). These formulas preclude all additional tangent equalities in that case. Whenever an imposed constraint is violated by the free tangent, the constrained minimizer's tangent differs from it in Euclidean norm by at least the mismatch divided by \(\sqrt 2\). By stationarity and strict positive definiteness of the internal Hessian the resulting critical-value gap has order exactly two, with the claimed lower bound. If the free tangent is admissible, strict convexity gives identical constrained and free first variations.

## 3. Second variation and quartic cases

Write \(K_i\) for the free second derivative at zero, with \(K_0=K_s=0\), and \(K_A\) for the constrained second derivative. Differentiating the internal stationarity equations twice gives the right-hand side
\[
 6 b_{a_i} J_i^2 + 4 c_{a_i} J_i J_{i-1}+2 c_{a_{i+1}}J_{i+1}^2
\]
under the internal tridiagonal Hessian \(H\) with diagonal \(d_i\) and off-diagonal \(-1/4\). In all remaining cases \(\gamma_i,b_{a_i},c_{a_i}\) are invariant under \(i\mapsto s-i\) at internal dates; the next-index coefficient at the reflected date also agrees with \(c_{a_{i+1}}\). Subtracting the reflected equations for \(i<s/2\) gives
\[
 2(2c_{a_i}-\gamma_i c_{a_{i+1}})J_i(J_{i-1}-J_{i+1}).
\]
The Hessian restricted to the differences \(K_i-K_{s-i}\) is the positive tridiagonal M-matrix with the same entries except for a last diagonal \(d_i+1/4\) when \(s\) is odd. For constant words the sources have a common strictly nonzero sign because \(2-\gamma_i<0\) and \(J\) strictly decreases on the first half, with exponential quantitative bounds. The diagonal of the inverse is bounded below by the inverse of the diagonal by the Neumann expansion. Each reflected second derivative difference is thus at least \(t\exp(-Cs)\) in magnitude.

In an alternating even word, \(c_{a_{i+1}}=-c_{a_i}\), with fixed nonzero magnitude. The half-source \(S_i\) is now alternating in sign. To rule out cancellation, use the formula above with \(\gamma_s=\gamma_0\):
\[
 J_i(J_{i-1}-J_{i+1})
 = \frac{\gamma_0(\rho^{-1}-\rho)}{\chi(1+\rho^s)^2}
       (\rho^{2i}-\rho^{2s-2i}).
\]
Consequently \(|S_i/S_1|\le(9/8)25^{-(i-1)}\) for \(i\ge2\), and \(|S_1|\ge c t\). In any fixed row of the inverse half-Hessian \(G\), the recurrence in the column index gives
\[
 0<G_{k,i}\le\gamma_{i-1}G_{k,i-1}\le7G_{k,i-1}\quad (i\ge2).
\]
Indeed subtract the nonnegative previous-column and Kronecker terms, with a zero column at the missing boundary. The combined magnitude of the \(i\ge2\) terms is therefore at most \((9/8)(7/25)/(1-7/25)=7/16\) of the first term. The first-column entry \(G_{k,1}\) is at least \(\exp(-Cs)\) by the left-to-right path term. Every reflected second derivative difference is again nonzero with the same exponential lower bound.

For any nonempty set of imposed interior mirror pairs, \(K_A\) has identical entries on each such pair, so the constrained and free critical paths first differ at their second derivatives. Taylor expansion in the **internal variables at the free critical point** yields
\[
  F_{\rm gap}(x)=\frac{x^4}{8}(K_A-K)^T H(K_A-K)+O(x^5),
\]
with coefficient at least \(t^2\exp(-Cs)\). This also explains why degree-four action jets are not needed to compute the gap.

## 4. Independent exact coefficient at s=5

Take the physical rank-three motif \(\{0,5\},\{1,4\},\{2,3\}\). For either constant image write \(g=\gamma\), \(D_-=g^2-g-1\), \(D_+=g^2+g-1\), \(c=c_a\). Then \(J_1=(g-1)/D_-\), \(J_2=1/D_-\). The antisymmetric block is \(T/4\), and the source difference vector is \(w\), where
\[
 T=\begin{pmatrix}g&-1\\-1&g+1\end{pmatrix},
 \qquad w=-\frac{2c(g-2)^2}{D_-^2}\binom{g^2-1}{1}.
\]
Constraining both mirror pairs projects \(K\) onto its symmetric part in the \(H\) metric, since \(H\) commutes with reflection. The vector of reflected differences is \(4T^{-1}w\). The quartic coefficient is therefore \(w^T T^{-1}w/4\). Evaluating the quadratic form gives the closed coefficient
\[
 c^2\frac{(g-2)^4[(g+1)(g^2-1)^2+2(g^2-1)+g]}{D_-^4 D_+}.
\]
For the two literal images the independent rational replay `replay_native_quartic_alias_rational.py` bounds \(\pi\) by the alternating arctangent series and Machin's identity, then uses monotone numerator and denominator bounds separately. In either case \(10^{186}\) times this coefficient lies strictly between 47611283990766221853106 and 47611283990766221853107. In particular the coefficient is approximately \(4.76112839907662\cdot10^{-164}\). This is a certified finite jet value. It excludes a uniform quadratic curvature margin on every branch, not cancellation between different branches in the full signed trace.

## 5. Exact finite interval check and boundaries

The separate `replay_native_zero_lift_contact_order_exact.py` uses only integers with directed rounding on a scale 10^232. It encloses pi by 180-term alternating Machin sums, constructs the jets from the literal trigonometric coefficients, and independently solves both full tridiagonal systems by interval elimination. For every length 3 through 64 and each of the four stationary zero-position sequences, it tests all nontrivial date pair relations. Python -OO passed 248 words, 178,808 non-reflection slope gaps, 992 quadratic reflected gaps, 2,976 quartic reflected second-derivative gaps, and both s=5 constant-image coefficient brackets. Enclosure of zero for symmetric first variations is a consistency check; their exact equality was proved by reflection above, not inferred from a floating-point tolerance.

Scope is the constant **position** zero orbit of a common free-and-constrained lift. Its momentum can alternate. The classification does not treat arbitrary image pairs, opposite-sign aliases arising at unrelated critical points, or all physical branches, and it does not sum or bound the long-time signed trace.
