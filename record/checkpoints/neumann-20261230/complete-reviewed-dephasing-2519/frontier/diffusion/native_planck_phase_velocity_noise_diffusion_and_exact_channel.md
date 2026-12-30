# The physical centered Planck noise: actual spectral velocities, all-time quadratic variations and finite-time level repulsion

**Scope.** Begin at the original simple physical unitary (in particular the \(41\)-power tower by TRACE1005). Perturb with the actual smooth coherent-overlap covariance, with the *entire* scalar field removed. The tangent at translation zero is unmarked and has a quantitative Wasserstein speed even modulo common rotations. The associated determinant-preserving diffusion has positive mean-spacing quadratic variation for *every* eigenphase, positive total off-diagonal coupling at *every* eigenstate, an explicitly diagonalizable averaged adjoint channel and, at each fixed dimension and positive noise time, the true unitary level-repulsion **exponents of all orders**. This last assertion is not uniform in dimension. Neither auxiliary noise time nor late clock averaging is identified with the original frozen spectrum. No Dyson-closed angle process, native BGS law, uniform neighbouring-gap repulsion, or lower bound for macroscopic finite-time displacement is claimed.

## 1. The actual covariance and its true global symbol

Take odd \(N\ge3\), \(e(u)=\exp(2\pi i u)\), \(W_{a,b}f(j)=e(b(j+a/2)/N)f(j+a)\), with integer representatives (individual scalar conventions do not matter), \(g(j)=c_N\sum_h\exp[-\pi(j+Nh)^2/N]\), \(\|g\|=1\). As in TRACE556 and the exact centered-contact result ecaddfeff, \(g_x=W_xg,\ E_x=|g_x\rangle\langle g_x|/N,\ B_{xy}=|\langle g_x,g_y\rangle|^2,\ C=B-N^{-1}{\bf1}{\bf1}^*\). Set \(B_\alpha=\sum_x(C^{1/2})_{x\alpha}E_x\), taking the real symmetric square root, \(H_z=\sum_\alpha \xi_\alpha B_\alpha\) for independent real standard Gaussians. These are Hermitian traceless matrices; the field in frame coordinates has covariance precisely \(C\). Put \(G_d=\langle g,W_dg\rangle,\ q_d=|G_d|^4\) for \(d\ne0,\ q_0=0\). There is no assumption of independent Weyl coefficients when imposing Hermitian reality.

For every matrix \(A\), ordinary (unnormalized) trace,
\[
 {\bf E}|\operatorname{Tr}(A^*H_z)|^2
   ={1\over N}\sum_d q_d|\operatorname{Tr}(W_d^*A)|^2,\qquad
 \sum_\alpha B_\alpha A B_\alpha
   ={1\over N}\sum_d q_d W_d A W_d^* .                                      \tag{1}
\]
Indeed the Weyls \(W_d/\sqrt N\) are Hilbert--Schmidt orthonormal, and the rank-one ambiguity identity \(N^{-1}\sum_x |G_x|^2e(\omega(d,x)/N)=|G_d|^2\) diagonalizes the translation covariance, exactly as for ecaddfeff (1), with \(A\) replacing \(U^m\). The second identity follows by entrywise polarization of the first, using \(H_z=H_z^*\). In particular \(\sum B_\alpha^2=\sigma_N^2 I,\ \sigma_N^2=N^{-1}\sum_d q_d\).

Here the symbol is **strictly** positive in every traceless direction, not just on a fixed Planck box. Up to harmless phases its ambiguity is \(F(a,b)/F(0,0)\), with
\[
 F(a,b)=\sum_{k,l\in\mathbb Z}(-1)^{bk+al+Nkl}
       \exp\{-\pi[(a+Nk)^2+(b+Nl)^2]/(2N)\}.
\]
To see this, expand both periodizations, unfold the first position to an integer \(j\), and group the relative image \(a+Nk\). Completing the square leaves a Gaussian centred at \(-(a+Nk)/2\); the Weyl phase contributes \((-1)^{bk}\). Poisson summation in \(j\) gives the other two signs and the shifted dual Gaussian. For centered \(|a|,|b|\le(N-1)/2\), the noncentral one-dimensional absolute terms relative to the central one sum to at most
\[
 \sum_{j\ge1}e^{-\pi[Nj(j-1)+j]/2}+\sum_{j\ge1}e^{-\pi N j^2/2}<0.22 .
\]
This follows using first terms \(e^{-\pi/2},e^{-3\pi/2}\) and successive ratios at most \(e^{-7\pi/2},e^{-9\pi/2}\) for \(N\ge3\). The two-dimensional relative tail is therefore below \(1.22^2-1<1/2\). Thus \(|G_d|\asymp e^{-\pi |d|^2/(2N)}\) globally, and
\[
 q_{\min}:=\min_{d\ne0}q_d\asymp e^{-\pi (N-1)^2/N}>0.                    \tag{2}
\]
Inside \(|a|,|b|\le N/4\) the relative image error is exponentially small, and outside it both unshifted and true fourth powers are \(O(e^{-cN})\). Extending the unshifted Gaussian to all of \(\mathbb Z^2\) and applying Poisson in each variable gives uniformly in centered \(u\)
\[
 \sum_d |G_d|^4 e(\omega(d,u)/N)
       ={N\over2}e^{-\pi |u|^2/(2N)}+O(Ne^{-cN}),\qquad
 \sigma_N^2=\tfrac12-\tfrac1N+O(e^{-cN}).                                 \tag{3}
\]
Polynomial prefactors in the discarded tails are absorbed by decreasing \(c>0\). No estimate here uses primality.

## 2. Unshifted static tangent, including the unlabelled configuration modulo rotation

For any orthonormal basis \((\phi_j)\) put
\[
 H_{jk}=\sum_d q_d\langle\phi_j,W_d\phi_j\rangle
             \overline{\langle\phi_k,W_d\phi_k\rangle},\qquad
 L_{jk}=\sum_\alpha|\langle\phi_j,B_\alpha\phi_k\rangle|^2
        ={1\over N}\sum_d q_d|\langle\phi_j,W_d\phi_k\rangle|^2 .           \tag{4}
\]
\(H\) is real symmetric positive semidefinite by pairing \(d,-d\), \(H{\bf1}=0,\ H_{jj}=N L_{jj}\). Uniformly over every basis and all sufficiently large odd levels,
\[
 H_{jj}\ge c_*>0,\qquad \sum_k L_{jk}=\sigma_N^2,\qquad
                   \sum_{k\ne j}L_{jk}\ge c_0>0 .                          \tag{5}
\]
For the first part take a lattice square \(S\) of \((2+o(1))N\) Weyl displacements. The Gram-square sum of the vectors \(W_v\phi_j\) is at least \(|S|^2/N\) by trace Cauchy. Subtract the \(|S|\) self-pairs, control each difference multiplicity by \(|S|\), and use the fixed positive minimum of \(q_d\) on \((S-S)\setminus0\) supplied by (2)'s pointwise proof. This is the single-pure-state Welch floor of ecaddfeff, not a new random-eigenstate assertion. The row identity follows by completeness. To prove the off-diagonal lower bound, for two unitaries \(T,S\) with \(TS=e^{i\beta}ST\), approximate each action on a unit vector \(\phi\) by its closest scalar action. The commutator triangle gives
\[
 |1-e^{i\beta}|\le 2\|(T-z)\phi\|+2\|(S-w)\phi\|
 \le4\sqrt{(1-|\langle T\rangle_\phi|^2)+(1-|\langle S\rangle_\phi|^2)}.
\]
Use the two squares of half-side \(0.02\sqrt N\) centered at \((0.5\sqrt N,0)\) and \((0,0.5\sqrt N)\). For every point from each square their symplectic product in absolute value divided by \(N\) lies in \([.22,.28]\). Each square contains \(\asymp N\) lattice points with \(q_d\) uniformly positive. Average the last inequality squared over all cross pairs. It follows that \(N^{-1}\sum_d q_d(1-|\langle\phi,W_d\phi\rangle|^2)\ge c_0\), which is the left side in (5).

Start at the actual simple \(U\phi_j=e^{i\varphi_j}\phi_j\), and let \(V(t)=e^{itH_z/\sqrt N}U\). The unfolded velocities \(v_j=(N/2\pi)\varphi'_j(0)\) are centered jointly **real** Gaussian, with
\[
 v_j={\sqrt N\over2\pi}\langle\phi_j,H_z\phi_j\rangle,\quad
      \operatorname{Cov}(v_i,v_j)={H_{ij}\over4\pi^2},\quad \sum_jv_j=0.    \tag{6}
\]
This follows by simple eigenvalue differentiation and (1). Thus \(s_j=({\bf E}v_j^2)^{1/2}\ge\sqrt{c_*}/(2\pi)\) for every state at the actual initial clock, not a translation density.

For normalized empirical phase measures on the circle of circumference \(N\), let \(d_p\) be their Wasserstein \(p\)-distance minimized over a common rotation of one configuration. At fixed simple \(N\), before different particles meet, optimal matching near the identity is the nearest individual matching. More precisely in the equal-weight minimum over permutations, permutations not arising from a rotation preserving the base configuration have a strictly positive cost at \(t=0\); compactness and finiteness exclude them for small \(t\). Compose with any such stabilizing rotation to reduce the remaining choice to near identity. Its angle must be \(O(|t|)\) if it attains the \(O(|t|)\) minimum, so dividing the ordinary local displacements by \(t\) gives
\[
 S_1=\lim_{t\to0}{d_1\over |t|}=\inf_c{1\over N}\sum_j|v_j-c|
       \ \ge {1\over2N}\sum_j |v_j|,\qquad
 S_2^2=\lim_{t\to0}{d_2^2\over t^2}={1\over N}\sum_jv_j^2 .              \tag{7}
\]
The lower bound uses \(|c|=|N^{-1}\sum(c-v_j)|\le N^{-1}\sum|v_j-c|\). In particular the entire rotation quotient cannot remove the microscopic tangent. More quantitatively for arbitrary fixed nonnegative \(w_j,\sum w_j=1\),
\[
 {\bf P}(\sum w_j |v_j|\le x\sum w_j s_j)\le Cx\quad(0<x\le1).
\]
Indeed with weights proportional to \(w_js_j\), Jensen applied to the exponential bounds the Laplace transform by \({\bf E}e^{-s|Z|}\le C/(1+s)\), \(Z\) one standard real normal, irrespective of correlations; take \(s=1/x\). Consequently \({\bf P}(S_1\le x)\le C' x\) for all large odd \(N\). Moreover \(4\pi^2 N S_2^2/\operatorname{Tr}H\) has exact Laplace transform \(\det(I+2sH/\operatorname{Tr}H)^{-1/2}\) in the parameter \(s\). These are tangent statements; the interval of single-label matching may shrink with dimension.

## 3. The actual colored diffusion and its exact adjoint spectrum

Independently refresh the same microscopic noise in continuous auxiliary time:
\[
 dU_t={i\over\sqrt N}\sum_\alpha B_\alpha U_t\circ db_{\alpha,t},
                   \qquad U_0=U .
\]
This Stratonovich equation preserves unitarity and determinant by the chain rule. At first stop at any proper simple-eigenphase chart and take radian lifts. With the fields (4) evaluated on the *moving* eigenvectors, the Itô equation is
\[
 d\varphi_j={1\over\sqrt N}\sum_\alpha
    \langle\phi_j,B_\alpha\phi_j\rangle\,db_{\alpha,t}
    +{1\over2N}\sum_{k\ne j}L_{jk}\cot[(\varphi_j-\varphi_k)/2]\,dt.         \tag{8}
\]
Indeed along \(e^{isB}M\), \(\varphi'_j=B_{jj}\) and the standard simple root differentiation gives \(\varphi_j''=\sum_{k\ne j}|B_{jk}|^2\cot[(\varphi_j-\varphi_k)/2]\): differentiating \(M(s)\phi_j(s)=\lambda_j(s)\phi_j(s)\) twice gives \(\lambda_j''=-\lambda_j(B^2)_{jj}-2\sum_{k\ne j}\lambda_j\lambda_k|B_{jk}|^2/(\lambda_j-\lambda_k)\); the diagonal square cancels in \((\log\lambda_j)''\). Thus pathwise
\[
 d[N\varphi_i/(2\pi),N\varphi_j/(2\pi)]_t={H_{ij}(t)\over4\pi^2}\,dt.      \tag{9}
\]
Every diagonal bracket accumulates at speed at least \(c_*/(4\pi^2)\), and every repulsion row has off-diagonal total at least \(c_0\). These are genuinely evolving, generally nonisotropic coefficients, not time-averaged frozen eigenvectors. Bracket growth is not an endpoint displacement bound. Formulae (8)--(9) are unconditional stopped identities; §4 removes the stop for each fixed simple odd level.

On the other hand
\[
 {\bf E}(U_t^*W_eU_t)=e^{-t\gamma_N(e)}U^*W_eU,\quad
 \gamma_N(e)={1\over N^2}\sum_d q_d[1-\cos(2\pi\omega(d,e)/N)]
    ={1-e^{-\pi |e|^2/(2N)}\over2N}+O(e^{-cN}).                            \tag{10}
\]
Twice differentiating conjugation along each field gives \(N^{-1}(\sum B_\alpha A B_\alpha-\sigma_N^2 A)\) as the generator on \(A\); (1), Weyl commutation and (3) give (10). In particular the true adjoint gap on traceless matrices is \(\min_{e\ne0}\gamma_N(e)\sim\pi/(4N^2)\). It is **not** claimed to be the spectral gap on all representations.

## 4. Positive-time all-order local repulsion at fixed dimension; no collision

For each fixed odd \(N\), at every \(t\ge a>0\), the law of \(U_t\), **on rotation-invariant observations**, is comparable above and below to Haar \(U(N)\), with positive finite constants depending on \(N,a\), not on the initial unitary. This says nothing uniform as \(N\) increases. Here is a proof to make the noncollision step independent of any unverified codimension hypothesis.

Multiply \(U_t\) by an independent scalar Brownian phase \(\exp(i\sqrt{q_{\min}}\,b_t/N)\). Collision and every rotation-invariant observable are unchanged. In a real trace-orthonormal Hermitian basis the augmented noise covariance, before the common \(1/N\) clock factor, is now at least \(q_{\min}I\) by (1),(2); the added direction is \(I/\sqrt N\). Hence its generator splits into the normalized bi-invariant unitary heat generator with coefficient \(q_{\min}\), plus a nonnegative sum of invariant squares. Its law is the convolution of the residual process with independent isotropic unitary Brownian heat at time \(q_{\min}t\), and right multiplication by \(U\): indeed multiplying independent residual and isotropic processes differentiates to their sum of generators, since the isotropic directions remain isotropic under conjugation by every residual matrix. The resulting smooth linear matrix SDE has unique law.

For completeness the normalized isotropic heat at positive time \(s\) has a continuous density uniformly bounded above and strictly away from zero at each fixed \(N,s\). In the notation of TRACE2460 §2, the central Fourier coefficients on the unitary characters \(\chi_\lambda\), indexed by \(\lambda_1\ge\cdots\ge\lambda_N\in\mathbb Z\), are \(d_\lambda e^{-s\kappa_\lambda}\), where
\[
 d_\lambda=\prod_{i<j}{\lambda_i-\lambda_j+j-i\over j-i},\qquad
 \kappa_\lambda={\sum_i(\lambda_i^2+(N+1-2i)\lambda_i)\over2N}
       \ge {|\lambda|^2\over2N}.
\]
These follow by the radial alternant/Doob calculation in that source and confluence at the identity; the inequality follows from \(\sum_{i<j}(\lambda_i-\lambda_j)\ge0\). Weyl orthogonality and density of symmetric Laurent polynomials identify the central heat density as \(\sum_\lambda d_\lambda e^{-s\kappa_\lambda}\overline{\chi_\lambda}\): it converges absolutely by the displayed polynomial dimension and \(|\chi_\lambda|\le d_\lambda\). This central density is real analytic in the eigenangles, as may be seen by the determinant twist \(\chi_\lambda(z)=(\prod_jz_j)^{\lambda_N}s_{\lambda-\lambda_N{\bf1}}(z)\); the latter Schur polynomial has nonnegative coefficients summing to \(d_\lambda\) and total degree at most \(C_N|\lambda|\). On every fixed complex strip its growth is at most \(d_\lambda e^{C_{N,\mathrm{strip}}|\lambda|}\) and the Gaussian series still converges locally uniformly. A nonzero real-analytic function on the angle torus vanishes on a Lebesgue-null set (apply the one-variable identity property and induction on coordinates); Haar angle density is absolutely continuous. The nonnegative heat density at \(s/2\) is therefore positive Haar-almost-everywhere. Its convolution with itself is continuous and *strictly positive at every group element*, since for any translation the two factors are both positive almost everywhere. Compactness gives a positive minimum and finite maximum at \(s=q_{\min}a\); further convolution preserves these bounds for all \(t\ge a\). An independent uniform final rotation may be inserted before examining a specified observation window.

Consequently, for \(2\le k\le N\) and \(\rho\downarrow0\) in radians,
\[
 \begin{split}
 {\bf P}(\text{some arc of length }\rho\text{ contains at least }k
              \text{ phases of }U_t)&\asymp_{N,a,k}\rho^{k^2-1},\\
 {\bf P}(\text{a uniform independent origin arc of length }\rho
              \text{ contains at least }k)&\asymp_{N,a,k}\rho^{k^2}.
 \end{split}                                                               \tag{11}
\]
For Haar this follows directly from \(\prod_{i<j}|e^{i\theta_i}-e^{i\theta_j}|^2\). For any indicated \(k\) labels in a fixed arc there are \(k\) coordinates of width \(\rho\) and \(k(k-1)\) small Vandermonde powers. With arbitrary arc anchor one point and integrate only \(k-1\) close others. Sum finitely many choices for the upper bounds. For the lower bounds choose \(k\) intervals or relative intervals separated by fixed fractions of \(\rho\) inside the arc and put the remaining points in mutually separated macroscopic sets away from the cluster; for arbitrary arc the anchor ranges over a fixed positive interval. This also covers \(k=N\). For a random origin the fixed-matrix conditional probability is rotation-invariant, so the comparison applies without discarding the fixed determinant.

Finally the sample paths are almost surely Hölder of any exponent \(\beta<1/2\) on each fixed compact time interval: entrywise the Itô drift is bounded and martingale increments have \(p\)-moments at most \(C_{N,p}|t-s|^{p/2}\) by bounded instantaneous brackets (equivalently, the exponential martingale bound gives Gaussian tails); take large \(p\) and the elementary dyadic continuity argument. Use a mesh of width \(\rho^{5/2}\) on \([a,T]\) and take \(\beta>2/5\). A collision anywhere forces two phases within \(O(\rho)\) at a mesh site for all sufficiently small \(\rho\) on that path: the matrix distance is \(o(\rho)\), and normal eigenvalues match with maximum distance at most the Hilbert--Schmidt distance (diagonalize both, the squared overlaps are doubly stochastic, then use a permutation term in their convex decomposition). The mesh event has probability \(O_{N,a,T}(\rho^{-5/2}\rho^3)=o(1)\) by (11). Countably many compact intervals cover all positive times; the initial simple matrix therefore never collides almost surely. This is a fixed-\(N\) statement unaffected by the exponential deterioration in (2), and proves that the angular brackets (9) apply throughout along continuous lifts.

**Sharp scope adversaries.** For the two position states \(|0\rangle,|h\rangle,\ h=(N-1)/2\), their \(L_{0h}\) receives only Weyls of displacement \(\pm h\), so (2)'s pointwise estimate gives \(L_{0h}\le C e^{-cN}\). For the orthogonal cat vectors \((|0\rangle\pm|h\rangle)/\sqrt2\), the difference of their projectors equals \(|0\rangle\langle h|+|h\rangle\langle0|\), supported on the same distant shifts in (1). The difference of their unfolded velocities has variance \(\le CN e^{-cN}\) despite the individual floor (6). Either pair may be made adjacent in a comparator simple spectrum with arbitrary phases: no basis-independent, dimension-uniform neighbouring-pair coupling or covariance lower bound follows. This does not claim these comparator eigenvectors occur in the actual initial eigenbasis.

**Prior scope.** TRACE556, FM013 §5 and ecaddfeff supply the actual Gabor frame and the pure-state Welch constituent. TRACE1005 supplies initial tower simplicity; TRACE2460 §2 supplies the normalized isotropic radial calculation, not any colored-noise conclusion. Unlike the same-static-mark time-pinching obstruction, (8)--(11) concern independently refreshed native colored fields; (7) concerns unlabelled tangent geometry without a mark or a translated clock. No full stochastic formalization is implied by finite arithmetic checks.
