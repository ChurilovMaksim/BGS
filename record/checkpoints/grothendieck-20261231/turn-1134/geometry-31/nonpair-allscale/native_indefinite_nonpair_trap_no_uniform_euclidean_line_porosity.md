# The actual indefinitely nonpair-trapped zero directional set has no uniform Euclidean line porosity at small scales

**Decisive scoped obstruction to upgrading SHA5f386256 by compactness alone.** Its exact no-affine-line result for the indefinitely full-pair-avoiding trapped set is correct and compatible with the following actual counterexample to **uniform all-scale Euclidean line porosity**. At the explicit four fixed nonpair centers with distinct actual multipliers, one exact trapped curve of four physical leaf parameters approaches a straight slow-branch segment with error o(r) relative to its physical length r. This works in both signed physical affine directions, at all sufficiently small scales; every point of the approximating curve remains a uniformly nonpair-trapped actual classical quadruple for all signed clocks. It is not a quantum counterexample: at the same fixed centers a direct local Fourier strip estimate is available below (the limiting bad lines are not orthogonal). No uniform BGS gap or failure is inferred.

## 1. Four distinct fixed points and exact individual power scales

Use the literal explicit fixed points p_i of TRACE1095/1264/1268, whose structural representatives are the four distinct 2-torsion corners, with exact signed sum zero in the two-plus/two-minus mixed grouping. Their actual expanding multipliers μ_i>1 are all distinct, the same in either direction by symplecticity (in the canonical moving stable normalization). Order them so the slowest index s has uniquely smallest μ_s. Fix either direction G=F or F^-1, with expanding bare λ, and use the exact physical affine leaf chart of SHA08c34eac. Write b_i(t)=b_{p_i}(t) for its continuous strictly monotone structural expanding-coordinate increment, lifted on the bare line. Since p_i fixed, exact covariance reads b_i(μ_i t)=λ b_i(t) wherever both small parameters lie in the local chart. Fix a positive radius R_0 whose μ_i enlargements stay in that chart. For every sufficiently small t≠0, choose the first integer n with μ_i^n |t|≥R_0. Then μ_i^n |t|∈[R_0,μ_i R_0] and b_i(t)=λ^-n b_i(μ_i^n t). The macro value's absolute magnitude is bounded above and strictly away from zero by continuity and strict monotonicity on the fixed positive/negative intervals. Thus uniformly for all small t, with constants depending on the fixed map and i,
\[
        c |t|^{q_i}\le |b_i(t)|\le C |t|^{q_i},
        \qquad q_i=\log\lambda/\log\mu_i.\tag{1}
\]
All exponents are near one, and q_s>q_i for every i≠s. No power asymptotic with a constant coefficient, differentiability of b, or smoothness of structural conjugacy is assumed; (1) allows arbitrary log-periodic oscillations within the fixed multiplicative bounds. Inverse estimates follow from strict monotonicity and the lower bound.

## 2. A curve in indefinite nonpair trapping approaching a whole straight segment

For each small r>0 and t∈[-1,1], put z=b_s(rt), then define a physical leaf-product point by parameters
\[
        u_s(t)=rt,\qquad u_i(t)=b_i^{-1}(z)\quad(i\ne s).\tag{2}
\]
All parameters lie in the fixed chart for r small. Its structural representatives are p_i^str+z e, with the **same** real expanding increment z for every one of the four endpoints. Therefore the exact structural signed total remains zero, since two signs are positive and two negative and the fixed corners have zero signed total. Moreover for every integer clock j the structural pair differences are exactly p_i^str−p_k^str: the common increment becomes λ^j z e, and the corner representatives are fixed under the bare L (or its inverse). These differences are uniformly nonzero on the torus, independent of j and t. Uniform continuity of the structural conjugacy implies a fixed lower bound on all actual physical pair distances, independent of j and t: if physical points were within δ_0, their structural torus images would be closer than the positive minimal distance of the four corners, contradiction. Thus (2) lies in the actual K_δ of SHA5f386256 for a fixed sufficiently small δ>0, in fact avoiding every single physical pair at every signed clock. No long-time propagation approximation enters.

From (1), uniformly |t|≤1 and i≠s,
\[
 |u_i(t)|\le C |z|^{1/q_i}\le C r^{q_s/q_i}=o(r).\tag{3}
\]
Consequently every point on the exact affine segment {(u_s=rt,u_i=0 for i≠s): |t|≤1} of length 2r has distance ≤C r^{min_{i≠s}q_s/q_i}=o(r) from K_δ. For any proposed fixed relative line-hole radius ν>0 and all sufficiently small r, an ambient ball of radius νr centered ANYWHERE on that segment intersects K_δ. Thus uniform Euclidean line porosity of this indefinite nonpair trap is false at arbitrarily small scales. The same proof in either direction uses the same fixed quadruple and multipliers; hence both physical affine normal-coordinate directions have this obstruction. In particular removing all true pair neighborhoods at all future dates is not enough for Cohen line porosity, and no finite-horizon strengthening of that macro compactness theorem can provide it: our approximating points meet even every infinite-horizon constraint exactly. This is stronger than the previously identified homoclinic near-paired counterchart. It does not contradict exact absence of nonconstant affine segments in K_δ; the curve (2) need not itself contain any exact straight interval. It instead shows a tangent-scale collapse to a line caused by **different physical scaling powers of distinct branches**, even in the completely nonpair-trapped set. The obstruction holds arbitrarily slowly at the literal tiny coupling but asymptotically (q_s/q_i−1 is a fixed positive number).

## 3. Positive local scalar FUP at these same nonporous fixed branches

This also clarifies why the counterexample is not a quantum uncertainty failure: the slow-branch line direction in (2) is the same in both signed coordinates, not an orthogonal pair of cancellation planes. In fact at this particular fixed quadruple a direct local scalar-band Fourier estimate follows just from the unique *fastest* index f, for which q_f=min_i q_i and q_2=min_{i≠f}q_i>q_f. Work in the true physical local canonical affine product coordinates, with the conjugate-leg momentum signs reflected as in SHA20da61a4. Take profile position and momentum boxes |u_i|≤R_N, |ξ_i|≤R_N for all i, where R_N=N^{-1/2+η} and η>0 is a sufficiently small fixed number. Suppose the corresponding scalar directional structural band has width δ_N=N^-11/20. On the position band X_N in the box,
\[
 |b_f(u_f)|\le \delta_N+\sum_{i\ne f}|b_i(u_i)|\le \delta_N+C R_N^{q_2}.
\]
The same bound holds in the reverse scalar band Y_N for b_f^-(η_f ξ_f) with the actual physical conjugation sign η_f (absolute value makes it immaterial). Hence both restrictions lie in fixed-coordinate strips
\[
 |u_f|≤ I_N,\quad |\xi_f|≤I_N,\qquad I_N=C(\delta_N+R_N^{q_2})^{1/q_f}.\tag{4}
\]
Choose η so q_2(1/2−η)>q_f/2. This is possible by strict fixed multiplier separation. Also 11/20>q_f/2 because all q_i are near one (use even crude μ>5 ⇒ q<1.10). Thus I_N=O(N^{-1/2-c}) for some fixed c>0. The ordinary semiclassical Fourier operator with h=(2πN)^−1 between a one-coordinate position strip and momentum strip has norm ≤ its one-dimensional HS bound 2I_N/(2π h)^1/2, by tensoring identity in the other Fourier variables and restricting to those strips. Therefore for the actual scalar affine bands in these local boxes,
\[
       ||1_{X_N}\mathcal F_h^{-1}1_{Y_N}||≤C N^{-c}.\tag{5}
\]
No fixed finite Hermite profile condition, independence of spectators, line porosity, or derivative of structural h enters this local Fourier estimate. The key is an **absolute** small-coordinate restriction independent of the spectator values, not a conditional fibre strip whose center varies arbitrarily. This proves an actual local scalar FUP on arbitrary L² vectors under the stated local box localization near this fixed quadruple, despite the precise no-line-porosity counterexample above. It is not a global estimate for moving centers or a reduction of the full physical squeezed frame near-mode to these local Fourier support restrictions. At generic moving centers q_i cannot be assigned fixed scale exponents; an analogous range domination at the relevant physical scales would be a sufficient local condition, but must be proved, not inferred just from terminal multiplier ratios.
