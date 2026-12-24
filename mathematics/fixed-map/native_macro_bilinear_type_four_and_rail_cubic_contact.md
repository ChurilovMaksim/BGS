# Native macro compression: bilinear finite type four and protected-rail cubic contact

**Claim:** BGS-TRACE-1149.

The upper and lower bounds address the same actual Weyl compression but different radii. Part A derives the bilinear norm estimate; Part B strengthens the uniform macro phase order to four; Part C gives an actual special-center obstruction above the cubic scale. The full signed dense remainder is not evaluated.

## Part A. No-rank-loss bilinear compression

Result for the literal fixed \(K_N=e^{i\tau N A_N}\), \(\tau=10^{-80}\), odd \(N\) and thus the native \(N=41^n\). Use ordinary midpoint Weyls, exact physical mixed columns and uniform macro finite type of `physical_full_deck_weyl_matrix_20261208.md` §§2–4. This improves the macro-deck compressed *operator norm* used in [TRACE-1145](dense_opposite_winding_microscopic_visit_elimination.md); it does not estimate the escaping remainder or the unmarked form factor.

Let \(P_{c,R}\) project onto the Weyl basis labels \(v=c+w\pmod N\), \(\|w\|_\infty\le R\), \(1\le R\le \sqrt N/C\), and assume the centered physical deck \(\mathrm{dist}_\infty(c/N,\mathbb Z^2)\ge d_*>0\) fixed. Then
\[
 \big\|P_{c,R}\operatorname{Ad}(K_N)P_{c,R}\big\|
   \le C_{\tau,d_*}\big[(1+R)N^{-1/21}+R^2/N\big].
\tag{W}
\]
Input/output may be different subcollections of the same box. Operator norm refers to normalized Hilbert--Schmidt Weyl space. No claim for \(R\gtrsim\sqrt N\), all decks shrinking to zero, or a full power of \(\operatorname{Ad} U_N\).

### A1. Exact impact and the frozen phase functions

Use \(u=(a_1,b_1),v=(a_2,b_2)\) in the reference's \(W(a,b)\psi(q)=e(bq+ab/(2N))\psi(q+a/N)\), \(e(t)=e^{2\pi it}\). The physical coefficient \(\mathrm{tr}_N(W_u^*K_N W_vK_N^*)\) is the conjugate-linear-first HS product of \(W_uK_N\) and \(K_NW_v\). Stripping the input wave \(e_p(q)=e(Npq)\) from their columns gives exactly
\[
 e(a_1p+b_1q+a_1b_1/(2N))\,b_N(q+a_1/N,p),\qquad
 e(a_2p+b_2q+a_2b_2/(2N))\,b_N(q,p+b_2/N).
\]
This follows from the reference's equations (3) and (5), or directly for each column. The \(ab/(2N)\) factors and representative changes modulo N are unimodular multipliers separately in each column label, absorbed isometrically into the coefficient vectors. Write \(c=(c_a,c_b)\); the common carrier \(e(c_ap+c_bq)\) cancels in the HS product. For an input coefficient vector of \(\ell^2\) norm one on the box, the exact column-superposition grid \(L^2\) norm is one by Weyl orthogonality and unitary left or right multiplication. The uniform \(O_\tau(N^{-1})\) single-column WKB error in reference (5) sums in operator norm to \(O_\tau((1+R)/N)\) by Cauchy over the \(O((1+R)^2)\) columns, hence is within (W). The exact classical action \(\Phi=\Phi_\tau\) and transported amplitude \(a=a_\tau\) are used, not their first-order kick approximations.

On the first side put \(x=(q,p)\), \(X=x+(c_a/N,0)\), \(s=a_1-c_a\). The WKB column includes \(\exp(iN\Phi(X+(s/N,0)))\). Keep its linear-in-\(s\) Taylor term \(i s\,\partial_q\Phi(X)\) **exactly** as a pullback on the low-mode polynomial \(f(q,p)=\sum_w f_w e(w_ap+w_bq)\):
\[
 \mathfrak F_c(q,p)=\left(q,p+(2\pi)^{-1}\partial_q\Phi(q+c_a/N,p)\right).
\]
On the second side put \(Y=x+(0,c_b/N)\), \(s=b_2-c_b\), with exact pulled-back argument
\[
 \mathfrak G_c(q,p)=\left(q+(2\pi)^{-1}\partial_p\Phi(q,p+c_b/N),p\right).
\]
Both are real analytic degree-one fibre diffeomorphisms, with kept-coordinate fibre derivative between \(1/2\) and 2, from the uniform small Hessian of \(\Phi\). Every fixed number of derivatives and their inverse Jacobians is bounded uniformly in \(c,N\) by the same real-strip \(\Phi\) bounds. No linearization in \(\tau\) or propagation of a low subspace through the kick was assumed.

### A2. Uniform grid L² and the no-rank-loss phase Taylor bound

For a degree-R one-variable trigonometric polynomial sampled at N points with cyclic separation at least \(c/N\), disjoint intervals of radius \(c/(4N)\) around them and the fundamental theorem of calculus for \(|g|^2\) give
\[
 N^{-1}\sum_j |g(t_j)|^2
 \le C\|g\|_2^2+C N^{-1}\|g\|_2\|g'\|_2
 \le C(1+R/N)\|g\|_2^2 .
\]
Apply first along p for \(\mathfrak F_c\) at each fixed grid q, then average q: the other fibre's \(\int |f(q,p)|^2dp\) has Fourier degree \(2R<N\) in q, so its q-grid average equals the continuous integral. For \(\mathfrak G_c\) interchange q,p. Thus both pullbacks of any low Fourier polynomial have grid \(L^2\) norm \(\le C\|f\|_{L^2(\mathbb T^2)}\), with the same bound after a bounded multiplier. The continuous analogue is exact change of variables with uniformly bounded inverse Jacobian.

Replacing \(a(X+(s/N,0))\) by \(a(X)\) has \(O_\tau(R/N)\) per-column sup error; using \((\#\text{columns})^{1/2}=O(1+R)\) costs only \(O_\tau(R^2/N)\) for \(R\ge1\). The phase remainder must not be estimated by that rank factor. Uniform strip analyticity of \(\Phi\) gives the analytic series
\[
 N[\Phi(X+(s/N,0))-\Phi(X)]-s\partial_q\Phi(X)
   =\sum_{k\ge2}b_k(x)s^k,\qquad
 \sum_{k\ge2}\|b_k\|_\infty R^k\le C_\tau R^2/N ,
\]
using Cauchy on a fixed strip and \(R/N\ll1\). Exponentiating gives \(1+\sum_{l\ge1}e_l(x)s^l\) with \(\sum_{l\ge1}\|e_l\|_\infty R^l\le e^{C_\tau R^2/N}-1=O_\tau(R^2/N)\). For each \(l\), the \(s^l\) sum over low labels is exactly a diagonal Fourier multiplier of norm \(\le R^l\) followed by the same \(\mathfrak F_c\) pullback. The grid estimate bounds this whole nonconstant series in operator norm by \(O_\tau(R^2/N)\), with no extra \(R\). Repeat with p on the other side. Thus the original compressed matrix, in arbitrary unit box coefficient vectors \(f,g\), has bilinear form equal up to \(O_\tau(R^2/N)\) to the discrete grid average
\[
 e^{iN S_c(x)} A_{f,g,c}(x),\quad
 S_c(x)=\Phi(x+(0,c_b/N))-\Phi(x+(c_a/N,0)),
\]
\[
 A_{f,g,c}(x)=\overline{a(x+(c_a/N,0))}\,a(x+(0,c_b/N))\,
                  \overline{f(\mathfrak F_c x)}\,g(\mathfrak G_c x).
\]
The product comparison uses the exact original grid column isometries and the just-proved bounded norms of their approximants.

### A3. Oscillatory integral estimate in bilinear Sobolev norms

For every fixed integer \(k\ge0\), Cauchy in x and the bounded smooth pullbacks show \(\|\partial^{\le k} A_{f,g,c}\|_{L^1}\le C_{k,\tau}(1+R)^k\). This only uses Bernstein on the two original torus polynomials in \(L^2\) and the uniform continuous pullback Jacobians. Discrete-to-continuous Poisson aliases have phases \(N(S_c-2\pi n\cdot x)\), \(n\in\mathbb Z^2\setminus\{0\}\). A largest integer-coordinate direction has derivative \(\gtrsim N(1+|n|)\) using the native small \(\nabla\Phi\). Repeated periodic integrations by parts in that coordinate yield, for any fixed \(D>2\), sum of alias errors \(O_{D,\tau}(((1+R)/N)^D)\) after using those \(L^1\) derivative bounds. There are no boundary terms because all integrands with integer aliases are periodic.

For the zero alias, the difference of the two shifts \(z'-z=(-c_a,c_b)/N\) is macroscopic, and the full-deck reference §3 establishes, on a uniformly finite smooth chart partition, a fixed-direction derivative \(|\partial_e^k S_c|\ge c_{\tau,d_*}>0\) with \(2\le k\le21\) on each chart. The derivative order and direction may vary by chart; compactness, finite polarization set and the uniform next derivative give fixed partition norm bounds. Along each local e-chain use one-dimensional van der Corput with amplitude from the partition times \(A_{f,g,c}\). Integrating the line amplitude sup plus variation in the transverse coordinate costs at most
\[
 C(\|A_{f,g,c}\|_{L^1}+\|\nabla A_{f,g,c}\|_{L^1})\le C_\tau(1+R)
\]
by the fundamental theorem of calculus on each compactly supported chart slice, not by an \(R^2\) pointwise product bound. Hence the integral is \(O_{\tau,d_*}((1+R)N^{-1/21})\); combine with the operator errors to prove (W).

### A4. Consequence for the actual dense subcut

At each macro-deck date of the dense winding note, after restricting both recentered radii to \(N^\alpha\), the **physical** input/output Weyl sets belong to the same box of radius \(C N^\alpha\) about the macroscopic \(d_{j+1}=\operatorname{round}(NJa_{j+1})\) (apply the fixed Weyl label permutation if needed). The affine relabeling and representative phases are separate unitary identifications on the two ends of the compression. Within this box the lifted jump \(u\) is \(O(N^\alpha)\) and is retained uniquely by the long proportional jump cut; finite-cut versus finite physical \(\operatorname{Ad}K_N\) error is at most \(\delta_N\) in operator norm under the compression. Thus (W) applies instead of entrywise maximum times rank and gives \(\gamma=1/21-\alpha>0\) for **every** fixed \(0<\alpha<1/21\). All selected traces in that dense note, including the vanishing fraction §5, go through with this improved \(\gamma\). The remaining signed term still escapes these microscopic boxes; no estimate on that term or on \(V_N\) follows.

## Part B. Exact finite-type-four certificate

Strengthens Part A above on the actual dense sector's macro decks \(\|h\|_{\mathbb T^2,\infty}\ge1/10\). Full-deck reference `physical_full_deck_weyl_matrix_20261208.md` §3 (6) gives the analytic actual \(\|\Phi_\tau/\tau-g\|_{.17}<10^{-59}\) at \(\tau=10^{-80}\). The proof below gives a certified finite type **four** for its actual phase difference, using precisely the ordinary midpoint q-shift in the hopping term, not the raw trigonometric symbol. Thus that bilinear bound improves from \((1+R)N^{-1/21}\) to \((1+R)N^{-1/4}\) on these macro decks, and in the dense winding note §§1–5 one may use any \(0<\alpha<1/4\). It does not bound escaping paths, the sign, or the BGS law.

### B1. Three bare polynomial certificates

Write \(t=2\pi(q+1/2), v=2\pi p\), let \(r(t)\) mean the angular form of \(r(q+1/2)\), and let \(T_j,U_j\) denote Chebyshev polynomials. Set
\[
 R(x)=(1-T_7(x))(1+x),\quad P=R',\quad
 Q=(1-x^2)P'-xP,\quad G=(1-x^2)P^2 .
\]
Then \(r(t)=R(\cos t)\), \(r'=-\sin t\,P(\cos t)\), \(r''=Q(\cos t)\), \(r'''=-\sin t\,Q'(\cos t)\) and \(r'^2=G(\cos t)\). In these angular coordinates the midpoint symbol is
\[
 g(t,v)=d(t)+\tfrac1{100}r(t)\cos(v-\alpha_0),\qquad
 d(t)=-T_7(\cos t)+\tfrac1{10}R(-\cos t)-\tfrac1{100}R(-\cos t)\sin t ,
\]
where \(\alpha_0\) is the original constant phase; the omitted additive constant \(-1/10\) is irrelevant to phase differences. The first two terms of \(d\) are even, with third derivative \(\sin t\,E(\cos t)\) where
\[
                      E(x)=-343U_6(x)+Q'(-x)/10.
\]
The remaining term of \(d\) is odd, so its third derivative is even and cancels in a difference at mirror points. The \(-x\) in \(E\) is essential because the q-only terms of the actual symbol are not shifted with the hopping term.

The following exact real inequalities are certified by the Bernstein replay below:
\[
\begin{array}{ll}
x\in[-1,1]: & R(x)\ge10^{-6}\;\hbox{or}\;Q(x)\ge 1/10,\\
x,y\in[-1,1]: & \displaystyle\max_{J\in\{R,Q,G\}}\left|\frac{J(x)-J(y)}{x-y}\right|\ge .001,\\
x\in[-1,1]: & |P(x)|\ge .001\;\hbox{or}\;|E(x)|-|Q'(x)|/100\ge .001 .
\end{array}
\tag{G}
\]
The divided differences are the polynomials, extended at \(x=y\). These inequalities are fixed bare verification; the physical significance uses the explicit margins well above the actual \(\Phi/\tau-g\) error.

### B2. Uniform actual phase order at most four

Use the shortest shift \(h=(h_q,h_p)\), the angular shift in t given by \(2\pi h_q\), and put \(A(t)=e^{2\pi i h_p}r(t+2\pi h_q)-r(t)\) for the p harmonic of the phase difference before the factor \(1/100\). Angular derivatives \(\|r^{(j)}\|_\infty\le 4\cdot8^j\) follow from the product Fourier \(\ell^1\) norm and degree.

If \(|h_p|_{\mathbb T}\ge10^{-25}\), use the inequality \(|e^{i\beta}U-V|\ge|\sin(\beta/2)|(U+V)\) for nonnegative \(U,V\), by squaring. If the two r values sum to at least \(10^{-6}\), it gives \(|A|\ge2\cdot10^{-31}\). Otherwise both are \(<10^{-6}\), both second derivatives are at least \(1/10\) by (G), and the same inequality gives \(|A''|\ge4\cdot10^{-26}\). Corresponding real and imaginary harmonic components are obtained by two or three p derivatives for \(A\), or one or two p derivatives after two q derivatives for \(A''\). This removes all q-only terms and gives at least one absolute derivative of order 2–4 greater than \(10^{-33}\) for the angular bare phase difference.

If \(|h_p|_{\mathbb T}<10^{-25}\), then \(|h_q|_{\mathbb T}\ge1/10\). Write \(t'=t+2\pi h_q\), \(x=\cos t,y=\cos t'\). If \(|x-y|\ge10^{-12}\), the divided-difference certificate implies that some difference of \(r,r'',r'^2\) is at least \(10^{-15}\). Since \(|r'|\le32\), some difference among \(r,r',r''\) is at least \(10^{-15}/64>10^{-17}\). Changing \(h_p\) from zero changes the corresponding derivative of the complex amplitude by at most \(7\cdot10^{-25}\cdot 4\cdot8^2<2\cdot10^{-22}\). Use the same real/imaginary p harmonics after zero, one or two q derivatives to get an order 2–4 derivative with ample margin.

If instead \(|x-y|<10^{-12}\), then \(|\sin((t+t')/2)|\le 10^{-12}/(2\sin(\pi/10))\), since the circular separation of \(t,t'\) is at least \(\pi/5\). Thus \(t'\) is within \(8\cdot10^{-12}\) of \(-t\) modulo \(2\pi\), and \(|\sin t|>.29\). If \(|P(x)|\ge.001\) the mirror difference of \(r'\) is at least \(2(.29)(.001)\); the actual near-mirror shift costs at most \(8\cdot10^{-12}\|r''\|_\infty\), and the small p shift is negligible as above. Otherwise at exactly \(t'=-t\), \(h_p=0\), the absolute **pure third q derivative of the full symbol difference** is at least
\[
 2|\sin t|\big(|E(x)|-|Q'(x)|/100\big)\ge2(.29)(.001).
\]
Here the q-only odd term cancels, and the hopping term's cubic is bounded using \(Q'\). Replacing exact mirror by the true t' costs at most \(8\cdot10^{-12}\|\partial_t^4g\|_\infty <4\cdot10^{-8}\), since this Fourier derivative is at most \(7^4+.1(4\cdot8^4)+.01(4\cdot9^4)+.01(4\cdot8^4)<5000\); the small p shift contributes even less. This is the branch that avoids a fifth derivative.

Thus a mixed derivative of order 2–4 in angular coordinates is uniformly \(>10^{-33}\) on the real slice for the bare normalized phase difference. The fixed-strip \(\Phi_\tau/\tau-g\) error contributes \(<10^{-54}\) to any such derivative of the difference by Cauchy (use a real-centered complex radius 0.1 in q,p and the angular \(2\pi\) normalization). Therefore the same finite-type conclusion, with slightly reduced margin and the common factor \(\tau\), holds for the actual phase. Polarization in a fixed finite set of directions and compact local charts gives the uniform transverse one-dimensional vdC with worst exponent \(1/4\); this changes only §3 of the bilinear compression proof, not its grid, alias, or operator estimates. Actual dense macro points have centered deck \(>1/10\) after rounding for large N, since their definition is \(\|a_{j+1}\|_\infty\ge1/8\).

### B3. Exact certificate replay

The code uses integer Bernstein control points with a common rational denominator on each box. The standard positivity/convex-hull property of Bernstein polynomials gives the tested real inequalities on that box. Exact de Casteljau halving gives the children. In monomial-to-Bernstein, \(t^k=\sum_{i\ge k}\binom{i}{k}\binom{n}{k}^{-1}B_{i,n}(t)\); apply in each coordinate after mapping \([-1,1]\) to \([0,1]\). The verifier covers the whole square for the divided differences, not only sampled pair labels. It raises a live exception under `python -B -OO` if any guard fails. Both modes pass with rails 35 nodes/d9, jet 2759 nodes/d21 and mirror-dominance 55 nodes/d10 (an optional auxiliary mirror P,Q' check also prints 45 nodes/d7).

The exact replay is maintained as [`replay_native_macro_type_four_phase_certificate.py`](../../computations/verification/replay_native_macro_type_four_phase_certificate.py). Both ordinary and optimized runs reproduce `rails 35 9`, `mirror 45 7`, `jet 2759 21`, and `mirror-dominance 55 10`.

## Part C. Cubic contact and coherent macro packets

**Scope.** Actual literal fixed kick and midpoint Weyl matrix, not a model spectrum. Use the audited physical bilinear macro compression up to \(\sqrt N/C\). For any macro center \((0,b_N)\) in ordinary \(W(a,b)\) labels with \(b_N/N\bmod1\) bounded away from 0, the actual compression on a radius \(R_N\) box about this center has norm \(1-o(1)\) whenever \(R_N/N^{1/3}\to\infty\), even when \(R_N\ll\sqrt N\). For example \(b_N\) nearest \(N/2\) arises at the actual native half-vertical winding \(a=(0,1/2)\), fixed by \(L\) modulo the torus. This strengthens the prior full-deck generic \(\sqrt N\) coherent obstruction at these specific centers. It proves no signed lower bound for any winding trace and does not contradict the improved \(N^{1/4}\) small-norm theorem.

### C1. Exact cubic stationary point of the physical mixed phase

Let \(\Phi=\Phi_\tau\) and \(a_{\rm tr}=a_\tau\) be the actual mixed graph action and transported amplitude of physical_full_deck_weyl_matrix_20261208.md equations (4)–(5). On the protected rail \(q=0\), the explicit midpoint symbol of TRACE-765 has \(g(0,p)=g_*\) independent of p and \(g_q=g_p=g_{qp}=g_{pp}=0\). The characteristic starting on the rail stays \((q,y)=(0,0)\), and the mixed graph formula gives
\[
 \Phi_t(0,p)=tg_*,\quad \partial_q\Phi_t(0,p)=0,\quad
 \partial_q^2\Phi_t(0,p)=t\,g_{qq}(0,p).
\tag{1}
\]
For the last equality differentiate the exact Hamilton–Jacobi equation twice in q; every term except \(g_{qq}\) contains \(g_p,g_{qp}\) or \(g_{pp}\) at \((0,p)\). All p derivatives of \(\Phi_t(0,p)\) and of \(\partial_q\Phi_t(0,p)\) vanish. At the rail the transport coefficient of \(\partial_q a_{\rm tr}\) is \(g_p/(2\pi)=0\), and its scalar terms from the mixed Fourier factors involve \(g_{qp}\) and \(g_{pp}\partial_q^2\Phi_t\), both zero. Thus \(a_{\rm tr}(0,p)=1\) exactly.

Write \(d=b_N/N\bmod1\). In the audited bilinear formula the macro phase is
\[
 S_d(q,p)=\Phi(q,p+d)-\Phi(q,p),
\qquad \mathfrak F(q,p)=(q,p+(2\pi)^{-1}\Phi_q(q,p)),\quad
 \mathfrak G(q,p)=(q+(2\pi)^{-1}\Phi_p(q,p+d),p).
\]
Choose \(p_d\) such that \(2\pi p_d-\alpha_0=-\pi d\bmod\pi\), and \(z_d=(0,p_d)\). Then \(S_d(z_d)=0,\ \nabla S_d(z_d)=0\), and both mixed and pure p Hessian entries vanish by (1). The q Hessian difference also vanishes, since its only p dependence is a multiple of \(\tau\cos(2\pi p-\alpha_0)\), equal at \(p_d\) and \(p_d+d\). In fact \(S_{d,qqp}(z_d)\) is nonzero: the multiplier in \(g_{qq}(0,p)\) is \(r''(1/2)/100=8\pi^2/100\) and the difference of the two sines is \(\pm2\sin\pi d\). This is genuine cubic contact, not merely a vanishing first derivative claim. The two pullbacks fix \(z_d\), have determinant one there by (1), and have uniformly bounded derivatives and inverses near \(z_d\). For any \(d\) separated from zero, all local constants can be chosen uniform.

### C2. Aligned actual Weyl packet test for the compression norm

First reduce the available radius to \(R=\min(R_N,\lfloor N^{.45}\rfloor)\), which still satisfies \(R/N^{1/3}\to\infty\); monotonicity of the compressed operator norm in aperture then restores the requested \(R_N\). Set \(W=(R N^{1/3})^{-1/2}\), so
\[
 RW\to\infty,\qquad NW^3\to0,\qquad R^2/N\to0 .
\tag{2}
\]
Choose a real smooth compactly supported planar bump \(\chi\) with \(L^2\) norm one. Write \(A=D\mathfrak F(z_d),B=D\mathfrak G(z_d)\). Form the periodized smooth normalized input/output test functions
\[
 f_{\rm raw}(z)=W^{-1}\chi\big(A^{-1}(z-z_d)/W\big),\qquad
 g_{\rm raw}(z)=W^{-1}\chi\big(B^{-1}(z-z_d)/W\big).
\]
The two determinants equal one, so each has \(L^2\) norm one for sufficiently large N. Smooth bump Fourier decay gives \(L^2\) loss \(o(1)\) on discarding frequencies \(|w|_\infty>R\) because \(RW\to\infty\). Normalize the resulting polynomials \(f,g\) and use their Fourier coefficients as the exact unit Weyl box vectors in the audited bilinear formula. The continuous pullbacks have uniformly bounded \(L^2\) norm, so replacing these \(f,g\) in the continuous integral by the raw bumps costs \(o(1)\) by Cauchy. The exact bilinear formula and its Poisson comparison have errors \(O(R^2/N+((1+R)/N)^D)=o(1)\) for these polynomials by (2), and do not require estimating high derivatives of any hard aperture.

Under \(\mathfrak F,\mathfrak G\) both raw bumps are supported in \(|z-z_d|\le C W\), and after \(z=z_d+W u\), their rescaled profiles each tend uniformly to \(\chi(u)\) with supports in one bounded set. The transported amplitude factors each tend to 1 from (1). The exact phase on this support satisfies \(N|S_d(z)|\le C N W^3=o(1)\) by cubic vanishing, with no change of \(\tau\). Thus the bilinear pairing tends to \(\int|\chi(u)|^2\,du=1\), whereas the compression is always a contraction. This proves the claimed actual norm limit. Taking slightly smaller boxes gives the same conclusion under bounded-eccentricity affine input/output shapes with at most O(1) rounding differences.

For the half-vertical winding, the physical affine Weyl basis centers after the integer coordinate conversion of the exact winding proof are the displayed \((0,b_N)\) up to O(1), from the bare centered \(a_{j+1}=(0,-1/2)\). The cutoff winding compression agrees with the finite physical compression up to the exact input-output diagonal representative phases and \(O(e^{-cN})\) norm error on the smaller \(o(N)\) box. Thus this is a physical obstruction even there, not a spurious alias of the finite model. This does not claim that generic macro centers have such a cubic stationary point, nor does it bound or sign the aggregate escaping complement.
