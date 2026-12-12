# The sharp signed correction of the complete cyclic and dihedral return

**BGS-TRACE-564 (scoped).**

For the unmodified odd-dimensional [native quantization](fixed_map_path_model.md) at \(\tau=10^{-80}\), write \(P_N(x,y)=|U_N(x,y)|^2\), \(Q_N(x,y)=U_N(x,y)\overline{U_N(y,x)}\), and \(J_N=\mathbf1\mathbf1^*/N\). At every sufficiently large odd \(N\), \(P_N\) has, in addition to the universal eigenvalue 1, an algebraically simple conjugate pair
\[
  \lambda_N,\overline{\lambda_N},\qquad \Im\lambda_N>0,\quad
  |\tau^{-4}\lambda_N-\mu_+|<2\cdot10^{-53},
 \qquad
  \max_{\lambda\notin\{1,\lambda_N,\overline{\lambda_N}\}}|\lambda|
                  <2\cdot10^{-53}\tau^4.                                           \tag{1}
\]
Here \(\mu_+=-2.620203081011505\ldots\cdot10^{-7}
       +1.559370677785956\ldots\cdot10^{-7} i\) is explicitly algebraic times \(\pi^4\), not a fitted spectrum. \(\lambda_N\) tends to a limit \(\lambda_+\) and \(|\lambda_+/\tau^4-\mu_+|<10^{-53}\). No numerically practical threshold or rate of convergence in \(N\) is claimed.

Let \(D_{m,N}\) be the actual [distinct cyclic rotation-pair subtotal](position_chain_mixing.md) in \(|\operatorname{Tr}U_N^m|^2\); let \(R^\mathrm{rev}_{m,N}\) be the [extra distinct reversed rotations, excluding overlaps](reversed_path_decay.md). For **every** \(m=m_N\to\infty\), in particular at all clocks of any compact positive Heisenberg band, one has
\[
  \frac{D_{m,N}/m-1}{|\lambda_N|^m}
   = 2\cos(m\arg\lambda_N)+o(1),\qquad
  \frac{(D_{m,N}+R^\mathrm{rev}_{m,N})/m-1}{|\lambda_N|^m}
   = 2\cos(m\arg\lambda_N)+o(1).                                                      \tag{2}
\]
The same formula holds with \(D_{m,N}/m\) replaced by \(\operatorname{Tr}P_N^m\). Thus every five consecutive sufficiently late such clocks contain both a positive and a negative correction, each of normalized magnitude \(>1.3\). The angle must remain the **finite** \(N\) angle in (2): a mere fixed-pin spectral limit does not give \(o(1/m)\) phase accuracy. This is a sharp signed remainder for the entire specified trajectory sector, not a proof of the unweighted Floquet form factor; non-dihedral pairs are not constrained by (2).

## Native rank-two start of the projected position dynamics

Let \(K\) be the integral operator with smooth kernel \(W(x,y)=\sum_{r=0}^3 S_{r,xy}(x,y)\), the actual four-sheet position kernel; \(J\) projects on constants. By the [fixed-pin one-step compact limit, equation (4)](physical_native_bounded_integer_force_escape.md), the step embeddings of \(P_N-J_N\) converge in operator norm to \(K-J\). This is not a trace argument and does not assume \(P_N\) is normal. The kernel \(W\) is bistochastic; on the \(t\)-family, \(W-1\) vanishes through order three by the vertical degree filter. Use the wider complex disk \(T=1/3000\) supplied by [the ordinary inverse offset kernel, equation (2)](physical_native_offset_graded_singular_hierarchy.md). For zero input/output offsets its four reciprocal Jacobians sum in absolute value to at most \(1/(1-.231)<1.31\). For real \(t\) the forward position kernel is the integral transpose of the inverse kernel by area preservation (adjunction of the real kernels); hence it has the same holomorphic extension by transposing the arguments, not conjugating complex time. Thus \(\|W-1\|_\infty<3\) on this disk. Put \(D_4=[t^4](W-1)\) as an operator kernel. Then at \(\tau\)
\[
 \left\|\frac{K-J}{\tau^4}-D_4\right\|_{\rm HS}
 \ \le\ \left\|(W-1)/\tau^4-D_4\right\|_\infty
            < 1.5\cdot10^{-62}.                                                        \tag{3}
\]
Use the degree-five Cauchy tail bound \(6(\tau/T)^5\) before dividing; \(6\cdot3000^5\tau=1.458\cdot10^{-62}\). On the named torus the square measure is one.

Only vertical input frequencies \(\pm1\) occur in this real kernel: in lifted physical Laurent coordinates order four has \(|l|\le4\), the derivative kills \(l=0\) and the four-sheet sum keeps only \(4\mathbb Z\). Denote by \(\widehat D_{ab}\) the ordinary coefficient at \(e(ax+by)\) and set
\[
 \begin{split}
 A&=\widehat D_{1,1}=(2\pi)^4
  (33201/1024000000000000+1323i/64000000000000),\\
 B&=\widehat D_{-1,1}=(2\pi)^4
  (-25823/153600000000000-343i/3200000000000).
 \end{split}
\]
These values are reproduced by the [native HJ calculation](physical_native_diagonal_and_transposed_sheet_laws.md) or by the independent ordered-composition recursion in this packet. More explicitly take \(r_n,v_n\) as in that proof for \(l=n\); then \(\widehat D_{p-3,1}=4(2\pi)^4[X^p]v_4\), the opposite vertical coefficients are conjugate-reflected, and all other entries vanish. The exact sum of \(|\Re|+|\Im|\) of its entire Fourier table is \((2\pi)^4\,459321753871/768000000000000<1\). Hence \(\|D_4\|\le\|D_4\|_{\rm HS}<1\). Let \(X\) extract the two input Fourier coefficients in the order \(+1,-1\), and \(Y=D_4X^*\). Then \(D_4=YX,\ \|Y\|<1,\|X\|=1\), and
\[
         H=XY=\begin{pmatrix}\overline B&A\\\overline A&B\end{pmatrix},\qquad
         \mu_\pm=\Re B\ \pm i \sqrt{(\Im B)^2-|A|^2}.
\]
The sign and the input label \(-b\) are essential for this complex pair. The exact rational certificate gives \(|\mu_\pm|\in(3,3.1)\cdot10^{-7}\), \(|\mu_+-\mu_-|>3\cdot10^{-7}\), and \(\|H\|\le |A|+|B|<4\cdot10^{-7}\). These are moduli of eigenvalues of the **fourth-order rescaled position kernel**, not gaps of \(U_N\).

## Uniform nonnormal resolvent isolation at the physical pin

For \(\zeta\ne0,\mu_\pm\),
\[
 (\zeta-D_4)^{-1}
   =\zeta^{-1}\{I+Y(\zeta-H)^{-1}X\}.
\]
The two rank-one spectral projections of \(H\) have norms \(<2.4\) by \(\|(H-\mu_\mp I)/(\mu_\pm-\mu_\mp)\|\). Choose radius \(\delta=10^{-53}\) around each of \(0,\mu_+,\mu_-\). On or outside these disks, if \(|\zeta|\le1.5\cdot10^{-7}\), both distances to \(\mu_\pm\) exceed \(1.5\cdot10^{-7}\); if \(|\zeta|\ge1.5\cdot10^{-7}\), use the distances \(\ge\delta\). In either case \(\|(\zeta-D_4)^{-1}\|<3.4\cdot10^{60}\). Its product with the bound in (3) is \(<.051\). Neumann inversion along the linear homotopy thus excludes spectrum outside the disks and preserves the rank of the two outer Riesz projections (one each). Reality gives conjugacy. The same homotopy argument applies to the actual extended finite quantum \( (P_N-J_N)/\tau^4\) for all sufficiently large odd \(N\), because the operator-norm error tends to zero **at this fixed nonzero \(\tau\)**. In particular (1) holds; op convergence of the two one-dimensional isolated spectral projections gives convergence of their eigenvalues. The zero extension contributes zeros only and \(J_N\) is reducing. This argument uses a resolvent bound, not a false normal eigenvalue perturbation inequality.

For reference, the true two-step position return has the opposite tiny sign from the diagonal one-step position count:
\[
  c=\lim_N\operatorname{Tr}P_N^2=\int W(x,y)W(y,x)dx\,dy,\qquad
  \left|\frac{c-1}{\tau^8}
     -\frac{6890365153\pi^8}{737280000000000000000000000}\right|
                       <3\cdot10^{-62}.                                               \tag{4}
\]
The first equality follows from the genuine two-orientation local law, **not** from op convergence alone. In the integral the terms linear in \(W-1\) vanish by bistochasticity, so its eighth-order coefficient is \(\operatorname{Tr}D_4^2=2(|A|^2+\Re(B^2))=8.8676545500071\ldots\cdot10^{-14}\). The error bound is \(2\|D_4\|_{\rm HS}\epsilon+\epsilon^2,\ \epsilon=1.458\cdot10^{-62}\), by (3). Factoring the two centered kernels before Cauchy explains the stronger normalized accuracy.

## Original finite-clock return and overlaps

WKB flatness gives \(q_N=\max |U_N(x,y)|^2\le C/N\), hence \(\|P_N\|_{\rm HS}^2\le C\) from bistochasticity. Schur triangularization (no normality) bounds the sum of squared eigenvalue moduli by this Frobenius norm. Since the trace of powers counts algebraic multiplicities, after extracting 1 and the conjugate pair the error at \(m\ge2\) is \(\le C(2\delta\tau^4)^{m-2}\). Dividing by \(|\lambda_N|^m\), this tends to zero for every \(m_N\to\infty\), because the ratio of radii is uniformly \(<7\cdot10^{-47}\) and \(|\lambda_N|\) stays bounded below by \(3\cdot10^{-7}\tau^4\). The latter is extremely small but **fixed**.

The actual cyclic and reverse multiplicity arguments [FM-021](position_chain_mixing.md) and [FM-022 §4](reversed_path_decay.md) give
\[
 |D_{m,N}/m-\operatorname{Tr}P_N^m|
     \le mN q_N^{m/2},\qquad
 |R^\mathrm{rev}_{m,N}/m-\operatorname{Tr}Q_N^m|
     \le2mN q_N^{\lfloor m/2\rfloor}.
\]
These include proper periods and all three reflection overlaps without double counting. For \(m_N\to\infty\), both errors are \(o(|\lambda_N|^m)\): the bound \(C/N\) beats every fixed exponential per step, and \(mN\) is absorbed uniformly once \(m\) grows (e.g. bound \(\lfloor m/2\rfloor\ge m/3\), then reserve half that power). Also \(\|Q_N\|\to0\) by FM-022 and \(\|Q_N\|_{\rm HS}^2=O(1)\). Using the HS norm twice gives \(|\operatorname{Tr}Q_N^m|\le C\|Q_N\|^{m-2}=o(|\lambda_N|^m)\), without a prefactor \(N\) that would be uncontrolled for very slowly growing clocks. This completes (2).

The certified \(\arg\mu_+\) together with (1) confines \(\theta_N=\arg\lambda_N\) to \((2.60,2.61)\) radians. Modulo \(2\pi\), the sorted offsets for five steps are \(0,3\theta_N-2\pi,\theta_N,4\theta_N-2\pi,2\theta_N\). Every cyclic gap is \(<1.55\), hence some offset is within .775 radians of any prescribed angle. Apply this to both extrema after adding the initial \(m\theta_N\); \(\cos(.775)>.7\) and the uniform \(o(1)\) leaves the margin stated after (2). The correction is on its tiny own scale: the leading ramp value remains \(m+o(m)\); this says nothing about cancellation of the different, non-dihedral sector at order \(m\).


## The empirical distribution of the signed Heisenberg correction

Let \(I_N\) be any consecutive intervals of positive integer clocks of length tending to infinity (in particular arbitrarily slowly growing subwindows of any positive Heisenberg band). For either normalized residual in (2), its empirical law on \(I_N\) has every subsequential limit within \(10^{-23}\) in Kolmogorov distance of the arcsine law on \([-2,2]\), the distribution of \(2\cos(2\pi X)\) for uniform \(X\). The same \(10^{-23}\) bound applies to the limsup absolute discrepancy of the positive fraction and of the negative fraction from \(1/2\), including possible ties. This is a fixed quantitative discrepancy bound, **not an assertion that the limiting angle is irrational or that the exact arcsine law follows**.

Indeed set \(\theta=\arg\lambda_+\in(0,\pi)\). The exact replay checks that \(\theta/(2\pi)\) lies strictly between
\[
  \frac{32747385534148057004551}{78993058924161992954307}
  \quad\text{and}\quad
  \frac{41101795207422555659666}{99145518878847354461411}.
\]
It bounds \(\cos(\arg\mu_+)=\Re\mu_+/|\mu_+|\) by rational Machin and square-root enclosures, adds \(2\cdot10^{-53}/(2.99\cdot10^{-7})\) for the normalized phase change of the limiting eigenvalue, and checks strict separation from both endpoint cosines by a rational Taylor remainder. The endpoints have cross determinant one, and their denominator sum exceeds \(10^{23}\), so every rational in between has denominator \(>10^{23}\). No comparison of rounded decimal angles enters this test.

Each subsequential weak limit of the empirical circle phases \(m\arg\lambda_N\) over \(I_N\) is invariant under rotation by \(\theta\): the interval shift changes expectations by at most two endpoint terms divided by its length, and the rotations converge. If the limiting rotation is irrational its invariant probability is Haar (test Fourier characters). If it is rational of reduced denominator \(q>10^{23}\), any invariant probability is an average of uniform \(q\)-point rotational orbits (average each atom or integrate the finite orbit average). On any closed or open arc of length fraction \(L\) each orbit has between \(qL-1\) and \(qL+1\) points, including all endpoint cases. Each CDF event \(2\cos x\le t\) is a single closed arc or the whole/empty circle, and its open counterpart has the same Haar mass. Formula (2) is stable off endpoints; the initial bounded clocks have vanishing relative cardinality if included in \(I_N\). Subsequence compactness, open/closed squeezing at small endpoint margins, and continuity of the Haar arcsine CDF give the claimed limit discrepancies (also uniform in the CDF argument by a fine finite grid). The same reasoning applies to strict positive or negative residuals at zero.
