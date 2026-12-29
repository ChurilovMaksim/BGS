# A phase-uniform gap on the whole two-positive-leg native holonomy space

Let \(H_N\) be the actual zero-twist fibre, \(N=41^n\), \(\tau=10^{-80}\), \(W_l=W_l(0)\) the true stable/unstable holonomy, \(Q_R=[-R,R]^2\cap\mathbb Z^2\), and \(K=1+10^{-62}\). The two legs below are **both positive**: \(T_l=W_l\otimes W_l\) on \(H_N\otimes H_N\), *not* \(W_l\otimes\overline W_l\), *not* its balanced adjoint on four legs. Write \(\operatorname{tr}_N=\operatorname{Tr}/N\) and \(\|A\|_{2,N}^2=\operatorname{tr}_N A^*A\).

**Theorem.** For the fixed finite \(b_*\) of `d77a9a9c` and all sufficiently large N there exists \(\delta>0\), independent of N, such that
\[
 \sup_{|a_l|\le1}\left\|\frac1{|Q_R|}\sum_{l\in Q_R} a_l W_l\otimes W_l\right\|_{\rm op}
                 \le 1-\delta,\qquad R=\lfloor b_*N^K\rfloor.                         \tag{1}
\]
The same bound holds on a **single reusable uniform list of \(O(\log N)\) distinct true winding labels**, all in \(Q_{R+32}\), with a possibly smaller fixed \(\delta\). In fact one can take the union of the clusters \(c+Q_{32}\) about suitable \(O(\log N)\) center labels c sampled from \(Q_R\). The supremum permits arbitrary phases chosen *after* examining the library, including an independent phase for every label. This is equivalent to a uniform bound away from one on \(\sup_{\|x\|=\|y\|=1}\mathbb E_l|\langle y,T_lx\rangle|\), since the individual phases may align the scalar matrix elements. Thus every input direction, not merely product vectors or a chosen charge class, incurs loss from a common output line.

For independent draws at each date from the same successful library or full box, deterministic label-wise phase/tolerance functions at the individual dates, and arbitrary fixed physical unitaries inserted between the draws (e.g. any actual native clock powers), the norm of the resulting **true two-positive averaged product** is at most \((1-\delta)^j\) after j draws. This follows by composing mean operators; a phase depending jointly on all draws need not factor and is not included in that product consequence. This also gives arbitrary prescribed inverse powers after \(O_D(\log N)\) pulses. This is a genuine unbalanced operator gap, insensitive to scalar recalibration. It is not a two-copy balanced Haar gap or an estimate of the zero-winding canonical form factor.

## 1. Literal fixed harmonics rule out an antiunitary in any base

The finite certificate of shifts is \(\mathcal K=Q_{32}\). From TRACE1253 §6 at all winding indices and arbitrary base \(\theta\), with \(b_l=P_s^B l\pmod1\),
\[
 W_{l+k}(\theta)=S_l(\theta)^* W_k(\theta+b_l) U_l(\theta),\quad
 W_0(\theta)=I.                                                                       \tag{2}
\]
This is the exact composition of the two stable legs and the two unstable legs separately, whose real fractional displacements have zero symplectic pairing on each same leaf. In particular it does not assert multiplication of two fixed-fibre loops.

Put \(z(k)=\int e(k\cdot x)d\nu(x)\), \(\nu=h_*\mathrm{area}\), \(hF=Lh\), \(B=L^{-T}=(3,2;4,3)\). For any fixed k,h, TRACE1308 yields uniformly on all actual fibres
\[
 \operatorname{tr}_N W_k(\theta)\longrightarrow z(k),\qquad
 \|W_k(\theta)W_h(\theta)-W_{k+h}(\theta)\|_{2,N}\longrightarrow0.                    \tag{3}
\]
Indeed each loop differs in normalized HS by \(o(1)\) from the translated positive anti-Wick quantization of the fixed continuous \(e(k\cdot h)\); its common pure phase tends to one for fixed k. The normalized trace is the translated uniform mesh mean, uniformly convergent to the integral. The anti-Wick product differs by \(o(1)\) in operator norm from that of the product symbol: writing the translated analysis isometry as C gives \(C^*M_f[CC^*,M_g]C\), and the TRACE1297 Gaussian overlap bound and uniform continuity give a vanishing Schur row/column sum, uniformly in the translated grid. All anti-Wicks are contractions; replacing the individual factors in normalized HS is legitimate. In particular (3) does not assume the physical loops commute at large winding radii.

The literal Fourier facts verified in TRACE1878 §1 (from the actual uniform first-response proof) are
\[
 z(7,0)\ne0,\qquad \Re z(0,1)\ne0,\quad \Im z(0,1)\ne0.                            \tag{4}
\]
The modulus at \((7,0)\) differs from \((441\pi/(10\sqrt2))\tau\) by \(<10^{-129}\). At \(e_2\) the actual first coefficient is, up to fixed sign and conjugation, \(\tau\pi e^{i\alpha_0}/(200\sqrt2)\) with complex error \(<10^{-129}\), \(\cos\alpha_0=-3/5,\ \sin\alpha_0=4/5\); both components therefore stay separated from zero at the prescribed **nonzero** coupling. Invariance of \(\nu\) under L and its inverse gives \(z(Bk)=z(k)\). Do not replace these true numbers by a generic assumption that inversion is broken.

Claim: there is no sequence of moving bases \(\theta_N\) and antiunitaries \(J_N\) in their fibres with
\[
 \max_{k\in\mathcal K}\inf_{|c|=1}\|J_N W_k(\theta_N) J_N^{-1}-c W_k(\theta_N)\|_{2,N}\to0 .    \tag{5}
\]
Take a subsequence so all finitely many optimal phases tend to \(c_k\). Antiunitary conjugation preserves multiplication and the normalized HS norm, and conjugates the trace. From (3), \(c_{k+h}=c_kc_h\) whenever all three labels are in \(\mathcal K\), since \(\|W_{k+h}\|_{2,N}=1\). Also \(c_0=1\) and \(\overline{z(k)}=c_k z(k)\). Induction along the two integer axes and partial sums inside the square gives \(c_k=e(k\cdot x_0)\) there for some \(x_0\in\mathbb T^2\). For each \(k\in\{(7,0),e_2,Be_2\}\), both k and Bk lie in the square (the largest coordinate is 28), \(z(Bk)=z(k)\ne0\). Hence \(e(((B-I)k)\cdot x_0)=1\). These three k generate the full lattice, since \(e_1=(7,0)-3Be_2+9e_2\). Thus \((B-I)^T x_0\) is integral. Explicitly both \(2x_{0,1}\) and \(2x_{0,2}\) are integral. Consequently \(c_{e_2}=\pm1\), contradicted by (4). This proves the claimed finite-label obstruction irrespective of any time covariance of J and without appealing to a long spectral gap or to a classification of compact subgroups.

## 2. Arbitrary singular inputs force an antiunitary transport

Let \(C_N\) denote a list of centers in the square such that its actual balanced one-copy channel \(\Phi_C(A)=\mathbb E_{c\in C_N} W_c A W_c^*\) contracts the traceless HS space by a uniform \(\rho<1\). The full square has this with \(\rho=1/8\) from `d77a9a9c` (1) at fixed \(b_*\); its successful logarithmic sample has \(\rho\le1/2\) there. With the full-square target distribution use all its indices; with the clustered target distribution use all pairs \((c,k)\), \(k\in\mathcal K\), with equal weights, making their labels distinct below. Suppose along a sequence phases and HS-unit input/output vectors x,y give output norm tending to one. We may choose phases of modulus one by the stated scalar duality and choose y as the unit direction of the mean output. The elementary deficit identity gives
\[
                  \mathbb E_l\|a_l (W_l\otimes W_l)x-y\|^2=o(1).                      \tag{6}
\]
For centers alone the same holds with their own phases: in the clustered case the zero shift has fixed positive proportion \(1/|\mathcal K|\); in the full-box case these are all labels.

Identify the two-positive vector by its coefficient matrix X in an orthonormal basis; the transformed matrix is \(W_l X W_l^{\mathsf T}\), with an ordinary transpose, not an adjoint, and \(\|X\|_{\rm HS}=\|Y\|_{\rm HS}=1\). Write \(D_X=(XX^*)^{1/2}, D_Y=(YY^*)^{1/2}\). The elementary rectangular modulus estimate \(\|D_Z-D_{Z'}\|_{\rm HS}^2\le2\|Z-Z'\|_{\rm HS}^2\) follows by Hermitian dilating Z and Z', taking absolute values, and applying the scalar Lipschitz bound for absolute value to each entry of the spectral double-sum identity; the square-root products are its diagonal blocks. Hence (6) on centers gives \(\mathbb E_c\|W_c D_X W_c^*-D_Y\|_{\rm HS}^2=o(1)\). Both moduli have HS norm one, so \(\|\Phi_C(D_X)\|_{\rm HS}\to1\). By \(\rho<1\) their scalar/traceless orthogonal split implies \(\|D_X-I/\sqrt N\|_{\rm HS}\to0\) (the scalar coefficient is real nonnegative); the same then holds for \(D_Y\) by the displayed center estimate and triangle inequality. Polar decompositions, extending partial isometries to unitaries in equal dimensions, give \(X=G/\sqrt N+o_{\rm HS}(1),\ Y=H'/\sqrt N+o_{\rm HS}(1)\) for unitaries G,H'.

Use the coordinate conjugation \(\mathsf k\) in the chosen orthonormal basis and put \(J=G\mathsf k, J'=H'\mathsf k\). Write \(d_{\rm pr}(P,Q)=\inf_{|c|=1}\|P-cQ\|_{2,N}\) for two antilinear maps with the same source and target; this is basis independent using the usual singular values. The previous reduction and (6) imply that \(d_{\rm pr}(W_l J W_l^{-1},J')\to0\) in mean square over the target label list. Indeed the matrix representing \(W_l J W_l^{-1}\) is \(W_l G W_l^T\) in this convention.

There is a center c with *all* \(c+k,\ k\in\mathcal K\), having defects \(o(1)\) along the sequence. In the full square first discard its fixed-width boundary of relative size \(o(1)\); the sum of the mean squared defects at the finitely many translates is \(o(1)\). For the cluster list average over c the sum of the same defects. Using (2) move all these tests to the single fibre at \(b_c\). Its two antiunitaries are \(J_c=U_c(0) J U_c(0)^{-1}\), \(J'_c=S_c(0) J' S_c(0)^{-1}\), and
\[
              d_{\rm pr}(W_k(b_c) J_c W_k(b_c)^{-1},J'_c)=o(1)\quad(k\in\mathcal K).
\]
Using \(k=0\) identifies the two antiunitaries projectively up to \(o(1)\), then multiplying on either side by isometries and absorbing unit scalars gives (5) for \(J_c\). This contradiction proves a positive uniform deficit for both alternatives. It is obtained by excluding every sequence of dimensions with vanishing deficit, so the resulting \(\delta\) does not deteriorate with N, although it can depend strongly on the fixed map. The argument does not assert that a vanishing first Fourier perturbation can be used instead of (4).

To realize the sparse distinct library, take e.g. the high-probability O(log N) sample of `d77a9a9c` (2) at any fixed success power. Two translated clusters overlap only when their centers differ by a label in \(Q_{64}\). A union bound over the \(O(\log^2N)\) pairs of distinct uniform centers costs \(O(|Q_{64}|\log^2N/|Q_R|)=o(1)\), so some successful sample has no collisions. Its entire uniform cluster union then realizes exactly the second distribution. The same library separately has a balanced one-copy HS contraction: its center channel has weight \(1/|\mathcal K|\) and contraction \(\rho\), and every other conjugation has norm one on the traceless space, giving \(1-(1-\rho)/|\mathcal K|\). No such thinning is claimed for a completely arbitrary set of unclustered high-winding labels.

## 3. Finite normalization check and scope

There is a distinct check at the *literal* finite \(N=41\) on the complete residue square \(Q_{20}\). The phased bare holonomies there are the ordinary complete Weyl system, modulo unit scalars and a bijective winding relabeling. On the two-positive space, use midpoint and difference coordinates \(((i+j)/2,j-i)\) in the odd finite ring: the doubled elementary shift translates the midpoint, the doubled clock multiplies it by \(e(2x/N)\), and the difference is unchanged. The resulting matrices are N identical copies of the single system relabeled by invertible doubling. By Weyl orthogonality the ordinary HS norm on each copy of the phase-weighted mean is at most \(N^{-1/2}\), for *any* choices \(|a_l|\le1\). At the literal coupling, true two-leaf Duhamel comparison with each phased bare loop costs at most \(10^4\tau|l|_\infty\) in operator norm: TRACE1253 (2)–(3), the actual finite Hamiltonian absolute coefficient sum \(<3\), frequency 1-norm \(\le9\), eigenprojection norms \(<2\), and the two summable geometric tails give this loose constant. Tensorizing costs at most twice this. Thus at this actual finite box the full projective unbalanced norm is \(\le1/\sqrt{41}+4\cdot10^5\tau<4/25\). This finite Weyl calculation is not the reason for the asymptotic fixed-coupling bound, in which \(N\tau\) diverges.

The older unbalanced affine subgroups (e.g. TRACE1988), stationary exact sectors (TRACE1804 and companions), and the balanced collision-template/mesoscopic results TRACE1849–1854 concern different ensembles, sectors, or winding scales. Here the actual averaging is over ordinary stable/unstable loops at the distinguished fibre and all projective phases are permitted. No full collective four-leg near-unit exclusion, physical Heisenberg-clock scalar asymptotic or canonical value follows from (1).
