# Effective Archimedean lower intensity rank and actual no-contact resonance gap on the literal tower

**Scope.** We retain $N=41^n$, original zero-character $U_N=e^{iN10^{-80}A_N}M_N$. The full physical position intensity rank has been proved in the companion root result 2fb0924f using the imaginary-time/p-adic flag witness, extended to every odd $7\nmid N$ at nonzero algebraic time. The prior fixed tower phase-rigidity TRACE1005 and cyclic site TRACE1115 are also used. The lower bounds below are obtained by the **existing** FM-011 quantitative Lindemann–Weierstrass budget and TRACE1764 signed-charge gap. They are genuinely effective but extremely tiny, not microscopic scale estimates. They do not prove a Haar-scale distribution of intensity singular values, a joint dimension/clock limit on scale $N$, or the unmarked BGS scalar.

## 1. Uniform positive lower bound for all actual intensity singular values

Use exactly FM-011 constants
\[
\begin{gathered}
 J=N(N-1),\quad d_*=4NN!,\quad Q_*=N!(2000^2d_*)^N,\quad K_*=N2^{14d_*J},\quad C_*=(2N^2)^N2^J,\\
 D_*=2Nd_*JQ_*,\quad H_*=(K_*^JC_*)^{d_*},\quad q_*=800Q_*10^{80},\quad S_*=6d_*N(N!)D_*,\\
 \mathcal B_N=3d_*S_*^N\log H_*+(2Nq_*S_*)^{18S_*^N}+Jd_*\log(2K_*),\qquad
 f_N=N^{-N/2}\exp(-\mathcal B_N).
\end{gathered}
\]
For every odd $N\ge3$ with $7\nmid N$, the proof below gives actual intensity determinant $|\det M|\ge f_N$ (no gap-charge input needed here). In particular ordered singular values obey
\[
                    \sigma_k(M)\ge f_N^{1/(N-k+1)},\qquad 1\le k\le N.    \tag{1}
\]
For the centered intensity Gram this gives $\beta_k\ge f_N^{2/(N-k)}$, $1\le k<N$. These very weak lower bounds complement the actual upper logarithmic rank distribution 8a71f914, without proving any positive fraction at size 1/N.

**Proof.** Let $P_j$ be the algebraic spectral projectors of the true generator $A_N$ and $U(X)=\sum_j X_j P_j M_N$ on the independent formal torus. The matrix of diagonal profiles $(U(X)^m)_{xx}$ for $m=0,\ldots,N-1$ has determinant $D(X)$, a polynomial of total degree $J_0=N(N-1)/2\le J$. It has algebraic coefficients in the splitting field E of FM-011. Its literal value is nonzero by the new intensity theorem. For every embedding of E the corresponding $U(X)$ is unitary on the unit torus, because the embedded generator projectors are orthogonal and the embedded metaplectic Fourier matrix unitary as in FM-011. Therefore all entries in each column of the diagonal profile matrix are bounded by one; Hadamard gives $|\sigma D(X)|\le N^{N/2}\le2^J$. Fourier coefficient extraction bounds each conjugate coefficient by $2^J$, with fewer than $(2N^2)^N$ monomials. The integer K of FM-011 ($K\le K_*$, making every $KP_j M_N$ integral) makes $K^J D$ an algebraic-integer coefficient polynomial. Thus exactly the same constants $C_*,D_*,H_*$ of FM-011 bound the normed integer polynomial after its unchanged exponent-basis substitution and clearing of negative exponents (the total degree is at most $J$ even before substitution). Nonzero at the literal point guarantees the substituted polynomial nonzero. Taking the coefficient-field norm and applying the existing Roy inequality in FM-011, then bounding each nonidentity coefficient embedding on the same modulus-one physical variables and removing the factor $K^J$, gives $|D(X^*)|\ge\exp(-\mathcal B_N)$. This is precisely the arithmetic argument previously audited in FM-011 and `native_full_unmarked_pin_effective_archimedean_polynomial_escape.md`; no new transcendence measure or approximation to gap irrationality is used.

At physical time the diagonal profile matrix factors exactly as $M$ times ordinary (signed-power zero through N−1) spectral Vandermonde. The latter has absolute determinant at most $N^{N/2}$ by unit-modulus entries. Hence $|\det M|\ge f_N$. All singular values of $M$ are at most one by double stochasticity (also $M$ preserves the constant direction and centered complement), so $|\det M|\le\sigma_k(M)^{N-k+1}$, proving (1). The centered Gram eigenvalues are squares of the centered singular values, ordered after removal of one constant singular value 1, giving the stated indices.

Exactly the same arithmetic polynomial argument for the cyclic row observation array with rows $e_{x_0}^*U(X)^m$, $0\le m<N$ and a TRACE1115 cyclic physical site $x_0$, gives determinant at least $e^{-\mathcal B_N}$ on the tower. Its factorization at the physical simple unitary is spectral Vandermonde times diagonal overlaps times an orthonormal eigenbasis factor of determinant modulus one. Thus
\[
                       \min_j |\psi_j(x_0)|\ge f_N .                    \tag{2}
\]
Indeed their product is at least $f_N$, and each factor $\le1$. This explicit floor at a finite level is not a Planck-scale eigenvector estimate.

## 2. A general visibility-to-resonance separation inequality

Let $W$ be any finite unitary whose *distinct* eigenvalues are pairwise separated by chordal distance at least $\delta\in(0,1]$. Let P be a monitor and $\mathcal H_{\rm cyc}$ its reducing cyclic subspace, and assume every eigenspace $E_\omega\mathcal H_{\rm cyc}$ has visibility at least $\eta\in(0,1]$: $\|P x\|\ge\eta\|x\|$ on that eigenspace. Define the zero-contact exterior $C=(I-P)W(I-P)$ restricted to $(I-P)\mathcal H_{\rm cyc}$. Then every eigenvalue of C satisfies
\[
                     |\lambda|\le1-\eta^2\delta^2/32 .              \tag{3}
\]
Proof: let $Cy=\lambda y$, $\|y\|=1$, $Py=0$. Since $W$ is unitary, $\epsilon=\|Wy-\lambda y\|=\|PWy\|=\sqrt{1-|\lambda|^2}$. The spectral theorem gives a closest eigenvalue $\omega$ at distance $\le\epsilon$. If $\epsilon<\delta/4$, all other distinct eigenvalues have distances from $\lambda$ at least $3\delta/4$, so $\|y-E_\omega y\|\le2\epsilon/\delta$ and $\|E_\omega y\|\ge1/2$. Since $Py=0$, visibility implies $\eta/2\le\|P E_\omega y\|\le2\epsilon/\delta$. Thus $\epsilon\ge\eta\delta/4$. The same lower bound is automatic when $\epsilon\ge\delta/4$. Finally $1-|\lambda|=(1-|\lambda|^2)/(1+|\lambda|)\ge\epsilon^2/2$. This uses no diagonalizability or normality of C, only eigenvectors of C and normality of the original W, and it handles stationary eigenspaces of high multiplicity via their minimum singular visibility.

## 3. Actual full coincidence with an effective fixed-N stabilization calendar

For the native pair $W=U_N\otimes\bar U_N$, all its distinct eigenvalues are separated by
\[
 \delta_N=\min(1,\exp(-\mathcal B_{N,4}^{\mathrm{charge}})),
\]
where $\mathcal B_{N,R}^{\mathrm{charge}}$ is the explicit bound of TRACE1764 `native-effective-profile-clock-floor.md`, (1), at R=4. Indeed a ratio of two distinct ordered-gap phases corresponds to a nonconstant charge of total absolute exponent $\le4$, including comparison to the stationary eigenvalue; TRACE1005 excludes accidental equality. The same TRACE1764 bound also measures each nonstationary gap's chord distance from 1. For the full position coincidence detector, nonstationary eigenvectors have monitored norm at least $f_N^2$ by (2). On the stationary eigenspace the visibility is exactly the least singular value of the intensity matrix, at least $f_N$ by (1). Thus put $\eta_N=f_N^2$; the exact full-rank theorem makes the whole $N^2$-space cyclic. Equation (3) gives the fully explicit original compression gap
\[
      \rho(C)\le1-\gamma_N,\qquad \gamma_N=f_N^4\delta_N^2/32.        \tag{4}
\]
For a coincidence subset of b coordinates containing the cyclic site, the earlier theorem gives dark stationary dimension exactly N−b. Restrict its complement to the non-dark cyclic space. The stationary visibility there is at least $f_N$ because the restricted row Gram is a principal compression of $MM^T\succeq f_N^2 I$; nonstationary visibility at the cyclic site remains $\ge f_N^2$. Thus the same gap (4) holds on its remaining compressed spectrum. This is a true quantitative full-scattering statement, not an estimate of all singular values of the compression (some powers can be large in norm for nonnormality). We use only the trace, equal to the sum of eigenvalue powers with algebraic multiplicity, so
\[
 |\operatorname{Tr}C^m-(N-b)|\le N^2 e^{-\gamma_N m}.                 \tag{5}
\]
The full pair trace is exactly $N+\sum_{i\ne j}(\lambda_i\bar\lambda_j)^m$, so the finite geometric-series averaging bound at the same $\delta_N$ holds for every start $m_0\ge1$ and length $L\ge1$. With the unmodified complete contact difference $\Delta_m=\operatorname{Tr}W^m-\operatorname{Tr}C^m$, we obtain
\[
 \left|\frac1{LN}\sum_{m=m_0}^{m_0+L-1}\Delta_m-b/N\right|
 \le \frac{2(N-1)}{L\delta_N}+N e^{-\gamma_N m_0}.                 \tag{6}
\]
This is an effective uniform-in-start late-clock statement at each finite literal N, with no averaging over kick or boundary. The root intensity theorem gave the exact non-effective Cesàro value; (1)–(6) now supply honest explicit Archimedean floors and a finite time estimate using existing arithmetic data. They are enormous, far beyond $m\asymp N$. In particular the stationary overlap lower $f_N^2$ is insufficient for the Haar compact-band obstruction hypothesis of a fraction of eigenvalues above $c/N$; the quantitative native rank distribution and actual canonical contact statistic remain decisively open. No $J_2$ closure follows.
