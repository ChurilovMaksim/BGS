# A fixed-strip, deck-equivariant nearby-cocycle obstruction to recovering the pinned microscopic law from absolute tensor channels

**Registry:** BGS-TRACE-1761. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**Scope.** This is a rigorously constructed NONNATIVE comparator, starting from the actual literal \(U_N=e^{iN\tau A_N}M_N\), \(\tau=10^{-80}\), exact Bloch cover and actual endpoint Weyl gauges. It preserves projective covariance, time consistency, uniform physical-twist analyticity on every fixed strip relative to the original cocycle, and \(o(1)\) differences of genuine conditional **absolute operator-norm** balanced moment channels on the full Heisenberg band, even for an increasing degree range or subexponentially small twist rectangles. Nevertheless the pin of the modified cocycle has all its eigenphases on the root lattice and cannot have Sine₂ local statistics. The modification is not the unchanged literal finite Fourier Hamiltonian: it is an additional \(N\)-dependent pulse, and the result is not a counterexample for the literal pinned spectrum, nor for relative entry-moment transfer, nor for the very long polynomial clocks. It strengthens the generic comparator obstruction in TRACE-504 which imposed no uniform analytic or derivative bounds. It also complements the separate weak-kick near-pin two-ended shadow obstruction.

## 1. Exact covariant analytic interpolation of an arbitrary bounded pin matrix

Use precisely the genuine ordinary Weyl cover of TRACE-522, in the notation \(x\in\mathbb T^2,\theta=Nx\in\mathbb T^2\), \(R=T^{\mathsf T}\), \(T=\left(\begin{smallmatrix}3&2\\4&3\end{smallmatrix}\right)\), \(J(h_1,h_2)=(-h_2,h_1)\). Write \(C_h(X)=W_{Jh}XW_{Jh}^{*}\); despite the central Weyl factors this is an ordinary representation of \((\mathbb Z/N)^2\) by conjugation. The exact native one-step map is \(B(x)=e^{i N\tau A(x)}M_N\), satisfying projective covariance \(B(x+h/N)=W_{Jh}B(x)W_{JRh}^*\) up to a scalar (equivalently the exact adjoint identity in TRACE-522). The cover coordinate \(\theta=Nx\) takes values on the real cover torus of side \(N\), and its class modulo 1 is the physical twist.

For an arbitrary Hermitian \(H_N\) with \(\|H_N\|\le\pi\), define the entire \(N\)-periodic cardinal functions
\[
 D_N(z)=N^{-1}\sum_{a=0}^{N-1}e(az/N),\qquad f_N(z)=D_N(z)D_N(-z),
\]
\[
 \Phi_N(z)=f_N(z_1)f_N(z_2),\qquad
 H_N(\theta)=\sum_{j\in(\mathbb Z/N)^2}\Phi_N(\theta-j)C_j(H_N).
\]
Here the notation \(H_N\) without argument denotes the prescribed pin matrix; \(e(t)=e^{2\pi it}\). For real \(t\), \(f_N(t)\ge0\), \(f_N(j)=\mathbf1_{j=0\bmod N}\), and \(\sum_{j=0}^{N-1}f_N(t-j)=1\) by finite orthogonality of the \(N\) Fourier modes. The product cardinal interpolation is thus Hermitian, of op norm at most \(\pi\) on the real slice, equal to the prescribed matrix at zero, and **exactly** \(H_N(\theta+h)=C_h(H_N(\theta))\) for integral \(h\) by reindexing \(j\). It respects the actual projective bundle and does not manufacture inconsistent fractional Weyls.

Uniform analytic bound: on \(|\Im z|\le b\), finite Parseval gives
\[
 \sum_{j=0}^{N-1}|D_N(z-j)|^2
       ={1\over N}\sum_{a=0}^{N-1}|e(az/N)|^2\le e^{4\pi b},
\]
and the same bound for \(D_N(-z+j)\). Cauchy–Schwarz yields \(\sum_j |f_N(z-j)|\le e^{4\pi b}\), hence
\[
             \sup_{|\Im \theta_i|\le b}\|H_N(\theta)\|\le \pi e^{8\pi b}.       \tag{1}
\]
All linear combinations are genuine finite entire matrices with ordinary \(N\)-periodic cover phases. Bound (1) is independent of \(N\) and of the pin eigenbasis, despite the possible wildly \(N\)-dependent pin matrix.

## 2. Add the pulse and round the pinned spectrum

Choose an integer \(L=L_N\to\infty\), \(L=o(\log N)\), e.g. \(L=\lfloor\log N/\log\log N\rfloor\) for large \(N\), and put
\[
 b_L(\theta)=\cos^{2L}(\pi\theta_1)\cos^{2L}(\pi\theta_2)\in[0,1],\quad
 \mu_L=\int_{\mathbb T^2}b_L=\left({{2L}\choose L}4^{-L}\right)^2\le {C\over1+L}.
\]
It has physical twist period 1 and Fourier indices \(\|\ell\|_\infty\le L\), with \(b_L(0)=1\). The elementary binomial bound follows, for example, by the Gaussian comparison \(\cos(\pi t)^{2L}\le e^{-c L\,\operatorname{dist}(t,\mathbb Z)^2}\). On \(|\Im \theta_i|\le b\) the analytic modulus of the product is at most \(\cosh(\pi b)^{4L}\le e^{4\pi b L}\).

Define the extra kick
\[
 B^\sharp(x)=E_N(Nx)B(x),\qquad E_N(\theta)=\exp\{i\,b_L(\theta)H_N(\theta)/N\}. \tag{2}
\]
It is genuinely unitary for real twists, is projectively covariant with exactly the original deck maps, and uses the same deterministic chronological products at every clock. By (1),
\[
 \sup_{|\Im\theta_i|\le b}\|E_N(\theta)-I\|\le C_b N^{-1}e^{4\pi bL}
                                  e^{C_b N^{-1}e^{4\pi bL}} = N^{-1+o(1)}   \tag{3}
\]
for every fixed \(b\). The same statement in any smaller fixed strip holds for every fixed derivative order by Cauchy. Thus the analytic perturbation is small even in fixed physical-twist analytic strip norms (not merely pointwise interpolation at the sampled twists). For the literal native one-step \(B(\theta/N)\) the uniform strip operator bound needed to multiply (3) follows directly from the finite Fourier generator and interaction-picture Duhamel, as in TRACE-1525 §1: the complex change of the generator is \(O_b(1/N)\), the exponent difference \(O_b(\tau)\), while the real flow is unitary. Consequently \(B^\sharp(\theta/N)-B(\theta/N)\) obeys (3) with fixed constants. No preservation of the unchanged Fourier support or literal one-step exponential form is claimed.

At pin \(B^\sharp(0)=e^{iH_N/N}U_N\). Given the actual spectral decomposition \(U_N=\sum_j e^{i\alpha_j}|v_j\rangle\langle v_j|\) (any orthonormal eigenbasis including degeneracies), take \(H_N\) diagonal in this basis, with eigenvalue equal to \(N\) times the shortest signed displacement of \(\alpha_j\) to its nearest \(2\pi/N\) multiple. It has \(\|H_N\|\le\pi\), commutes with \(U_N\), and makes every eigenvalue of \(B^\sharp(0)\) an exact \(N\)th root. The number of eigenphases still counted with multiplicity is \(N\).

After standard mean-spacing-one unfolding and an independent uniform origin, all points of the modified pinned process lie on one translate of \(\mathbb Z\), for each \(N\), including multiplicities. Choose two bounded disjoint open intervals whose differences lie in \((1/3,2/3)\), and nonzero nonnegative continuous functions supported strictly in those intervals. The bounded continuous point-measure functional
\[
 \Xi(\xi)=\bigl(1-e^{-\langle f,\xi\rangle}\bigr)
           \bigl(1-e^{-\langle g,\xi\rangle}\bigr)
\]
is identically zero for every such lattice process. Its expectation under Sine₂ is strictly positive, because the two-point correlation density \(1-(\sin(\pi(s-t))/(\pi(s-t)))^2\) is strictly positive in this separation range, so both positivity-supported intervals are jointly occupied with positive probability. This proves **failure even of weak pinned Sine₂ convergence** for the rounded comparison, with no uniform factorial-moment assumption.

## 3. Uniform middle-clock affine Fourier independence, including every deck

Let \(x\) be uniformly sampled from the actual finite compatible affine lift set \((R^m-I)x=h/N\) for fixed \(h\in(\mathbb Z/N)^2\), and put \(\theta=Nx\bmod1\). The uniform finite character average of \(e(k\cdot\theta)\) vanishes unless \(Nk\in \Lambda_m=(T^m-I)\mathbb Z^2\), in which case it is a scalar phase. This is the ordinary torus-covering orthogonality of TRACE-522. No assumption of invertibility modulo \(N\) is used. It also applies to the uniform full compatible \(\theta\)-grid by omitting the prefactor \(N\).

We claim that given integers \(K,L\ge1\) and any sufficiently large \(m\), all modes with \(\|k\|_\infty\le K\), \(0<\|\ell\|_\infty\le L\), and \(\min(j,m-j)\ge q\), where
\[
            q=\left\lceil C_0 \log(2N(K+L+2))\right\rceil,                  \tag{4}
\]
for a sufficiently large absolute \(C_0\), satisfy
\[
                         N(k+T^j\ell)\notin\Lambda_m.                      \tag{5}
\]
If the middle region is empty the assertion is vacuous. To prove it, suppose \(N(k+T^j\ell)=(T^m-I)n\) with \(n\in\mathbb Z^2\). Use the two real eigenforms \(u(v)=v_1+v_2/\sqrt2,\ s(v)=v_1-v_2/\sqrt2,\ \lambda=3+2\sqrt2\) so \(u(Tv)=\lambda u(v)\) and \(s(Tv)=\lambda^{-1}s(v)\). Then
\[
 |u(n)|\le C N(K\lambda^{-m}+L\lambda^{j-m}),\quad
 |s(n)|\le C N(K+L).
\]
For \(m\ge2q\), (4) makes the product of those bounds strictly below \(1/2\): indeed it is bounded by a fixed constant times \(N^2(K+L)^2(\lambda^{-m}+\lambda^{-q})\). Every nonzero integral \(n\) has \(|u(n)s(n)|=|2n_1^2-n_2^2|/2\ge1/2\) by irrationality of \(\sqrt2\). Hence \(n=0\) and \(k=-T^j\ell\). But the same arithmetic gives \(|u(\ell)|\ge c/L\) for nonzero \(\ell\), so \(|u(T^j\ell)|\ge c\lambda^q/L>C K\), again by (4). This proves (5). The same estimates with \(\ell=0,k\ne0\) show \(Nk\notin\Lambda_m\) for \(m\ge2q\). Thus for any trigonometric polynomial \(P\) supported in the \(K\)-square, in the central region,
\[
  \mathbb E[P(\theta)b_L(R^j\theta)]=\left(\int P\right)\mu_L,\qquad
  \mathbb E P(\theta)=\int P.                                               \tag{6}
\]
This holds separately uniformly in every affine deck \(h\); the only surviving Fourier term is the exact constant, including the endpoint phase. It is an exact two-frequency lattice argument, not an independence approximation for individual events.

## 4. Conditional occupation under arbitrary translated subexponential twist rectangles

Let \(I\) be any axis-parallel rectangle on the physical twist torus, with both side lengths at least \(0<w=w_N\le1\). Suppose \(N\le m\le b_*N\), \(b_*>1\) fixed, and \(\log(1/w)=o(N)\). Take \(\delta=w/N\) and \(K=\lceil N^4 w^{-3}\rceil\).

Use the nonnegative normalized periodic Fejér kernel \(\mathcal F_K(t)=K^{-1}|\sum_{a=0}^{K-1}e(at)|^2\) of frequency at most \(K-1\). Its mass at torus distance greater than \(\delta\) is bounded by \(C/(K\delta)\le C w^2/N^3=:\gamma\), since the denominator \(|\sin \pi t|\ge2\operatorname{dist}(t,\mathbb Z)\) and the numerator is at most one. For the product kernel write \(\Gamma=2\gamma\) for a bound on mass outside the \(\delta\)-square.

Let \(I^+\) denote the rectangle enlarged by \(\delta\) in each direction and \(I^-\) the rectangle trimmed likewise (if any side is the whole circle retain it). Define
\[
 P^+={1_{I^+} * \mathcal F_K^{\otimes2}\over 1-\Gamma},\qquad
 P^-={1_{I^-} * \mathcal F_K^{\otimes2}-\Gamma\over1-\Gamma}.
\]
Then \(P^+\ge1_I\ge P^-\): at a point in \(I\), all shifts within the \(\delta\)-square are in \(I^+\); at a point outside \(I\), those shifts stay outside \(I^-\). Boundary conventions at equality may be fixed half-open or absorbed in measure-zero kernel shifts. Inside \(I\) the lower bound is at most one since the convolution is at most one; outside \(I\) it is at most zero. Both are trigonometric polynomials of band \(K\). Their means are \((1+O(1/N))|I|\), uniformly even for tiny rectangles, since changing side lengths by \(2\delta\) gives relative \(O(1/N)\) distortion and \(\Gamma=O(w^2/N^3)\ll|I|/N\). The affine exact counting in (6) for the unmarked functions now gives \(\mathbb P(\theta\in I)=(1+O(1/N))|I|>0\). Here \(\log K=O(\log N+\log(1/w))=o(m)\) so \(q=o(m)\) in (4).

Because \(b_L\ge0\), the numerator of the conditional occupation at a central date is bounded by \(\mathbb E[P^+(\theta)b_L(R^j\theta)]\), exactly \(\mu_L\int P^+\) by (6). Dividing by the actual conditional probability gives
\[
 \mathbb E[b_L(R^j\theta)\mid\theta\in I]\le(1+O(1/N))\mu_L
               \quad(q\le j\le m-q).
\]
At either end use only \(0\le b_L\le1\). Thus
\[
 \boxed{\quad\mathbb E\left[\sum_{j=0}^{m-1} b_L(R^j\theta)\mid\theta\in I\right]
              \le C\bigl(m/L+\log(N/w)\bigr).\quad}                        \tag{7}
\]
Uniformly every deck \(h\), all such translated rectangles and \(N\le m\le b_*N\). In the unconditioned case each date has precisely the Haar bump mean by the small-frequency alias exclusion, and the endpoint loss in (7) is unnecessary. The same proof works directly on the full physical compatible set \(\Theta_m\); arbitrary consistent choices of representative lifts do not change the bump trajectory.

## 5. Genuine absolute tensor channels remain indistinguishable

For each actual compatible same-return endpoint, using the same representative and endpoint Weyl for both cocycles, let \(V_{m,h}(x)\) denote the original return and \(V^\sharp_{m,h}(x)\) the modified one. The unitary product telescope and the elementary skew-Hermitian exponential integral imply
\[
 \|V^\sharp_{m,h}(x)-V_{m,h}(x)\|\le{\pi\over N}
                                  \sum_{j=0}^{m-1}b_L(R^j\theta).
\]
For the balanced degree-\(r\) tensor representation \(\rho_r(V)=V^{\otimes r}\otimes\bar V^{\otimes r}\), a second unitary tensor telescope gives \(\|\rho_r(V^\sharp)-\rho_r(V)\|\le2r\|V^\sharp-V\|\). Averaging and (7) therefore prove the uniform actual-vs-modified conditional channel estimate
\[
 \boxed{\quad\left\|\mathbb E[\rho_r(V^\sharp_{m,h})-\rho_r(V_{m,h})
                  \mid\theta\in I]\right\|_{\rm op}
          \le C_{b_*}r\left(L^{-1}+{\log(N/w)\over N}\right).\quad}          \tag{8}
\]
This holds in the actual comparison gauge, separately each deck, as well as over the full compatible law (with any chosen common lift gauge). Multiplication by any unit-modulus base test function in the expectation leaves this bound valid, simply by the triangle inequality. For fixed \(r\), it tends to zero whenever \(\log(1/w)=o(N)\); growing \(r\) is permitted if \(r/L+r\log(N/w)/N\to0\). In particular all fixed-degree absolute moment-channel data over all subexponential rectangles on the Heisenberg band are asymptotically unchanged. A genuine Haar-twirl result of that type, if it existed for this family, would transfer to the modified family by (8), yet the modified pin could not have Sine₂.

**Boundaries.** The conclusion concerns absolute op-norm transfer, hence differences of matrix coefficients with unit test vectors or fibre-trace-norm-one insertions. It cannot imply a negligibly small error for unnormalized high trace moments, whose insertion trace norms grow with dimension, or uniformly relative individual Weingarten coefficients at scale \(N^{-r-|\pi|}\). It does not preserve the full fixed Fourier support, unchanged fixed physical Hamiltonian, action, or exact path amplitudes of the literal dynamics, and does not refute any argument using those exact properties. At clocks much longer than \(N L\), the simple pulse telescope is not small. No Haar channel claim for the actual literal pinned map is used in the proof. Instead this gives a structural separation: even strong natural **uniform analytic**, exact deck, fixed-strip and time-consistency hypotheses plus absolute conditional tensor channel limits are not enough to recover the pin at microscopic spacing. The missing ingredient must be quantitatively finer or use the exact finite support/phase correlations rather than only these stable estimates.

Native source locators: [TRACE-522 equivariant cover and Fourier trace](https://github.com/ChurilovMaksim/BGS/blob/55fa9da5d3592569ece1ffceb689dc223926c411/mathematics/fixed-map/physical_native_bloch_higher_moment_floor.md), [TRACE-504 older nonnative comparators](https://github.com/ChurilovMaksim/BGS/blob/55fa9da5d3592569ece1ffceb689dc223926c411/mathematics/fixed-map/physical_native_bloch_pinned_nonidentifiability.md), [TRACE-1525 fixed physical-twist strip estimate](https://github.com/ChurilovMaksim/BGS/blob/55fa9da5d3592569ece1ffceb689dc223926c411/mathematics/fixed-map/native_bloch_polynomial_nuclear_norm_spectral_gap_transfer.md), [TRACE-567 exponential conditioning regime](https://github.com/ChurilovMaksim/BGS/blob/55fa9da5d3592569ece1ffceb689dc223926c411/mathematics/fixed-map/physical_native_conditional_microscopy_exponential_twists.md). No claim that elementary interpolation or Fejér kernels are new; the novelty is the nearby surgery preserving the above **simultaneous native-cover conditional data** while forcing microscopic pinned lattice obstruction.
