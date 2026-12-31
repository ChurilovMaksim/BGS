# A fixed proportion escapes a whole dense Weyl core and an arbitrary polynomial, moving dictionary at every rank of the closed map

Use the original zero-twist odd-level Floquet matrices \(U_N=e^{iN\tau A_N}M_N\), \(\tau=10^{-80}\), on the literal tower. \(K_N=\operatorname{End}(\mathbb C^N)\) has normalized HS norm and ordinary orthonormal Weyls \(W_d\), \(u(d)=\min_{z\in\mathbb Z^2}|d+Nz|_2\). Set \(Q=\operatorname{Ad} U_N\), \(V=Q^{\otimes r}\), \(r\ge1\) fixed. Pairing \(r\) outgoing legs with \(r\) incoming legs is just a fixed reordering of the actual balanced representation; no Haar subtraction or eigenphase nonresonance is assumed. Denote by \(P_A\) coordinate projection on a set \(A\) of product Weyl labels. Fix \(1/2<\theta<1\) and put
\[
  \mathcal C=\{(d_1,\ldots,d_r):u(d_i)\le N^\theta\text{ for every }i\},\qquad
  \pi=1-|I^{\otimes r}\rangle\langle I^{\otimes r}|.
\]
There are positive \(b,c,C\) depending only on \(r,\theta\) and the true map such that for all large native \(N\), \(L=\lceil C\log N\rceil\), every integer \(t\), and every family \(\mathcal S_j\) of at most \(N^b\) product labels **per date**, arbitrary, not necessarily separated, compatible or arithmetic,
\[
 {1\over L}\sum_{j=t+1}^{t+L} V^{-j}(1-P_{\mathcal C\cup\mathcal S_j})V^j
                       \ \ge\ c\,\pi .                                           \tag{1}
\]
The projectors in (1) are observations of the true unmeasured evolution, not factors inserted into it. They may be chosen after seeing a vector or its entire trajectory; for a specified schedule (1) holds as an operator inequality simultaneously on all vectors and states. In particular every unit \(v\in{\rm Ran}\,\pi\) satisfying \(\|(V-e^{i\alpha})v\|\le\sqrt c/(2L)\), for every \(\alpha\), obeys
\[
      \inf_{|\mathcal S|\le N^b}\|(1-P_{\mathcal C\cup\mathcal S})v\|^2
                         \ \ge\ c/4 .                                           \tag{2}
\]
This covers *every* vector in every true spectral band of that radius and every traceless exact charge, including the stationary sector. The core itself contains order \(N^{2r\theta}\) product labels. Neither physical Schmidt rank, singular-value entropy, one-sided purity, nor a bound on the number of phase signatures is imposed. The inequality for the original powers in \(K_N\), **every** \(m\in\mathbb Z\), is
\[
 \inf_{|\mathcal S|\le N^b}\sum_{u(d)>N^\theta,\ d\notin\mathcal S}
       |\operatorname{tr}_N(W_d^*U_N^m)|^2
             \ \ge\ c(1-|\operatorname{tr}_N U_N^m|^2).                        \tag{3}
\]
If the traceless mass vanishes the right hand side is zero as required. The normalization is not a bound for unnormalized traces or the BGS form factor.

## 1. Fixed elapsed dates: uniform polynomial coefficient decay for every large source chord

For any fixed \(h\ge1\) and \(1/2<\theta<1\), there are \(\kappa_h>0,D_h<\infty\) such that
\[
 \sup_{u(d)>N^\theta,\ e\ {\rm arbitrary}}
 |\langle W_e,Q^h W_d\rangle_{2,N}|\ \le D_h N^{-\kappa_h}.                    \tag{4}
\]
The exponent is not asserted uniform in \(h\). Here is a proof explicitly through the finite coherent frame, without having to discard possible caustics or replace a high Weyl by a continuum smooth observable. Write \(g_x\) for the normalized ordinary coherent translates, with phase-space grid \(X_N=N^{-1}(\mathbb Z/N)^2\) and \(N^{-1}\sum_x|g_x\rangle\langle g_x|=I\). Each \(W_d\) takes \(g_x\) to \(g_{x+a}\) up to phase with \(a=Jd/N\), in the physical quarter-turn convention; write \(b'=Je/N\). The squared grid normalization below matters: cyclicity gives
\[
 \langle W_e,Q^hW_d\rangle_{2,N}=
 {1\over N^2}\sum_{x\in X_N}
       \langle W_e U_N^h g_x,\, U_N^h W_d g_x\rangle .
\]
This is an exact resolution before taking absolute values. Insert a second tight frame in each inner product. The actual FM013 fixed-time transported packet envelope, explicitly (3) of the native shrinking-core source 00e9f275 §1, is
\[
 |\langle g_y,U_N^h g_x\rangle|\le
 C_h\sum_{n\in\mathbb Z^2}\exp(-c_hN|y-F^h(x)+n|^2)+C_hN^{-3}.
\]
It is uniform over the centers. Here \(F=\Phi_\tau L_0\) is the same physical classical lift as in TRACE1177, \(L_0=S_0^{-1}\); no linearized map substitutes for \(F\). A periodized Gaussian of this width has \(N^{-1}\)-weighted sum bounded uniformly over its center, by a one-dimensional lattice sum in each coordinate. Product summation of two such Gaussians yields a constant times a periodized Gaussian in their center difference with a smaller exponent: expand the periodizations, complete the square on the full \(1/N\) lattice after retaining the relative integer alias, and bound the intermediate shifted Gaussian lattice sum uniformly. The uniform \(O_h(N^{-3})\) remainders against a Gaussian cost \(O_h(N^{-3})\), and against each other \(O_h(N^{-5})\), since the total second-frame weight is \(N\). Thus the absolute value of our coefficient is bounded by the \(N^{-2}\)-grid average of
\[
 C_h\sum_n e^{-c'_hN|F^h(x+a)-F^h(x)-b'+n|^2}+O_h(N^{-3}).                   \tag{5}
\]
No random-phase assumption, or quantitative lower bound on the physical perturbation relative to a finite numerical grid, is involved.

Choose centered lifts of \(a,b'\) and \(0<\epsilon<\theta-1/2\). Outside a torus ball of radius \(s=N^{-1/2+\epsilon}\) the Gaussian sum in (5) is \(O_{h,A}(N^{-A})\) for every fixed \(A\). Enlarging every contributing grid point to its \(1/N\) square enlarges the chord test to radius \(s+C_h/N\), by the uniform spatial Lipschitz bound at this fixed \(h\). Its area bounds the grid fraction. The real lifted chord \(F^h(x+a)-F^h(x)-L_0^h a\) is periodic and \(O_h(|a|)\), so only \(O_h(1)\) integer aliases can occur. For the surviving high source, \(|a|=u(d)/N>N^{\theta-1}\). Divide the test radius by \(|a|\); it is now at most \(C_hN^{-(\theta-1/2-\epsilon)}\).

For precision, for every centered \(a=te\ne0\) let \(C_a(x)=(F^h(x+a)-F^h(x)-L_0^h a)/|a|\). On the compact polar blowup of the centered square, extend it at \(t=0\) to \((DF^h(x)-L_0^h)e\); all families have uniform bounded derivatives of each fixed order by the integral divided-difference formula. TRACE1177 §§2–3 proves, for *each* such parameter (including directional limits), that \(D_x C_a\) is nonsingular somewhere. Consequently \(f_a(x)=(C_a(x))_1\) is nonconstant real analytic on the connected torus. At **every** \(x\) some derivative of positive spatial order is nonzero, or analytic continuation would force constancy. Compactness gives a finite covering of parameter/point patches on each of which a fixed directional derivative of some order \(1\le k\le k_h\) has magnitude bounded below uniformly. One can choose directions by polarization of a nonzero homogeneous tensor and take smaller coordinate rectangles in the corresponding direction; the lower bound holds on a slightly larger rectangle so slices are intervals. On each slice a scalar sublevel \(|f_a-v|\le u\) has length \(O_h(u^{1/k})\), uniformly in the level \(v\): for slice measure \(\ell>0\) choose \(k+1\) points separated by \(\gg_k\ell\), use the divided-difference mean value formula and bound each interpolation weight by \(O_k(\ell^{-k})\). Integrate in the transverse coordinate and sum finitely many patches to obtain \(O_h(u^{1/k_h})\), uniformly over all real \(v\) and parameters. This is the elementary finite-type estimate; no critical-value uniformity or stationary-phase Hessian is assumed. Applying it to the first component of each normalized target in (5) proves (4), for example with any \(\kappa_h\le(\theta-1/2-\epsilon)/k_h\) strictly below 1. The proof does not give a rate at \(h\) growing with \(N\).

## 2. Arbitrary moving high lists: a dimension-free short synthesis bound

Let \(D_j=\mathcal S_j\setminus\mathcal C\). At each fixed positive separation \(h\), *every column* selected in \(P_{D_j}\) has at least one high factor; the matrix coefficient of \(V^h\) is the product of the \(r\) independent Weyl matrix coefficients (the map is a tensor power, not a random independence assumption). The remaining factors have modulus at most 1. Thus
\[
  \|P_{D_{j+h}}V^hP_{D_j}\|
    \le \sqrt{|D_j|\,|D_{j+h}|}\,D_h N^{-\kappa_h}.                            \tag{6}
\]
This uses a coordinate count only on the outliers, not on the full core. Fix any integer \(H\ge2\) independent of \(N\). Use \(b<\min_{1\le h<H}\kappa_h/2\) and \(\varepsilon_N=\max_{h<H} D_h N^{b-\kappa_h}\to0\). For any consecutive \(H\) distinct dates \(j\), the synthesis map
\(B:\bigoplus_j {\rm Ran}\,P_{D_j}\to K_N^{\otimes r}\),
\(B(z)=\sum_j V^{-j} z_j\),
has Gram diagonal identity and all off-diagonal block norms at most \(\varepsilon_N\), by (6) and adjoints. Hence \(\|B\|^2\le1+(H-1)\varepsilon_N\) by block Cauchy/Schur. Since \(BB^*=\sum_jV^{-j}P_{D_j}V^j\), the same positive operator bound holds for every subblock of at most \(H\) dates. Moreover \(BB^*\) annihilates the scalar product. Partitioning the \(L\) consecutive dates in (1) into blocks of length \(H\), including the possible final partial block, gives
\[
 {1\over L}\sum_j V^{-j}P_{D_j}V^j
  \ \le\ (1/H+1/L)(1+(H-1)\varepsilon_N)\,\pi .                                \tag{7}
\]
This uses true consecutive differences only within each fixed block. It does not claim that high-high entries of \(V^L\), let alone of \(V^N\), are small.

## 3. Paying for the entire core and preserving the scalar defect

TRACE2526, exact source 1199cc10 (1), proves for \(R=N^\theta\) that the unmeasured mean outside the one-copy radius-\(R\) core over every \(L=\lceil C\log N\rceil\) dates is at least \(c_0(1-\theta)\) times the one-copy traceless projection. For all sufficiently large \(N\), that radius lies in its true corridor \(2\le R\le aN\). Since the one-factor projections commute, \(1-P_{\mathcal C}\ge r^{-1}\sum_i (1-P_{u\le R})_i\) exactly on the tensor product. Apply the one-copy result on each leg by tensoring the operator inequality with identities. Similarly the sum of the one-leg traceless projectors dominates \(\pi\): on the joint indicator basis every nonscalar product has at least one nonscalar leg. Thus with \(c_* =c_0(1-\theta)/r\) the left side of (1) *without* the outliers is at least \(c_*\pi\). Now choose \(H>4/c_*\) and then \(b\) as in §2. For all large \(N\), (7) costs \(<c_*/2\). Since \(P_{\mathcal C\cup\mathcal S_j}=P_{\mathcal C}+P_{D_j}\), (1) follows with \(c=c_*/2\). The scalar/traceless decomposition reduces each summand, so this is not a lower bound that accidentally subtracts a positive scalar component.

For (2), take a fixed list at all dates and the block starting at zero. Telescoping gives \(\|V^jv-e^{ij\alpha}v\|\le j\|(V-e^{i\alpha})v\|\); use the triangle inequality in the direct sum of the \(L\) output spaces with the mean-square norm and (1). For (3), take \(r=1\) and use that \(U_N^m-(\operatorname{tr}_N U_N^m)I\) is exactly stationary and has squared norm \(1-|\operatorname{tr}_N U_N^m|^2\): in this exact case (1) itself gives \(c\), without quasimode loss.

**Dependencies and boundaries.** Direct: actual all-shift all-fixed-time chord nondegeneration TRACE1177, actual finite-order coherent envelope (00e9f275 §1 (3), already FM013 at fixed time), native hard macroscopic one-copy unmeasured observability TRACE2526 (1199cc10). No new external theorem. TRACE1188 is a stronger *one-step affine-coset operator* estimate; TRACE1189 controls finitely many split cosets in true spectral projection, with no polynomial rate in their number; TRACE2233 controls much larger adaptive top Weyl weights at most dates for specific propagating powers. The new statement concerns arbitrary-rank states, every free logarithmic block or every narrow-band vector, one very large dense core and arbitrary power-many moving product labels. The dictionary is made of individual product Weyls, not arbitrary superpositions or entire total-label fibers; a single exact total label has \(N^{2r-2}\) lifts and is not excluded by (1). The high-source cap fails in general for the bare linear cat. No inverse-power mixing rate at arbitrary long times, positive lower bound on the original unmarked encounter cancellation, or fixed-coupling BGS/Sine limit is deduced.
