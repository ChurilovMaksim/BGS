# The exact exponential rate of positive Gabor path variation in each native periodic tube

**BGS-TRACE-572 (scoped).**

## 1. Statement

Use the **original** fixed-kick odd-dimensional unitary of the [native Gabor shadow theorem](physical_native_gabor_shadow_variation_20261211.md), not a phase-averaged matrix. Its physical map is \(F=\Phi_g^{-10^{-80}/(2\pi)}\circ L\), \(L=((3,-4),(-2,3))\), and \(h=(2\pi N)^{-1}\). We use exactly that normalized discrete tight frame, the time-origin-retaining complex path contributions \(H\), the good macrosteps of lengths \(s_j\in[r,2r-1]\), times \(t_j\), and the unique labeled periodic point \(p\) shadowing a retained cyclic path. Write \(p_j=F^{t_j}p\), \(J_m=J_m^u(p)>1\), \(k=\#\{j\}\), \(B_j=DF^{s_j}(p_j)\), and
\[
 A_p=\sum_{\mathbf z\to p}|H(\mathbf z)|,\qquad b_p=\sum_{\mathbf z\to p}H(\mathbf z),\qquad
 C(B)=\frac2{c_B}=\sqrt{2\big(\sigma(B)+\sigma(B)^{-1}\big)},
\]
where \(\sigma(B)\ge1\) is the Euclidean largest singular value of the two-dimensional symplectic matrix. Fix the stride first, then take \(N\to\infty\), uniformly for all odd N, all \(aN\le m\le bN\), and **every** shadow. Both log-radius and fixed-positive-constant times \(\sqrt{\log N/N}\) are allowed for the geometric variation assertion:
\[
 \sup_{m,p}\;\frac1k\left|\log\frac{A_p J_m}{\prod_j C(B_j)}\right|\longrightarrow0.                    \tag{1}
\]
This is a logarithmic equivalence per observation, not a relative \(1+o(1)\) formula for the entire product. In full-coherence statements below use the original log-radius to obtain a superalgebraic bad-profile error. In particular with \(o(1)\) uniform at each fixed stride,
\[
                    A_p\ge(\sqrt2\,e^{-o(1)})^k J_m^{-1/2}.          \tag{2}
\]
The square-root-two gain is uniform in p; it is not an entropy conjecture. The additional factor from squeezing is retained in (1).

**Consequences for interference.** For even \(m\) the total absolute microscopic variation with **least period exactly** \(m/2\) satisfies
\[
 \sum_{\operatorname{per}(p)=m/2} A_p\ \ge c\,(\sqrt2\,e^{-o(1)})^k.      \tag{3}
\]
For any fixed stride this grows exponentially in \(m\), even though the completed signed double-repeat contribution is superalgebraically small. Arbitrary norm-one microscopic complex reweighting can attain the left side, so signed double-repeat elimination cannot be strengthened to arbitrary positive path variation at these strides.

There is also a within-orbit conclusion for *all* clocks, not only double repetitions. Give labeled periodic points the probability \(\omega_m(p)=J_m^u(p)^{-1}/\sum_qJ_m^u(q)^{-1}\). For each \(0<s<\log\sqrt{2}\),
\[
 \omega_m\big\{p:\ |b_p|>e^{-s k}A_p\big\}
 \ \le C\exp\{-[\log2-2s-o(1)]k\}.                                \tag{4}
\]
Thus internal coherent cancellation is exponentially strong for almost every periodic shadow under this specified intensity. No such relative estimate is asserted for each exceptional shadow. Change of fiducial or stride may change the variation. Nothing here determines coherent summation across all primitive shadows, the unmodified form factor, or the Sine₂ process.

## 2. Reverse cubature: surjectivity and rounding

The cited theorem proves its individual upper bound by disjoint grid cubes, the injective defect change of variables, and the one-link Gaussian envelope. Before bounding \(C(B_j)\) by a multiple of unstable expansion, the very same upper integral gives
\[
             A_p\le c^{-1}e^{o(k)}J_m^{-1}\prod_j C(B_j).             \tag{5}
\]
Indeed its Jacobian lower bound is \(c J_m(1-o(1))^k\); the one-step Gaussian integral in \(N\,dv\) is \(C(B_j)(1+o(1))\). All errors are uniform in p for fixed r. The constant \(c^{-1}\) has zero cost in (1) since \(k\to\infty\).

We prove a matching lower bound. Let \(R_N=\sqrt{\log\log N}\) for sufficiently large N. Prescribe arbitrary independent *real* two-dimensional defects \(|v_j|\le R_N\sqrt h\) in fixed physical axes. There is a p-based periodic sequence obeying \(y_{j+1}=\widetilde F^{s_j}(y_j)+v_j\) in the appropriate local lifts, with \(\max_j|y_j-p_j|\le C R_N\sqrt h\). Here and below writing an orbit in local lifts includes its fixed integer relabelings. For a direct proof insert forcing only at the last native step of each macrostep. Around an exact lifted orbit the one-time corrections obey
\[
 u_{i+1}-Lu_i=f(p_i+u_i)-f(p_i)+e_i,\qquad u_m=u_0,\qquad F(x)=Lx+f(x)\pmod{\mathbb Z^2}.
\]
In this equation \(e_i=v_j\) or zero. The sup norm of the periodic Green inverse is bounded independently of m by two geometric series in a fixed eigenbasis. The tiny global Lipschitz norm of f times that bound is below 1/2. Hence there exists a unique solution, with the claimed bound, for *every* tuple of the prescribed defects. It is smooth in the defects, by the same uniform invertibility. In each small tube, the lift convention is fixed; no extra integer edge labels arise. Thus the product of all these disks, not a guessed fraction, is in the image of the periodic defect map. A reference shadow on a cell seam is handled with translated local charts and the unchanged grid.

Round each coordinate of each resulting \(y_j\) to the nearest grid node \(z_j\), consistently modulo one, using any measurable tie rule. The grid defects differ from \(v_j\) by at most \(C_r/N\). They are good since \(R_N\sqrt h+C_r/N=o(\delta_N)\). Also \(|z_j-p_j|\le C R_N\sqrt h+C/N=o(\delta_N)\); between observations one can follow F for the bounded number of steps. Therefore the rounded cycle has *this same* expansive shadow p, not just some periodic point. The product grid cubes have disjoint interiors, each of volume \(N^{-2k}\). It follows that the sum of their nonnegative weights with prefactor \(N^{-k}\) majorizes the integral of each rounded weight over the preimage of the product of disks in measure \(N^k\prod dy_j\). One does not multiply a per-path error by the raw number of paths.

The cited one-step propagation proof actually provides a complex plane packet within \(O_r(\sqrt h)\) in norm, modulo its scalar phase. On a near-central link, all other finite-fibre images have total \(O_r(e^{-c_rN})\), and normalization differs from one by \(O(e^{-cN})\). Consequently the actual finite overlap's **modulus differs on both sides** from the central squeezed Gaussian modulus by \(O_r(\sqrt h)\). On our rounded region the target Gaussian
\[
 G_j(v)=c_{B_j}\exp[-v^{\mathsf T}(I+B_jB_j^{\mathsf T})^{-1}v/(2h)]
\]
is \(\ge c_r e^{-R_N^2/2}\), with \(c_r>0\) at the fixed stride. Replacing the derivative at \(z_j\) by that at \(p_j\) changes the prefactor logarithm by \(O_r(R_N\sqrt h+N^{-1})\) and the quadratic exponent by \(O_r((1+R_N)^3/\sqrt N)\), including the rounding shift in the defect. Hence the true rounded-link modulus is \(\ge(1-o_{N,r}(1))G_j(v_j)\) uniformly. Taking bounded disks of a *fixed large* R first and then \(R\to\infty\) would give the same logarithmic conclusion.

For the required reverse Jacobian bound put \(B'_j=DF^{s_j}(y_j)\). In the periodic moving stable/unstable charts of the reference orbit, \(B'_j=\operatorname{diag}(a_j,d_j)+O_r(R_N\sqrt h)\) where \(a_j\ge5.8^{s_j}\), \(|d_j|<1\), \(\prod a_j=J_m\). Its maximum-row-sum norm in these charts is \(\le a_j(1+o(1))\), **without a fixed factor per link**. The charts match at the endpoints. Cone preservation makes the full product have positive expanding eigenvalue \(\Lambda'>1\); symplecticity gives the reciprocal eigenvalue. The cyclic defect determinant in ordinary coordinates therefore obeys
\[
 |\det(I-B'_{k-1}\cdots B'_0)|=\Lambda'(1-1/\Lambda')^2
       \le \prod_j a_j(1+o(1))^k .
\]
The changes of basis introduce no additional multiplicative determinant in a closed period. By the smooth one-to-one preimage and this upper bound, changing variables produces an integral lower bound by \(J_m^{-1}(1-o(1))^k\prod_j N\int_{|v|\le R_N\sqrt h}G_j(v)\,dv\). At each fixed r the smallest eigenvalue of \((I+B_jB_j^\mathsf T)^{-1}\) is bounded away from zero uniformly in p; the relative truncated Gaussian tail is therefore \(o(1)\) per step. The full integral is \(C(B_j)\). This proves the reverse of (5), hence (1). Finally \(\sigma(B_j)\ge\|B_j u_j\|\) for a Euclidean *unit* expanding vector \(u_j\) at \(p_j\), and \(\prod_j\|B_j u_j\|=J_m\). This proves (2). In fact each link gains the extra factor \((1+\sigma(B_j)^{-2})^{1/2}\) in this inequality.

## 3. Uniform periodic intensity, without assuming the desired spectral law

For the specific near-linear area-preserving map,
\[
             0<c\le W_d:=\sum_{p\in\operatorname{Fix}(F^d)}(J_d^u(p))^{-1}\le C
                  \qquad(d\ge1).                                      \tag{6}
\]
This is also the usual zero-pressure geometric periodic estimate. Here is a direct proof independent of the quantum results. Write \(H_d(x)=F^d(x)-x\) as a torus map. For each y in a unit cell and each label n of a fixed point p, solve \(\widetilde F^d(x)-x=n+y\) around a fixed lifted orbit of p. Use exactly the periodic correction equation above with *one* terminal impulse \(-y\). The inverse for \(u_{i+1}-Lu_i\) is uniformly bounded in \(\ell^1\) of the clock as well: its periodic matrix kernel is the periodization of summable stable-forward and unstable-backward geometric series. The same small global Lipschitz bound gives a unique correction with \(\sum_i|u_i|\le C|y|\), even if y is not small. This is a global contraction on real periodic corrections, using periodicity of f, not a possibly inconsistent choice of nearest torus representatives. Every solution of \(H_d(x)=y\) has an integer winding; lifting x differently adds \((L^d-I)\mathbb Z^2\), giving precisely one root per label on the torus.

For detail on distortion, write \(D_i'=DF(p_i+u_i)\), \(D_i=DF(p_i)\) in the fixed eigenbasis of L. Uniform smoothness gives \(\sum_i\|D_i'-D_i\|\le C\sum_i|u_i|\le C|y|\). All these matrices preserve the same small expanding slope interval, and contract its slope by at most 1/10. Each of the two *periodized matrix sequences* therefore has a unique periodic expanding slope sequence. Their differences satisfy \(e_{i+1}\le e_i/10+C\|D'_i-D_i\|\), by uniform Lipschitz dependence of the projective action on this compact cone. Summing cyclically gives \(\sum e_i\le C|y|\). The logarithmic expansion in the first component is likewise uniformly Lipschitz in matrix and slope (its coefficient exceeds 5.80). Thus the positive expanding eigenvalue of \(D'_{d-1}\cdots D'_0\) differs from \(J_d^u(p)\) by a factor between \(e^{-C|y|}\) and \(e^{C|y|}\). The other eigenvalue is reciprocal since every factor preserves area. In fact the former is at least \(5.80^d\), so \(|\det(DF^d(x)-I)|\asymp J_d^u(p)\) uniformly in d, label, and cell y. Change variables on the finite covering \(H_d\) (its derivative is everywhere nonsingular by this same cone argument), with normalized torus area:
\[
 1=\int_{\mathbb T^2}\sum_{H_d(x)=y}|\det(DF^d(x)-I)|^{-1}\,dy\asymp W_d .
\]
This proves (6) without requiring a single orbit's derivative to equal its linear-cat value.

Moreover in (6) the contribution of points of least period less than d is exponentially small: they number at most \(\sum_{s\le d/2}\#\operatorname{Fix}(F^s)=O(\lambda^{d/2})\), where \(\lambda=3+2\sqrt2\), and \(J_d^u\ge 5.80^d\). For \(m=2d\), weights \(J_m^{-1/2}=(J_d^u)^{-1}\) on these half-period points. Restrict (2) to points of *least* period d and apply (6) to prove (3). For comparison, the signed sum on that same least-period group is superalgebraically small by [uniform completed primitive/winding cancellation](physical_uniform_twist_full_primitive_shadow_20261206.md) together with the Fourier-comparison and divisor projections of the [native Gabor theorem](physical_native_gabor_shadow_variation_20261211.md), §5. Canonical winding contributions of repetition order at least three are absolutely exponentially small by the prior geometric estimate, so they cannot affect this signed double-repeat inference. The absolute maximum under arbitrary unit complex microscopic weights is exactly (3)'s left side, by choosing the conjugate phase independently on each nonzero amplitude.

Finally the same Gabor Fourier comparison, together with the [existing canonical winding intensity](physical_dense_winding_mass_and_sign_20261202.md), §1, gives \(\sum_p|b_p|^2=1+O(1/N)\) on compact Heisenberg bands at the log-radius choice. Even its elementary bound \(O(N^2)\) would only add \(o(k)\) to the exponent below. On the exceptional set in (4),
\[
 |b_p|^2> e^{-2sk}A_p^2\ge e^{(\log2-2s-o(1))k}J_m^{-1}.
\]
Sum and divide by (6) to prove (4). This is an ensemble statement over actual periodic *labels*, not average over quantum maps or couplings.

**Bare calibration (not the fixed-kick proof).** For the plane linear cat and its untruncated continuous Gaussian frame, the change to defects is exactly linear. The central unsigned tube integral is \(\prod C(L^{s_j})/|\det(I-L^m)|\). For \(s_0=s_1=1\) it equals \(\sqrt{10}/8\): \(|\det(I-L^2)|=32\) and \(\det(I+LL^T)=40\). Its corresponding plane signed winding magnitude is \(1/\sqrt{32}\), giving variation-to-modulus ratio \(\sqrt{5}\). These constants furnish an independent finite lattice-cubature benchmark; they do not replace the nonzero-coupling asymptotic argument.
