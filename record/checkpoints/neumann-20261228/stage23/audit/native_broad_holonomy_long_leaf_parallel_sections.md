# Actual whole-bundle long-leaf parallel sections from a near-extremal broad holonomy comparison

Use the literal native odd tower (N=41^n), the actual dual Bloch bundle (E_b) over (b\in\mathbb T^2), its exact fractional Weyl transports (T_x:E_b\to E_{b+x}), and its actual stable/unstable homoclinic holonomies in TRACE1253 §§1–2,6. All real increments are unwrapped. The fixed dual linear map (B) has expanding eigenvalue (lambda=3+2\sqrt2); choose real eigenvectors (v_s,v_u) of fixed bounded lengths and with nonzero first coordinates. Their slopes are quadratic irrationals of bounded continued-fraction type. Write (S_t(b):E_b\to E_{b+tv_s}) and (U_t(b):E_b\to E_{b+tv_u}) for the actual one-sided stable and unstable holonomies along these real lines. These are the convergent native relative products of TRACE1253, not flows on an abstract comparison space. For each integer winding (l), define unique real (s_l,u_l) by (l=s_lv_s-u_lv_u), so (S_{s_l}(0)^*U_{u_l}(0)=W_l(0)).

The notation (mathscr R) means any fixed balanced tensor representation of the physical unitary fibre maps, with its ordinary Euclidean/Hilbert–Schmidt metric, including the adjoint representations on matrices of fixed tensor degree. It removes scalar chart phases exactly. Write (H_b=\mathscr R(E_b)) and suppress (mathscr R) on maps when the fibre is clear. All constants for this fixed degree are independent of dimension and of vectors or ranks below.

**Theorem.** Let (R\to\infty), (Q_R=[-R,R]^2\cap\mathbb Z^2), and take two arbitrary unit vectors (X,Y\in H_0). Suppose
[
 {1\over |Q_R|}\sum_{l\in Q_R}\|\mathscr R(W_l(0))X-Y\|^2\le\epsilon .                 \tag{1}
]
Choose (L=c_B R), where (c_B>0) is a fixed sufficiently small constant (for large (R)), and (0<\delta<\delta_B) satisfying (log(2+L)/(L\delta)=o(1)). There is a section (Z(b)\in H_b) over the **entire** torus, with (|Z(b)|\le1) and
[
 \int_{\mathbb T^2}(1-\|Z(b)\|^2)\,db\le C(\epsilon+\delta^2),                         \tag{2}
]
such that for every (0<T\le L/2),
[
 \begin{split}
 \sup_{|t|\le T}\big(&\|Z(b+tv_s)-\mathscr R(S_t(b))Z(b)\|_{L^2(db)}
      +\|Z(b+tv_u)-\mathscr R(U_t(b))Z(b)\|_{L^2(db)}\big)\
 &\le C\left(\sqrt\epsilon+\delta+{T\over L}
       +{\log(2+L)\over L\delta}
       +T\delta[1+\log(2/\delta)]\right).                                              \tag{3}
 \end{split}
]
Indeed (Z) can be taken continuous before any rounding. In particular it is an almost-parallel section under every **real** leaf displacement in the specified entire interval, not just at a single chosen homoclinic center or for bounded-length paths. For a common family (R\asymp N^K, K>1), put (\kappa=(K-1)/10, \delta=N^{-(K-\kappa)},\ T=N^{K-2\kappa}). Equations (2)–(3) then have errors (C(\epsilon+\delta^2)) and (C(\sqrt\epsilon+N^{-\kappa}\log(2+N))) respectively. This includes the actual near-critical box (K=1+10^{-62}) of the native one-copy frame and polynomial-rank small-set expansion: the interval of parallelism has genuinely supermacroscopic length (T/N\to\infty).

If (X=P/\sqrt d,Y=P'/\sqrt d) for any two rank-(d) projections on a fixed tensor power of (E_0), the section can be chosen to be an actual normalized rank-(d) projection (Z_d(b)=P_b/\sqrt d) at **every** (b), measurable and satisfying (3) with the same bound up to the fixed constant. There is no factor (d) or (N) in the error. If instead (|\alpha_l|\le1), (s=\|\mathbb E_l\alpha_l\mathscr R(W_l(0))X\|>0), and (Y) is the normalized output, there is an actual ray (Q_b) in (H_b) for every (b) satisfying (3) in the Hilbert–Schmidt norm of the **rank-one ray projections**, with (epsilon=4(1-s)). The rays can be taken in any common invariant subbundle containing the respective inputs, e.g. the balanced Haar complement. Thus the conclusion also applies to the actual high-rank balanced near-unit singular inputs with arbitrary per-winding phases; it does not simply reproduce a low-rank source test.

## 1. Uniform line occupation at resolution nearly (R^{-1})

For (0<\delta<1/4) let (k_\delta(x)=\delta^{-2}1_{[-\delta/2,\delta/2]^2}(x)) with the square projected to the torus. Values on boundary sets of measure zero do not matter. If (v=(v_1,v_2)) is either eigenvector, (alpha=v_2/v_1) is quadratic irrational. For every real interval (J) of length (h\ge0), every (b), and every such (delta),
[
 \left|\int_J k_\delta(b-sv)\,ds-h\right|
       \le C_B\delta^{-1}\log(2+h).                                                     \tag{4}
]
This is a **relative** mesh occupation estimate on a one-dimensional irrational line, not just weak equidistribution tested against a fixed smooth function.

Here is the finite discrepancy used. For the denominators (q_j) of the convergents of an irrational with bounded partial quotients, any block of (q_j) successive iterates of its rotation has interval count equal to (q_j) times the interval length plus a bounded error, uniformly in the initial point and interval. Indeed over this block compare to the permuted equally spaced grid from its convergent numerator/denominator: each displacement is at most (q_j|\alpha-p_j/q_j|<1/q_{j+1}\le1/q_j). Only a bounded number of grid points lie within that distance of the two interval endpoints. Greedily decompose any integer block of (n) successive iterates into blocks of convergent lengths, using the largest denominator not exceeding the remaining length. The number of uses of any length (q_j) is bounded by the fixed partial-quotient ceiling plus one, and the number of lengths is (O(\log(2+n))) by the Fibonacci lower bound. This proves an absolute interval-discrepancy bound (C_B\log(2+n)) for every starting index and rotation shift. The literal slopes (\pm\sqrt2) (or the reciprocal/interchanged coordinate convention) have bounded partial quotients directly by their periodic continued fractions. No unproved uniform Diophantine estimate is needed.

For (4), set (t=v_1s) and allow either sign of (v_1). Decompose (t=b_1+j+w), (|w|\le\delta/2, j\in\mathbb Z), ignoring the impossible remaining first-coordinate interval. For each fixed (w) the admissible (j)'s inside the lifted interval are consecutive and have number (|v_1|h+O(1)). The second-coordinate test is an interval of length (\delta) for (alpha j\bmod1), after the arbitrary shift (alpha(b_1+w)-b_2). Its count is (|v_1|h\delta+O(\log(2+h))), uniformly even near either end of the real interval. Integrate (w) over length (\delta) and multiply by (delta^{-2}/|v_1|). This proves (4), including intervals of length less than one.

In what follows take (I=[-L,L]). For (i=s,u) define (z_i(a)=av_i\bmod1) and
[
 d_i(b)=(2L)^{-1}\int_I k_\delta(b-z_i(a))\,da,
 \qquad p_i(a\mid b)={k_\delta(b-z_i(a))\over 2L d_i(b)} .
]
By (4), uniformly in (b),
[
 d_i(b)=1+O(q),\qquad q={\log(2+L)\over L\delta}.                                    \tag{5}
]
For large (R) these are strictly positive. Conditional on (b), (p_s,p_u) are independent probability densities on the real line intervals, not a purported independent choice of two integer windings.

## 2. Coupled line crossings with the actual changing fibres

If (p_s(a\mid b)p_u(c\mid b)>0), both endpoints (z_s(a),z_u(c)) lie in the same (delta)-box at (b). There is a unique (l\in\mathbb Z^2) with (|av_s-cv_u-l|_\infty\le\delta) (except negligible boundary conventions). The exact transverse linear solve gives (|a-s_l|+|c-u_l|\le C_B\delta), and (l\in Q_R) by the choice of (L) with fixed margin. For each fixed (l) the set of such ((a,c)) has planar area at most (C_B\delta^2), by the nonzero determinant of the (2\times2) map ((a,c)\mapsto av_s-cv_u). For any such pair the set of (b)'s jointly accepted by both kernels has Haar area at most (\delta^2).

Define unit vectors in the **common** fibre (H_b)
[
 \begin{split}
 A_s(a,b)&=\mathscr R(T_{b-z_s(a)})\mathscr R(S_a(0))Y,\\
 A_u(c,b)&=\mathscr R(T_{b-z_u(c)})\mathscr R(U_c(0))X.
 \end{split}                                                                         \tag{6}
]
Each displayed difference in the subscript of (T) is its unique short real torus representative. Let (b_l=z_s(s_l)=z_u(u_l)). Actual same-leaf composition permits comparison of (S_a(0)) with (S_{s_l}(0)) through the short stable interval at (b_l); the corresponding unstable comparison is at the **same** (b_l). The exact geometric tails of TRACE1253 give, for a short leaf displacement (d), comparison of its holonomy with (T_d) in operator norm (\le C|d|), in either orientation, uniformly in native (N,b). One simply sums (C\tau |B^{\pm j}d|) along its contracting direction, using the actual fibre comparison (3) of TRACE1253. This also applies to the fixed tensor action. After the short correction, the product of the local fractional Weyls to (b) equals the single (T_{b-b_l}) up to a scalar; in the balanced representation the scalar is **exactly** removed. The short displacements all lie in a common real neighbourhood of (b_l), irrespective of whether the globally displayed torus coordinates wrap. Thus (6) is intrinsic, and
[
 \|A_s(a,b)-A_u(c,b)\|^2\le C r_l+C\delta^2,qquad
 r_l=\|\mathscr R(W_l(0))X-Y\|^2.                                                    \tag{7}
]
In particular no comparison of two length-(O(R)) holonomies at nearby transverse bases has been made.

Define the two conditional means (Z_s(b)=\int p_s A_s\), (Z_u(b)=\int p_u A_u). Equations (5)–(7) and the two separate area bounds give
[
 \begin{split}
 I_0&=\int db\iint p_s(a\mid b)p_u(c\mid b)
                           \|A_s(a,b)-A_u(c,b)\|^2 da\,dc\\
 &\le {C\over L^2\delta^4}\sum_{l\in Q_R}(r_l+\delta^2)\,
                                     \delta^2\delta^2
 \le C(\epsilon+\delta^2).                                                         \tag{8}
 \end{split}
]
The two powers of area cancel both normalized kernel densities; no inverse power of (delta) multiplies the residual. In a complex Hilbert fibre the conditional variance identity for independent unit vectors reads exactly
[
 E_{p_s p_u}\|A_s-A_u\|^2
   =(1-\|Z_s\|^2)+(1-\|Z_u\|^2)+\|Z_s-Z_u\|^2.                                    \tag{9}
]
Set (Z=(Z_s+Z_u)/2). Its norm is at most one; (8)–(9) give (2) and
[
 \|Z-Z_i\|_{L^2}\le C(\sqrt\epsilon+\delta),
 \quad \int db\,E_{p_i}\|A_i-Z\|^2\le C(\epsilon+\delta^2)\qquad(i=s,u).             \tag{10}
]
The conditional means are continuous sections: in a fixed local chart use dominated convergence in each bounded integration interval; for each (b) the line meets each box boundary only in a Lebesgue-null subset of the parameter, since both components of the eigenvectors are nonzero. The local fractional matrices are continuous on the support. The strictly positive denominator is continuous by the same argument. Their definitions agree intrinsically across chart changes as above.

## 3. Uniform true mixed base modulus for the needed long transport

We prove the following separately from the smoothed section. For (H_t=S_t) along (v=v_s), or (H_t=U_t) along (v=v_u), the actual native one-sided map of real length (|t|), and a short real transverse base offset (x), in the balanced representation,
[
 \|\mathscr R(H_t(b+x)T_x)-\mathscr R(T_x H_t(b))\|_{\rm op}
   \le C|t|\,|x|[1+\log(2/|x|)] .                                                     \tag{11}
]
The first (T_x) goes from (b) to (b+x); the second from (b+tv) to (b+x+tv). Both use the same short real offset. At (x=0) the difference is zero. Only (|x|\le C_B\delta) will be needed. Constants are uniform for all real t and all fibres. For long t this is an inequality, capped by the trivial norm two if useful.

Use unwrapped real charts (T_y:E_0\to E_y). The normalized one-step native unitary is
[
 A(y)=T_{-By}V_yT_y=K_y\mu_L
]
by TRACE1253 §1. The finite Fourier coefficients of the translated kick have first and second derivatives in (y) bounded by (C/N,C/N^2). Exact Duhamel for (e^{iN\tau A_h(y)}) gives (|D A(y)|\le C\tau) and (|D^2 A(y)|\le C(\tau^2+\tau/N)), uniformly on **all** real lifts. For inverse time the corresponding chart unitary is (A(B^{-1}y)^*), with the same type of uniform bounds. Fix the contracting orientation (C=B) or (C=B^{-1}) and its chart unitary (A_\pm). Put (d=tv), so (|C^j d|\le C_B |t|\lambda^{-j}). If (P_j(y)) is the exact chronological chart product over j dates, the finite normalized relative holonomy (P_j(y+d)^*P_j(y)) is built by right-appending
[
 E_j(y,d)=P_j(y)^*G_j(y,d)P_j(y),\qquad
 G_j(y,d)=A_\pm(C^j(y+d))^*A_\pm(C^j y).
]
The equality follows by expanding the two chronological products with their newly **left** prepended one-step factor. In operator norm (|G_j-I|\le C\tau |t|\lambda^{-j}). For (H(a,b)=A_\pm(a+b)^*A_\pm(a)), (D_aH(a,0)=0), and its mixed derivative is bounded by (C(\tau^2+\tau/N)) from the two displayed Duhamel bounds. Integrating in both variables, and using (|C^j x|\le C_B\lambda^j |x|), gives (|G_j(y+x,d)-G_j(y,d)|\le C(\tau^2+\tau/N)|t||x|). Unit products give (|P_j(y+x)-P_j(y)|\le C\tau\lambda^j|x|). In comparing the two conjugations of (G_j), first subtract the identity; their conjugator cost is therefore at most (C\tau^2|t||x|), not a bare growing (C\tau\lambda^j|x|). Consequently the difference of the two appended unitary factors is at most (C|t||x|), each date. Compare the products through (J=\lceil\log(1/|x|)/\log\lambda\rceil) (if needed take (J\ge0)); the residual geometric tails have total size (C|t|\lambda^{-J}\le C|t||x|). This proves (11) in the relative matrices. On restoring the actual inter-fibre maps, the fractional Weyl products giving its two sides have identical net real displacement and differ from this comparison only by scalar Weyl products. Such scalars vanish in (mathscr R). This handles torus deck changes as well as local lifts. The comparison of representations costs at most their fixed tensor degree by unitary telescope. This proves (11).

## 4. Translating the conditional line mean

Consider the stable line; the unstable calculation is identical with the inverse orientation. In (Z_s(b+tv_s)) substitute (a'=a+t). The accepted kernel is the same (k_\delta(b-z_s(a))), and the real parameter interval now has endpoints shifted by (-t). Put (x=b-z_s(a)) on its short real lift. Actual composition gives (S_{a+t}(0)=S_t(z_s(a)) S_a(0)) for every signed real (t,a). Thus the fibre vectors of the changed integral differ from (\mathscr R(S_t(b))A_s(a,b)) by at most (C |t|\delta[1+\log(2/\delta)]), by (11) applied to this length-(|t|) segment and short base displacement x (not applied to the original length-(|a|) line). This is also the bound on their normalized average over the common parameter interval.

There are at most two unmatched endpoint intervals of length at most (|t|), in (I\triangle(I-t)), for (|t|\le L/2). By (4) their total normalized occupation, with divisor (2L), is at most (C(|t|/L+q)), uniformly in (b), even for an arbitrary real shift of the interval. The corresponding change of the normalizing denominators is bounded by the same amount, and both denominators are bounded below by (1/2) by (5); all vectors have norm one. Combining the common interval comparison and this endpoint/normalization error proves pointwise
[
 \|Z_s(b+tv_s)-\mathscr R(S_t(b))Z_s(b)\|
       \le C\bigl(|t|/L+q+|t|\delta[1+\log(2/\delta)]\bigr).                       \tag{12}
]
Now use (10) at both base arguments and unitarity, with Haar-invariance under any real translation, to replace both (Z_s)'s by (Z) in (L^2). The identical unstable estimate proves (3). The stated polynomial choices give (q=O(N^{-\kappa}\log(2+N))), (T/L=O(N^{-2\kappa})), (T\delta=N^{-\kappa}). Every rate is asymptotic; the native coupling and small exponents imply no numerically moderate threshold.

For instance, for **every** integer (k) with (|s_k|,|u_k|\le T), the two true transports have the same terminal fibre (b+b_k). Applying (3) separately to these two real displacements yields
[
 \sup_k \|(\mathscr R(W_k(b))-I)Z(b)\|_{L^2(db)}
     \le C\bigl(\sqrt\epsilon+N^{-\kappa}\log(2+N)\bigr).                          \tag{13}
]
This consequence uses one and the same section at every base and every such winding. It has not selected an input independently for each base or each local test.

## 5. Projection and projective-input versions without rank loss

For normalized rank-(d) projections, (Z_s,Z_u,Z) are convex combinations of genuinely transported positive normalized rank-(d) projections. Thus (0\le \sqrt d Z\le I) and (operatorname{Tr}(\sqrt d Z)=d) pointwise. Write (a_j=\sqrt d\,\lambda_j(Z)\in[0,1]) in decreasing order. Since (sum a_j=d), the vector a itself is feasible in the variational maximization of (sum a_jw_j) over (0\le w_j\le1,sum w_j=d). This maximum is (sum_{j\le d}a_j) by moving mass to the largest coefficients. If (P_b) is a top-(d) spectral projection (choosing ties measurably in local charts), then
[
 \|Z(b)-P_b/\sqrt d\|_{\rm HS}^2
      =1+{\sum_j a_j^2\over d}-{2\sum_{j\le d}a_j\over d}
      \le1-\|Z(b)\|_{\rm HS}^2.                                                   \tag{14}
]
This estimate has no ambient dimension or rank loss. A measurable selection follows, for example, by choosing a finite Borel chart partition of the torus and an ordered orthonormal basis per piece, using projections of these basis vectors and Gram–Schmidt on any tied eigenspace. Since only its metric estimate is used, no continuity through a tie is asserted. Equations (2), (10), (14) also give (L^2(db;p_i)) squared mean distance (O(\epsilon+\delta^2)) from the rounded section to either set of transported original profiles in (6). Applying the triangle inequality and Haar translation invariance in (3) or (13) gives the same bounds for the rounded projection section.

For a general near-singular input X and the normalized actual output Y, let (c_l=\langle Y,\mathscr R(W_l(0))X\rangle) with the convention linear in the second variable. Then (s\le E|c_l|\). In the adjoint representation on (operatorname{End}(H_b)), the rank-one ray projections (widehat X=|X\rangle\langle X|, widehat Y=|Y\rangle\langle Y|) obey
[
 E_l\|\operatorname{Ad}_{\mathscr R(W_l)}\widehat X-\widehat Y\|_{\rm HS}^2
      =2E_l(1-|c_l|^2)\le4(1-s).
]
It is again a fixed balanced tensor construction and its transported maps are unitary. Apply the result and (14) with (d=1) to get the claimed true ray-valued section. If a common invariant subbundle contains the original rays then every positive average is supported there; the top eigenvector may be chosen there, including tied choices. Equation (10) after rounding is a genuine mean-square proximity to the original one-sided transported rays. The one-body marginal or operator-Schmidt properties of X,Y that are invariant under these collective product transports therefore carry to the corresponding rounded profiles at most bases up to their stated mean error, not by normalizing an arbitrary high-rank error in a small eigenspace.

**Boundary of the result.** It is a dimension-free global geometric reduction of the entire high-rank near-extremal **broad holonomy** residual to actual long stable/unstable almost-parallel sections at the literal native coupling. The independent pairs averaged in (8) are continuous line parameters conditioned on one common torus point; no independence of multiple quantum returns, Haar law, or decay of correlations in the high-rank quantum sector is claimed. In particular (13) by itself does not classify sections in the balanced pairing algebra or prove a uniform full balanced spectral gap; neither an actual pin estimate nor the fixed-physical canonical BGS/Sine2 value follows without a new rigidity/cancellation estimate on the surviving sections. The exact native input is TRACE1253 §§1–2,6; the near-critical box and previous polynomial-rank small-set expansion supply applications of (1), not logical inputs to this geometric theorem.
