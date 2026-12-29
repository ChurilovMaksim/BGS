# Full unweighted counting tomography from charged-primitive cardinality, with a negative native gap shell

Use only the original odd native tower \(N=41^n\), zero characteristic, \(\tau=10^{-80}\), the actual full W6 Euler factors and the sole common origin \(x\) uniform on the unfolded circle of length \(N\). The result is not obtained by independent randomization of any orbit or by a selected path model. Take fixed compactly supported integer step masks \(g_i\), \(1\le i\le s\), with jumps \(c_{v,i}\) at their distinct endpoints. Assume that the jump vectors \(c_v=(c_{v,i})_i\) span \(\mathbb R^s\); disjoint nonempty intervals, including adjacent intervals, satisfy this condition. Let \(C(x)=(\sum_j g_i(u_j-x))_i\) be the actual integer vector of spectral counts, \(\Lambda_i=\int g_i\). Put \(a=e^{-\ell}\), with \(\ell=\ell_N\ge N^2\); there is no upper cutoff on \(\ell\).

For each mask use precisely the two-radius multipliers, coefficients, and genuine all-lap primitive phases \(v_{\gamma,i}(x;\varphi)\) of the native unmatched-charge parity theorem (source SHA 0ffa11bafbcb1fc343fbe2af31f106991073650443d17114a24f3e4e2891d1b9). We specify the construction. Write \(h_m=2e^{-am/N}-e^{-2am/N}\), \(A_{m,i}=h_mN^{-1}\int g_i(y)e^{-2\pi imy/N}dy\); for a primitive \(\gamma\) of period \(d\) and its full physical monodromy \(T_\gamma\),
\[
 v_{\gamma,i}(x;\varphi)
 =2\pi\operatorname{Re}\sum_{r\ge1}d A_{rd,i}\operatorname{Tr}(T_\gamma^r)
               e^{-2\pi i rd x/N}e^{ir\varphi}.
\]
For \(\theta\in[-1,1]^s\) put \(v_{\gamma,\theta}=\sum_i\theta_i v_{\gamma,i}\) and \(b_{\gamma,\theta}=\int e^{iv_{\gamma,\theta}(x;\varphi)}\,d\varphi/(2\pi)\), integrated over the orbit marker circle. The complete marker and the real count-channel coefficients are
\[
 \begin{split}
 \mathcal E_\theta(z,x)
  &=\lim_{D\to\infty}\prod_{d_\gamma\le D}
       [b_{\gamma,\theta}+z(e^{iv_{\gamma,\theta}(x;0)}-b_{\gamma,\theta})],
       \qquad B_j(\theta,x)=[z^j]\mathcal E_\theta(z,x),\\
 D_{j,n}(x)&=2^{-s}\int_{[-1,1]^s}
       e^{i\pi\theta\cdot(\Lambda-n)} B_j(\theta,x)\,d\theta ,
       \quad n\in\mathbb Z^s,\quad j\ge0 .
 \end{split}\tag{1}
\]
Here \(j\) counts distinct primitives carrying nonzero net angular charge; repeated laps retain their true charges. Fourier inversion in \(\theta\) reads the *unweighted physical* count, not a phase-averaged operator. Reality follows by changing \(\theta\) to \(-\theta\).

Write
\[
 Q=\tfrac14\sum_v c_v c_v^T,\quad
 r(\theta)=\sqrt{\theta^T Q\theta},\quad u_j=\sqrt{j/(2\ell)},\quad
 K_I(k)=2^{-s}\int_{[-1,1]^s}{\bf1}_{r(\theta)\in I}
                           e^{i\pi\theta\cdot k}\,d\theta.                  \tag{2}
\]
These real, even kernels depend only on the classical jump vectors and the cardinality interval \(I\subset[0,\infty)\), not any eigenangle. Endpoints of \(I\) can be included or excluded; the estimates below are uniform over all such intervals, including unbounded intervals. Put \(D_{I,n}=\sum_{j:u_j\in I}D_{j,n}\). This is an unrestricted signed sum over all actual Euler histories at these cardinalities.

**Theorem (full counting-channel resolution).** Uniformly in \(I,J\),
\[
 \begin{split}
 &\int \sup_{n\in\mathbb Z^s}
      |D_{I,n}(x)-K_I(C(x)-n)|\,\frac{dx}{N}
                  \le C_g(\ell^{-1/2}+a),\\
 &\int\sum_{n\in\mathbb Z^s}|D_{I,n}(x)-K_I(C(x)-n)|^2\,\frac{dx}{N}
                  \le C_g(\ell^{-1/2}+a),\\
 &\sup_x\left|\sum_{n\in\mathbb Z^s}D_{I,n}(x)D_{J,n}(x)
                   -K_{I\cap J}(0)\right|\le C_g\ell^{-1/2}.
 \end{split}\tag{3}
\]
The complete interval has \(K_{[0,\infty)}(k)={\bf1}_{k=0}\) on \(\mathbb Z^s\), so this recovers the *entire actual vector* of count outcomes. Chirality or reality of a single-orbit neutral factor is not assumed. The Gram identity gives an **absolute** deterministic overlap for any two signed physical cardinality shells, at every origin; the square is taken after all microscopic cancellations in each count channel. There is no auxiliary distribution of origin or operator in the sum over integer count labels.

**Explicit genuine signed value and gap obstruction.** For one interval of fixed length \(L>0\), use the simpler coordinate \(v_j=\sqrt{j/\ell}\), i.e. multiply both sides of the radial window by \(\sqrt2\) in (2). In this coordinate \(r(\theta)\) becomes \(|\theta|\), and we use \(D^\circ_{[A,B],n}\) to denote the shell \(A\le v_j\le B\), \(0\le A<B\le1\). Its kernel is
\[
  K^\circ_{[A,B]}(k)=\int_A^B\cos(\pi r k)\,dr,\qquad
  K^\circ_{[1/2,1]}(1)=-1/\pi.                                             \tag{4}
\]
For the actual count \(C=C_{[0,L)}\), the entire signed shell with \(\ell/4\le j\le\ell\) and the one-step-offset readout \(n=C(x)+1\) therefore converges in absolute \(L^1\) to **\(-1/\pi\)**. Its complementary lower shell has limit \(+1/\pi\) at that offset; the full wrong-count channel is zero in the sharp limit. At the same time the total squared count-channel mass of the upper shell tends to \(1/2\) uniformly in \(x\), and its Gram overlap with the lower shell tends to zero. This is a true explicitly evaluated negative integrated channel of the immutable data. The label is re-centered at the observed spectral count in this exact value; it is not misidentified as the probability of one point.

There is also a negative result for a **fixed** readout, without re-centering or conditioning:
\[
 \limsup_N\int D^\circ_{[1/2,1],\,1}(x)\,\frac{dx}{N}
        \ \le\ -\frac{1-L}{\pi}+\frac L2<0
       \qquad\left(0<L<\frac{2}{\pi+2}\right).                            \tag{5}
\]
In fact on the unweighted *void* event its contribution integrates to
\(-\mathbb P(C=0)/\pi+O_g(\ell^{-1/2}+a)\), while on the complement the absolute kernel is at most \(1/2\). The exact one-body intensity gives \(\mathbb P(C=0)\ge1-L\). This proves (5), even though the sum of *all* cardinalities for the same \(n=1\) is nonnegative in the sharp limit. For example take \(L=1/4,\ell=N^2\): this is a strictly negative complete physical subtotal with between \(N^2/4\) and \(N^2\) distinct charged primitives, summed over all repeat charges, origin, and temporal harmonics. A relative or unsigned estimate would not give this sign.

**Tomography from one void expansion.** In the one-interval case no further count-channel coefficients beyond \(D_{j,0}\) are needed to recover *all* occupancies. For every integer \(n\ge0\),
\[
 \int\left|
 (2-{\bf1}_{n=0})\sum_{j\ge0}\cos(\pi n\sqrt{j/\ell})D_{j,0}(x)
            -{\bf1}_{C(x)=n}\right|\frac{dx}{N}
        \le C_L\big((1+n)\ell^{-1/2}+a\big).                              \tag{6}
\]
For example choosing \(\ell=N^6\) gives \(o(1)\) error summed over **all** \(0\le n\le N\). Thus every bounded count statistic, including a dimension-dependent subset of the admissible integers, is recovered from a *single* genuine signed void Euler sequence with no extra phase labels. This statement does not calculate the unknown common-origin frequency of a fixed void or a fixed occupancy: the uncentered sector in (3) is the explicit Fourier kernel applied to the actual count distribution, not a proof of its convergence to any chosen process.

## 1. Uniform control of the signed Taylor sequence, including small count frequencies

Write \(C_a\) for the two-radius regularization of the \(s\) count fields, \(\Phi=\pi\theta\cdot(C_a-\Lambda)\), and \(S=\pi^2\sum_{m\ge1}m|\sum_i\theta_i A_{m,i}|^2\). On each fixed compact disk in \(z\) the native all-lap calculation of the parity theorem gives, for large \(N\),
\[
 \mathcal E_\theta(z,x)=\exp\{iz\Phi+(z^2-1)S+R(z,\theta,x)\},
 \quad \sup |R|\le C_{g,R_0}\log^2(2N)/N^2,\quad
 \mathcal E_\theta(1,x)=e^{i\Phi}\ {\rm exactly}.                          \tag{7}
\]
The uniformity in \(\theta\) is important: the linear, neutral-square, doubled-square, and third-power bounds in its proof apply to the real step mask \(g_\theta=\sum_i\theta_i g_i\) with all needed absolute bounds controlled by the fixed sum of the \(s\) masks' norms and jumps. No integer restriction on \(g_\theta\) was used until the *later* passage to parity there. All periods and complete repeats are included, and the same-charge input is TRACE1879 §1 (via TRACE1229, TRACE1237 and TRACE1249), not a phase-independence assumption. Local uniform ordering for the original product and its Taylor coefficients is inherited in this compact family; finite short factors for any fixed \(N,a\) cause no convergence difficulty.

The endpoint Gram proof gives \(S=\ell\,\theta^TQ_N\theta\) for a real symmetric matrix \(Q_N=Q+O_g(\ell^{-1})\) in operator norm. Indeed multiply the exact endpoint log kernels by all pairs of jump vectors; the common \(\log N\) cancels since the total jumps of each mask are zero. The diagonal \(\ell\) coefficient is precisely (2), and the rest of each entry is bounded independently of \(\ell,N\). Positive definiteness of \(Q\) gives uniform comparability with \(\ell|\theta|^2\). The pinned short trace/Fejér bound of TRACE113 used in the parity theorem yields \(\|C_a-\Lambda\|_\infty\le C_gN/\log(2N)\), componentwise. Consequently
\[
                 |\Phi|\le C_g\sqrt S                                      \tag{8}
\]
uniformly even as \(\theta\to0\); at \(\theta=0\) both sides are zero. We use \(\ell\ge N^2\) to have a single simple unconditional choice. No local factorial or high count moment is required.

For every fixed integer \(h\ge0\) there is the **uniform Wiener moment**
\[
 \sum_{j\ge0}
       \left(1+\frac{|j-2S|}{\sqrt{1+S}}\right)^h |B_j(\theta,x)|
       \le C_{g,h}.                                                        \tag{9}
\]
For a detailed proof let \(L_z=z\partial_z\). On \(z=e^{it}\), (7),(8) give \(|\mathcal E_\theta|\le C e^{-S\sin^2t}\) by completing the square. All fixed \(L_z\) derivatives of \(R\) on this circle are bounded by Cauchy's estimate on the disk of radius 2. In \(f(z)=iz\Phi+(z^2-1)S+R(z)\), the centered first derivative has
\[
 |L_zf-2S|\le C\sqrt{1+S}(1+\sqrt S|\sin t|),
 \qquad |L_z^k f|\le C_k(1+S)\quad(k\ge2).
\]
Repeated differentiation of the exponential shows that \((L_z-2S)^H\mathcal E_\theta/\mathcal E_\theta\) is a finite sum of products of \(L_zf-2S\) of weight one and \(L_z^kf\) of weight \(k\ge2\), with total weight \(H\). Thus its absolute value is bounded by \(C_H(1+S)^{H/2}(1+\sqrt S|\sin t|)^H\). The normalized circle integral of any fixed power of the latter sine-polynomial against \(e^{-2S\sin^2t}\) is \(O_H((1+S)^{-1/2})\), by elementary Gaussian bounds around \(0,\pi\). Parseval, applied also at \(H=0\), gives
\[
 \sum_j\left(1+\frac{|j-2S|}{\sqrt{1+S}}\right)^{2H}|B_j|^2
       \le C_H(1+S)^{-1/2}.
\]
Use \(H\ge h+2\) and Cauchy--Schwarz: the discrete sum of the inverse squared residual weights is \(O_H(\sqrt{1+S})\). This proves (9) simultaneously for small \(S\), central and far cardinalities, not just a pointwise saddle asymptotic. In particular all transfers between the \(\theta\) integral and \(j\)-sum are allowed by an integrable absolute bound after the cancellations defining each coefficient.

Put \(\rho_N(\theta)=\sqrt{S/\ell}\). As a consequence, for any fixed \(h\),
\[
      \sum_j (1+\sqrt\ell|u_j-\rho_N(\theta)|)^h |B_j(\theta,x)|
           \le C_{g,h}.                                                    \tag{10}
\]
For \(S\ge1\) rationalize \(|\sqrt{j/2}-\sqrt S|\), dividing by at least \(\sqrt S\); for \(S\le1\) it costs only \(O(1+\sqrt j)\), already controlled by (9). This uniform square-root coordinate is essential at the lower edge.

## 2. Sharp shell projectors and their Gram law

Set \(F_I(\theta,x)=\sum_{j:u_j\in I}B_j(\theta,x)\). By (9), \(|F_I|\le C_g\). If the two indicators of \(u_j\in I\) and \(\rho_N(\theta)\in I\) differ, there is a finite boundary point of \(I\) between the two radii (with equality permitted). Hence (7),(10) give the pointwise error
\[
 |F_I-{\bf1}_{\rho_N\in I}e^{i\Phi}|
    \le C_{g,h}\sum_{t\in\partial I,\ t<\infty}
               (1+\sqrt\ell|\rho_N-t|)^{-h}.                               \tag{11}
\]
For an empty boundary and the complete space there is no error. The distribution of \(\rho_N\) under normalized cube Lebesgue measure has a uniformly bounded radial density: \(Q_N^{1/2}\) takes the cube into a fixed ball with bounded change of volume, and the volume in any spherical annulus of width \(\delta\) is \(O_g(\delta)\) in that ball, also for \(s=1\). Integrate (11) with \(h=2\). Furthermore \(\sup_\theta|\rho_N-r|\le C_g/\ell\) by uniform positive definiteness and \(Q_N=Q+O_g(1/\ell)\); the differences between the two characteristic functions consequently have cube volume \(O_g(1/\ell)\). Uniformly in \(x,I\), both the \(L^1_\theta\) norm and the squared \(L^2_\theta\) norm of
\(F_I-{\bf1}_{r\in I}e^{i\Phi}\) are \(O_g(\ell^{-1/2})\). For the squared estimate use the uniform supremum bound, not a false pointwise small error at the shell boundaries.

The channels \(D_{I,n}\) are exactly the ordinary Fourier coefficients on the cube of \(e^{i\pi\theta\cdot\Lambda}F_I\); the exponential basis \(e^{i\pi\theta\cdot n}\) is orthonormal for \(2^{-s}d\theta\). No equality of endpoint traces of the Fourier-integrated function is needed in \(L^2\). The true sharp smoothing obeys \(\int\sum_i|C_{a,i}-C_i|dx/N=O_g(a)\) by positivity and first displacement moment of the two-radius kernel. Thus replacing \(e^{i\pi\theta\cdot C_a}\) by \(e^{i\pi\theta\cdot C}\) costs \(O_g(a)\) in \(L^1_{x,\theta}\) and also in its squared \(L^2_{x,\theta}\) norm, since the functions are bounded. The Fourier coefficient supremum is bounded by the \(L^1_\theta\) norm *before* taking the supremum. Parseval gives the vector bound in (3). For the Gram statement no sharpening is necessary: in the circle-parametrized cube the phases \(e^{i\pi\theta\cdot C_a}\) cancel exactly between the two projected indicators. The two error terms cost \(O_g(\ell^{-1/2})\) by the uniform \(L^1_\theta\) estimates and boundedness, at every origin. This proves (3), including possible common shell endpoints.

Finally (10) replaces \(\cos(\pi n v_j)\) inside the absolute signed sum for one interval by \(\cos(\pi n|\theta|)\) with error \(O_g(n/\sqrt\ell)\), since \(\sqrt2\,\rho_N=|\theta|+O_g(1/\ell)\). Sum the remaining coefficients by the *exact* physical value \(e^{i\Phi}\) in (7). On sharpening \(C_a\) as above, ordinary cosine orthogonality on \([0,1]\) gives \(\int_0^1\cos(\pi n r)\cos(\pi C r)dr={\bf1}_{C=n}/(2-{\bf1}_{n=0})\) for nonnegative integers \(n,C\). This proves (6).

**Boundary.** The conclusions specify every origin's charge-shell Fourier projector up to controlled error, a universal signed offset \(-1/\pi\), a strictly negative unconditioned sector at a fixed channel, and the exact recovery of all local counts from one void expansion. The reference parity theorem and TRACE1879 did not invert the full counting-character cube or control all count labels in this sense. No limiting value of the *absolute* fixed-interval void probability or the canonical \(8/3\) form factor is supplied. The enormous cardinalities at \(a=e^{-\ell}\) are properties of the prescribed exact regulator, not counts of distinct eigenlevels or a computational shortcut.
