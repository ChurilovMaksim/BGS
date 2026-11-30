# Entrywise flatness for every fixed power by the plane comb

**Status:** analytic proof with independent internal review for entrywise flatness. The actual fixed odd-dimensional family and the literal coupling are unchanged. No operator mixing of the squared entries is asserted.

## Statement and inputs

There are \(C_0,N_0<\infty\) such that for every integer \(r\ge1\) and odd \(N\ge N_0\),
\[
\max_{x,y}|(U_N^r)_{xy}|\le C_0^r N^{-1/2}
\]
at \(\tau=10^{-80}\). This yields a power saving for \(r\) up to a sufficiently small multiple of \(\log N\), not at Heisenberg times.

Use \(h=(2\pi N)^{-1}\), \(t=\tau/(2\pi)\), \(L=S^{-1}\), and \(V_h=\exp(itA_h/h)\mu_L\). The inputs are the exact one-step plane kernel of [the amplitude proof](../spectral_research/proofs/research_continuation_2026_10_20/exact_amplitude.md) and the exact odd-dimensional comb quotient of [the odd trace proof](../spectral_research/proofs/research_continuation_2026_10_20/odd_trace_and_algebraic_rigidity.md):
\[
 K_1(Q,q)=C_h e^{i(F_0+G)(Q,q)/h} B_h(Q,q),\qquad
 F_0(Q,q)=-\frac{3Q^2-2Qq+3q^2}{8}.
\]
Here \(|C_h|=(8\pi h)^{-1/2}\), \(B_h\) is uniformly bounded by 2 on a fixed spatial complex strip, and the analytic \(G\) is uniformly bounded with sufficiently small second spatial derivatives on a fixed smaller strip at the literal time. The source has \(\|G\|_{.003}\le10|t|\), so Cauchy bounds give the required second-derivative margin. Also \(V_h\) preserves the comb quotient, where its matrix is \(\zeta_N^{-1}U_N\) for a scalar \(|\zeta_N|=1\). The use of this one-step amplitude is essential; no entrywise approximation is repeatedly multiplied.

## 1. Exact open-chain plane kernel

Let \(q_0=q\), \(q_r=Q\), and let \(u=(q_1,\dots,q_{r-1})\). With \(S(u)=\sum_{j=0}^{r-1}F_t(q_{j+1},q_j)\), \(F_t=F_0+G\), the exact kernel of \(V_h^r\) is
\[
 K_r(Q,q)=C_h^r\lim_{\varepsilon\downarrow0}
  \int_{\mathbb R^{r-1}} e^{-\varepsilon\|u-u_*\|^2}
       e^{iS(u)/h}\prod_{j=0}^{r-1}B_h(q_{j+1},q_j)\,du.\tag{1}
\]
The choice of any fixed real regulator center, including the stationary point \(u_*\) below, is allowed. This follows by the same discrete Weyl expansion as the open variant of the Gaussian argument in the odd trace proof (§8). More explicitly, each one-step exponential in the finite Fourier Weyl operators has an absolutely summable translation expansion for fixed \(h>0\) (all its fixed translation moments are finite from the factorials in the exponential). Its kernel factors are translates of a fixed metaplectic quadratic kernel. The internal-variable Hessian of the product of any such quadratic factors is the Dirichlet tridiagonal Hessian \(H_0\) with diagonal \(-3/2\) and off-diagonal \(1/4\). It is independent of the translations, and its spectrum lies in \([-2,-1]\) by the elementary quadratic-form estimate. A real centered Gaussian regulator gives each word an absolute integral bound \(C_r h^{(r-1)/2}\), uniform in \(\varepsilon\), the real linear phase coefficients and regulator center. To see the bound, shift the real variables to the regulator center; in the Gaussian formula, the inverse of the complex quadratic form has nonnegative real part and the determinant has modulus at least a constant times \(h^{-(r-1)}\). Thus the translation sums interchange with the Abel limit for fixed \(h\), and each word's limit is its exact metaplectic Gaussian composition. Substituting the exact one-step kernels gives (1). The same word expansion, with translation moments, gives a smooth plane function of \(Q,q\) for fixed \(h\), representing the distribution kernel of \(V_h^r\).

## 2. Uniform open-chain contour bound

On the real internal variables the Hessian of \(S\) is uniformly negative definite: \(H_0\) has gap at least one, and each vertex occurs in at most two adjacent perturbation Hessians with uniformly small norm. The base quadratic term is coercive, and the perturbation \(\sum_jG\) is bounded for fixed \(r\). Thus \(S\) has a unique global maximizer \(u_*\), a real critical point. Endpoint coordinates may be arbitrary real numbers.

Center every coordinate at \(u_*\) and subtract \(S(u_*)\). Let \(\psi\) be an odd monotone smooth saturation, equal to its argument close to zero, with \(0\le\psi'\le1\), constant and positive sufficiently far on the positive axis, and with \(|\psi|\) within the common analytic strip for both \(G\) and \(B_h\). Deform each internal coordinate onto \(u_j-i\psi(u_j)\) in centered variables. For each \(\varepsilon>0\) the vertical sides at infinity vanish: the imaginary coordinates stay bounded, the absolute quadratic oscillatory factor grows at most exponentially linearly in the real coordinates, the original perturbation is bounded on the strip, and the Gaussian dominates. The regulator on the deformed contour has modulus at most one since \(\psi(u_j)^2\le u_j^2\).

Subtract the constant and linear jet from each factor separately; their linear jets sum to zero by stationarity. In the centered quadratic part, with \(\psi_j=\psi(u_j)\), the imaginary exponent phase is
\[
 \operatorname{Im} S_0(u-i\psi(u))
 =\frac32\sum_j u_j\psi_j
 -\frac14\sum_{j=1}^{r-2}(u_j\psi_{j+1}+u_{j+1}\psi_j)
 \ge \sum_j u_j\psi_j.
\]
The last inequality is monotonicity: \((u-v)(\psi(u)-\psi(v))\ge0\) controls each adjacent pair. For each centered perturbation edge, integrate along the vertical segment from real \(u\) and use the small strip Hessian after subtracting its linear jet. Its imaginary part is bounded by a fixed multiple of the strip Hessian bound times
\((|u_j|+|u_{j+1}|)(|\psi_j|+|\psi_{j+1}|)\), with absent endpoint variations set to zero. The adjacent mixed terms are controlled by the same monotonicity applied to \(|u|\) and \(|\psi(u)|\); each diagonal term is counted at most twice. The total perturbation is therefore smaller than \(\tfrac12\sum_j u_j\psi_j\) at the literal time. This is uniform in real endpoints and does not shrink the time threshold as \(r\) grows.

The deformed path factors have bounded amplitude and contour Jacobian. Dominated convergence removes the regulator, and
\[
 |K_r(Q,q)|\le C_r h^{-r/2}
 \prod_{j=1}^{r-1}\left(\int_{\mathbb R}
             e^{-u\psi(u)/(2h)}\,du\right)
 \le C'_r h^{-1/2}.\tag{2}
\]
The constants are exponential. Choose the saturation so that \(u\psi(u)\ge |u|\min(|u|,a_0)\) for a fixed \(a_0>0\) within the strip. For \(h\le a_0^2\), the scalar integral in (2) is at most \((\sqrt{2\pi}+4\sqrt h/a_0)\sqrt h\le7\sqrt h\). Each contour Jacobian is at most \(\sqrt2\), and each amplitude factor at most 2. Together with \(|C_h|=(8\pi h)^{-1/2}\) this gives \(|K_r(Q,q)|\le10^r h^{-1/2}\) for all \(r\ge1\) and sufficiently small \(h\), with threshold independent of \(r\). Fixed-\(h\) absolute Weyl summability was used only for the exact identity (1); its size does not enter these estimates.

## 3. Exact periodization with finitely many images

Write
\[
 L^r=\begin{pmatrix}a&-b\\-c&a\end{pmatrix},
 \qquad b>0,\quad b\text{ even},\quad a^2-bc=1.
\]
The lattice vector \(w=(b,a)\) is sent to \((0,1)\). The periodic kick commutes with integer Weyl translations, and the metaplectic map is covariant for them. Therefore \(V_h^r\mathcal T_w=\mathcal T_{(0,1)}V_h^r\) exactly. With \(\mathcal T_{(u,v)}f(q)=e^{iv(q-u/2)/h}f(q-u)\), its kernel consequence is
\[
 K_r(Q,q+b)=e^{i(Q-aq-ab/2)/h}K_r(Q,q).
\]
Iterating this identity gives
\[
 K_r(Q,q+bz)=e^{i(zQ-azq-abz^2/2)/h}K_r(Q,q),
 \qquad z\in\mathbb Z.
\]
For a comb image start \(q=y/N+\ell\), \(\ell\in\{0,\ldots,b-1\}\), the last two terms produce integral turns, since \(1/(2\pi h)=N\) and \(b\) is even. Thus the image multiplier is precisely \(e^{2\pi iNzQ}\). Exact Poisson summation yields
\(\sum_z e^{2\pi iNzQ}=N^{-1}\sum_{x\in\mathbb Z}\delta(Q-x/N)\).

These identities are distributional: \(V_h^r\) is continuous on Schwartz functions and tempered distributions by its metaplectic and finite-shift exponential representation, so acting on a comb may be computed using its partial sums. Split them into the finitely many residues mod \(b\); each subgroup sum is the displayed Dirac comb multiplied by the smooth kernel. In the normalized quotient both the source and target combs carry the same factor \(N^{-1/2}\), which cancels. Consequently
\[
 (U_N^r)_{xy}=\frac{\zeta_N^r}{N}
   \sum_{\ell=0}^{b-1}K_r(x/N,y/N+\ell).
\]
The number \(b=b_r\) is at most \(\lambda^r\), where \(\lambda=3+2\sqrt2\). Combining this with the plane bound allows, for example, \(C_0=200\). This bypasses any iteration-length smallness criterion for displaced interaction-picture symbols. No cancellation among the \(b\) images is used.
