# Linear three-moment full-adjoint matching from the native low-probe affine tetrahedron

**Companion to BGS-TRACE-1777.** Actual low-probe affine selector retaining complete remaining operator slot; stronger full-adjoint precision.

**Supplement to native-three-moment-linear-inverse.md (Theorem B).** The coefficient inverse there alone yields physical matrix difference through Duhamel with a factor N. Here we retain the complete three operator-valued tensors and use the exact separating affine feature selectors to remove this factor: full original half-character **adjoint operators** match at O(ε) in normalized-HS operator norm. This improves the canonical and microscopic transport precision exponents while still using only three, not four, complete one-step moments. No extrapolation from long-time conditional laws is used.

Keep all hypotheses and constants \(M,s,L,\kappa,C_{\rm inv},e_*,\tau\) of Theorem B. In particular all three reference nontrivial parity amplitudes are ≥κ, and \(21 C_{\rm inv}M^2 e_*\le1/2\). The metric feature \(F(a)=L_N^\dagger((T_a-I)P/\tau)=a+E(a)\) satisfies \(\|E\|_{\rm Lip}\le e_*\), \(\|E(a)\|\le e_*M\) in the real coefficient Hilbert space, with \(T_a=\operatorname{Ad}(e^{iN\tau A_a(0)})\), \(\|P\|=\sqrt2\) real direct-sum four probes, \(\|L_N^\dagger\|\le1/4\). No H-equivariance of F is assumed. Suppose the three complete operator-valued moments for candidate h and reference g differ by at most ε op norm. The already proved score inverse gives some \(y_0\in H\) such that
\[
           D_g:=\|h-g^{y_0}\|_2
                   \le 2 C_{\rm inv}|\tau|^{-3}\varepsilon .
\]

**Theorem.** Uniformly all four \(z\in H\),
\[
 \|\operatorname{Ad}B_h(z)-\operatorname{Ad}B_g(y_0+z)\|_{2\to2}
       \le C_{\mathrm{adj}}\varepsilon,\qquad
 C_{\mathrm{adj}}=2+\frac{2\sqrt2}{\kappa|\tau|}
                       +\frac{16 C_{\rm inv}}{\kappa|\tau|^3}.
\tag{1}
\]
With exact calibration and ε small as in Theorem B, \(y_0=0\). The literal physical pin then matches in projective unitary op norm at the same bound. Consequently
\[
 \left|\sqrt{\mathcal V_N(B_h)}-\sqrt{\mathcal V_N(B_g)}\right|
       \le C_w C_{\rm adj} N^{3/2}\varepsilon,\qquad
 |\mathcal V_N(B_h)-\mathcal V_N(B_g)|\le C'_w C_{\rm adj}N^2\varepsilon.
\tag{2}
\]
For fixed physical \(\tau\), suffices \(\varepsilon=o(N^{-3/2})\) for square-root transfer (and additive transfer to a bounded canonical limit) and \(\varepsilon=o(N^{-2})\) for unconditional additive transfer. Also projective empirical eigenphase measures can be coupled with mean unfolded torus transport cost ≤\(N C_{\rm adj}\varepsilon/4\); this vanishes for \(\varepsilon=o(N^{-1})\). Any use of that microscopic transport for other statistics needs their own continuity estimates, e.g. the separately proved circular microscopic transport stability result.

## 1. Exact affine selectors on the four actual low-feature points

Let \(\chi_1,\chi_2,\chi_3\) denote the three nontrivial parity characters (write the same \(\chi(y)\in\{\pm1\}\) for its value). In the real coefficient Hilbert space define four ideal bounded affine functionals
\[
    \ell_y(a)=\tfrac14\left(1+
          \sum_{\chi\ne0}\chi(y)
             \frac{\langle g_\chi,a_\chi\rangle}{\|g_\chi\|_2^2}\right),
                \qquad y\in H.
\tag{3}
\]
They satisfy \(\ell_y(g^z)=\mathbf1_{y=z}\), exactly the four-character Walsh inversion. Their linear parts have orthogonal blocks, hence norm ≤\(\sqrt3/(4\kappa)\le1/(2\kappa)\). The actual feature points are \(f_z=F(g^z)\). Form the 4-by-4 real matrix \(J_{yz}=\ell_y(f_z)\). Since \(\|f_z-g^z\|\le e_*M\),
\[
       |J_{yz}-\delta_{yz}|\le e_*M/(2\kappa),
          \qquad \|J-I\|_{\infty\to\infty}\le2e_*M/\kappa<1/2.
\]
The last follows from \(21C_{\rm inv}M^2e_*\le1/2\), \(C_{\rm inv}\ge6/\kappa\), \(M\ge1\). Hence \(J^{-1}\) exists with maximal absolute row sum ≤2 by the Neumann series. Define
\[
                     \widetilde\ell_y(a)=\sum_{y'\in H}
                                         (J^{-1})_{yy'}\ell_{y'}(a)
                                =c_y+\langle u_y,a\rangle.
\tag{4}
\]
Then \(\widetilde\ell_y(f_z)=\delta_{yz}\), exactly, with \(|c_y|\le1/2\), \(\|u_y\|\le1/\kappa\). This avoids a nonlinear four-atom scalar root inversion and is uniform in N. The map F itself need not commute with the half-shifts; these four selectors are fitted to the actual evaluated reference feature points \(f_z\).

## 2. Mixed full moment extraction and actual adjoint matching

For each real operator T on the one-copy Hermitian space let \(P_T=(T P_\ell)_\ell\) be its direct-sum probe column. Define the affine functional
\[
 \psi_y(T)=\widetilde\ell_y\big(L_N^\dagger(P_T-P)/\tau\big)
           =c'_y+\tau^{-1}\sum_\ell\langle r_{y,\ell},T P_\ell\rangle ,
 \quad r_y=(L_N^\dagger)^\ast u_y,\quad
 c'_y=c_y-\tau^{-1}\langle r_y,P\rangle.
\tag{5}
\]
Here \(\|r_y\|\le1/(4\kappa)\), so the sum of absolute rank-one coefficient weights of the linear part is bounded by \(\|r_y\|\|P\|/|\tau|\le\sqrt2/(4\kappa|\tau|)\); the constant satisfies
\(|c'_y|\le1/2+\sqrt2/(4\kappa|\tau|)\).
Precisely \(\psi_y(T_{g^z})=\widetilde\ell_y(F(g^z))=\delta_{yz}\).

Cancel the common bare on the right in each observed moment; their op norm errors still ≤ε. Contract the first full tensor moment by the constant \(c'_y\) and the second on its first slot by the linear rank-one sum in (5), keeping the full last operator slot. For a normalized rank-one matrix coefficient, this contraction is op-norm contractive, because it is compression by its unit source and range vectors tensor identity on the other slot. Summing the absolute weights and including the constant yields
\[
 \left\|\frac14\sum_z \psi_y(T_{h^z})T_{h^z}
                    -\frac14 T_{g^y}\right\|
             \le\left(\frac12+\frac{\sqrt2}{2\kappa|\tau|}\right)\varepsilon .
\tag{6}
\]
No exact equivariance of F or label preservation of higher iterates was invoked; this is a linear operation on the complete actual tensor moments.

Since the coefficient sign actions are isometries, \(\|h^z-g^{y_0+z}\|=D_g\) for every z. Lipschitz bound on F is at most \(1+e_*\le2\), so
\[
 |\psi_y(T_{h^z})-\delta_{y,y_0+z}|
     =|\widetilde\ell_y(F(h^z))-\widetilde\ell_y(F(g^{y_0+z}))|
     \le 2 D_g/\kappa .
\]
Thus the first term of (6) differs from \(T_{h^{y-y_0}}/4\) by norm at most \(2D_g/\kappa\), because all four adjoints have norm one in the real Hilbert space. Multiply (6) by four and substitute the bound for D_g. Restore the common right bare; normalized-HS real op norm equals the complexified op norm. This proves precisely (1).

## 3. Projective physical matrix and canonical/transport consequences

For physical unitaries U,V, let Q=U*V and λ_j its eigenvalues. The full adjoint op distance is \(\max_{i,j}|1-\lambda_i\overline\lambda_j|\). Fix any λ_j as a scalar c and obtain \(\|V-cU\|_\mathrm{op}\le\|\operatorname{Ad}V-\operatorname{Ad}U\|\). For the selected calibrated pin this gives projective op distance ≤\(C_{\rm adj}\varepsilon\) without any factor N, directly from (1), rather than using score Duhamel. Scalar phase \(c\) cancels absolute squared power traces. Unitary telescope and weighted vector norm triangle now give
\[
 |\sqrt{\mathcal V_N(B_h)}-\sqrt{\mathcal V_N(B_g)}|
       \le C_{\rm adj}\varepsilon \left(\sum_m m^2 w(m/N)\right)^{1/2}.
\]
The sum is \(O_w(N^3)\); the trivial energies bound \(O_w(N)\) gives the second part of (2). All constants fixed at fixed \(\tau,\kappa,M\).

For the phase metric, write eigenvalues \(\lambda_i=e^{2\pi i\theta_i}\) of \(cU\) and \(\mu_j=e^{2\pi i\phi_j}\) of V in orthonormal eigenbases \(v_i,w_j\). Then \(p_{ij}=|\langle v_i,w_j\rangle|^2\) is bistochastic, so \(p_{ij}/N\) couples the two normalized empirical angle measures. The exact ordinary HS identity gives
\[
     N^{-1}\sum_{ij}p_{ij}|\lambda_i-\mu_j|^2
             =\|V-cU\|_{2,\mathrm{norm}}^2\le C_{\rm adj}^2\varepsilon^2 .
\]
Since circular angle distance in turns \(d_{\mathbb T}(\theta,\phi)\le |e^{2\pi i\theta}-e^{2\pi i\phi}|/4\) by the sine chord bound, mean micro-unfolded cost of this coupling is ≤\(N C_{\rm adj}\varepsilon/4\) by Cauchy-Schwarz. This does not rely on ordered eigenphase matching or an external eigenvalue perturbation theorem. Rotation by c is allowed for uniform-origin/projective observations. It gives the stated sufficient \(o(N^{-1})\) precision for microscopic W1-stable tests only. No discontinuous unaveraged local statistic is automatically controlled.

**Boundary:** this strengthens the fixed-\(\tau\) metric inverse using full three tensor moments and three reference nonzero parity amplitudes, beyond the coefficient-only finite feature inversion. It relies on the earlier exactly proved low-feature response, not an assumption of affine independence of arbitrary large-dimensional atoms. Four-moment separated inverse can work with only two nonzero parity blocks, whereas the present three-moment quantitative theorem requires all three as in the actual native score. The original waveform condition remains fixed-support, common bare and calibrated pin; estimates do not follow from long-time deckwise moment proximity. The actual BGS limit still requires an appropriate dynamical comparison or direct proof.
