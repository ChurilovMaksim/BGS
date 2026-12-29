# Strictly subcubic singular rank after a squared-logarithmic time: time-tapered purifications

**Registry:** BGS-TRACE-1833. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

This result improves the upper bound on the singular rank of the actual broad hard Green monitor at an explicitly logarithmic-power time, not that of the freely evolved tensor or unmonitored form factor. Let \(D=PQP\) on the literal four-leg retained Hilbert space, with the option of removing its reducing two-dimensional permutation subspace. All conventions, \(N=41^n\), \(\tau=10^{-80}\), \(\lambda=3+2\sqrt2\), collision dimension \(D_2\), and constants below are those of TRACE-1307, 1312, 1318, 1603. Write \(L=\log N\), \(\zeta=10^{-160}\), \(d_*=4-(1/2+\zeta)D_2<3-10^{-161}\).

There is a fixed \(C_*>0\) such that at \(m_*=\lceil C_* L^2\rceil\),
\[
   \#\{j:\sigma_j(D^{m_*})\ge 1/2\}\le C N^{d_*}.                  \tag{1}
\]
Consequently there is \(R_N=O(N^{d_*})\) such that for every integer \(t\ge0\), with the ordinary zero padding,
\[
   \sigma_{R_N}(D^t)\le 2^{-\lfloor t/m_*\rfloor/2}.              \tag{2}
\]
The truncated SVD with rank \(<R_N\) has nuclear remainder bounded by \(N^4\,2^{-\lfloor t/m_*\rfloor/2}\). In particular any prescribed fixed \(O_A(N^{-A})\) nuclear accuracy already holds at every \(t\ge C_A L^3\); on a positive Heisenberg band the remainder is \(O(N^4 e^{-cN/L^2})\). The approximating subspace can depend on \(t\). No normality, algebraic-eigenvalue lower bound, or fixed-radius strictly subcubic count is inferred.

## 1. A weighted family of actual surviving columns

Fix \(m=m_*\) and \(s=1/2\). The estimates below display the dependence on \(s\) to clarify where this fixed choice is used, not to assert an arbitrary moving-threshold theorem. Let \(X:\mathbb C^M\to\operatorname{ran}P\) be an isometry onto the full right singular subspace of \(D^m\) at level \(s\). If \(M=0\) the upper bound is trivial. For \(0\le t\le m\) put \(V_t=D^t X\). All columns remain in the physical hard range (and in the reducing complement if chosen), \(\|V_t\|_{\rm op}\le1\), and \(s^2 I\le V_t^*V_t\le I\) since the final norm already has the lower bound. Let
\[
  W_t=Q V_t-V_{t+1}=(I-P)Q V_t,\quad e_t=\|W_t\|_{\rm HS}^2
  \quad(0\le t<m).
\]
Orthogonality gives \(\sum_{t=0}^{m-1}e_t=M-\|V_m\|_{\rm HS}^2\le M(1-s^2)\).

Use a deterministic real tent taper. Set \(\ell=\lfloor m/4\rfloor\), \(b_t=\max(0,\ell-|t-2\ell|)\) on the integers, and \(a_t=b_t/\sqrt{\sum b_u^2}\). For all sufficiently large tower levels, \(\ell\ge1\), and its support is \(\ell<t<3\ell\). Since \(\sum b_u^2=(2\ell^3+\ell)/3\) and \(\sum (b_{t+1}-b_t)^2=2\ell\),
\[
    \sum a_t^2=1,\quad \max_t a_t^2\le C/m,\quad
    \sum (a_{t+1}-a_t)^2\le C/m^2.                                 \tag{3}
\]
The support has room on both sides for all future signed tests of length \(O(L)\). Neither constants nor support depend on the input singular frame.

Set \(\rho_t=V_tV_t^*/M\), \(Z=\sum a_t^2\operatorname{Tr}\rho_t\in[s^2,1]\), and
\[
    \Gamma=\frac{1}{MZ}\sum a_t^2 V_tV_t^*,\qquad
    \Phi=\frac1{\sqrt{MZ}}\sum a_t\,\operatorname{vec}(V_t)\otimes |t\rangle .
\]
Then \(\Phi\) is a unit vector on the physical four-leg space times the source and time ancillary factors. Tracing out both ancillary factors gives exactly the normalized positive physical density \(\Gamma\), with \(\Gamma\le I/(MZ)\). Different times are orthogonal *only in the time register*, not in the physical space.

For the temporal test take the global unitary \(Q\otimes I_{\overline{\mathbb C^M}}\otimes S\) where \(S|t\rangle=|t+1\rangle\) on a finite cyclic register of length \(m+3\). All nonzero terms and their adjacent differences are strictly interior, so cyclic arithmetic has no wrap term. At time \(t+1\) in the difference of the two purifications, the numerator column is \(a_t W_t+(a_t-a_{t+1})V_{t+1}\). Orthogonality in the time register, Minkowski, (3), and the exact sum of losses give
\[
 \|(Q\otimes I\otimes S)\Phi-\Phi\|\le
  \frac{C}{s}\left(\frac1m+\sqrt{\frac{1-s^2}{m}}\right).          \tag{4}
\]
This need not hold for \(Q\otimes I\otimes I\), or for any individual singular vector or time. The physical density obtained after applying this particular ancillary unitary is still exactly \(Q\Gamma Q^*\).

## 2. First exit before or after a tapered date; average before estimating

For any \(h=O(L)\) under consideration and every \(t\) in the taper support, \(0\le t-h\le t+h\le m\). Let \(B\) be a subset of middle packet centers for which at one assigned signed date \(j\in[-h,h]\), \(\|P Q^j\Gamma_z\|^2\le C_B N^{-B_0}\). The notation \(\Gamma_z\) here means the normalized physical product coherent vector, not the density. Choose \(B_0\) arbitrarily large and fixed. We claim its probability under the tight-frame Husimi measure of \(\Gamma\) is bounded by
\[
 \mu_\Gamma(B)\le
 C\frac{N^{4-B_0}}{M s^2}
 +C\frac{h^2(1-s^2)}{s^2m}.                                       \tag{5}
\]
Indeed for \(0\le j\le h\),
\[
 V_t=Q^{-j}V_{t+j}+\sum_{a=1}^j Q^{-a} W_{t+a-1},
\]
and for \(0\le j\le h\) in the negative sign,
\[
 V_t=Q^{j}V_{t-j}-\sum_{a=1}^j Q^{a-1} W_{t-a}.
\]
Thus both signs use actual forward hard losses on available dates. No compressed inverse is used. On an escaped center the first term in the adjoint-tested vector has norm at most \(C_B^{1/2} N^{-B_0/2}\), since \(V_{t\pm j}\) is a contraction in the hard range. Each of the remaining terms, at a fixed \(t,a\) and sign, is the **same** loss operator for every class with a longer assigned date. Using the frame-tail inequality \(\sum_{\rm those\ classes}N^{-4}|\Gamma_z\rangle\langle\Gamma_z|\le I\) after Cauchy over at most \(h\) terms shows that at this \(t\) their squared contribution is at most \(C h\sum_{k=t-h}^{t+h-1}e_k\). The first term contributes at most \(C N^{4-B_0}\), because the total frame weight is \(N^4\). Multiply by \(a_t^2/(MZ)\) and sum. Each fixed \(e_k\) is counted at most \(2h\) times, with weight at most \(C/m\), and \(\sum e_k\le M(1-s^2)\). This yields (5), also for a subset of all geometrically escaping centers. The case \(h=0\) has no loss term.

Let \(Y(z)=\operatorname{dist}(u_g(z),0)\) be the structural signed total and \(J_0=\lfloor3L/(8\log\Lambda)\rfloor\) the uniform rough clock of TRACE-1318. For \(0\le h\le J_0\), the complement of \(\{Y\le C\lambda^{-h}\}\) has a witnessed exit by the true hard packet estimates and small-lift geometry. Apply (5), then integrate the geometric shells using the next smaller radius for their mass, as in the inverse-log-squared algebraic companion. The convergent sum \(\sum_{h\ge0}\lambda^{-2h}(h+1)^2\), the initial outer shell, the terminal \(N^{-b}\) ball, and \(M\ge1\) imply
\[
       \int Y^2\,d\mu_\Gamma
          \le C\frac{1-s^2}{s^2m}+C N^{-b}/s^2                     \tag{6}
\]
for a fixed \(b>0\). Constants here and below are independent of \(C_*\); large \(m\) only improves (3) and leaves the fixed \(O(L)\) tested windows unchanged.

## 3. One-leg flatness and a positive super-half collision mass

For the two genuine fixed anchor holonomies \(R_v\) of TRACE-1318, its native subcritical winding approximation and \(2-2\Re e(v\cdot u_g)\le C_v Y^2\) turn (6) into the Hilbert-space purification estimate
\[
 \|(R_v\otimes I)\Phi-\Phi\|\le
       (C/s)\bigl(\sqrt{(1-s^2)/m}+N^{-b'}\bigr).
\]
For the temporal test use (4), including the shift of the time register. For each of these three tests and each physical leg, reshape \(\Phi\) and the compared purification as rectangular matrices \(X_i,Y_i\) from all remaining legs/registers into that leg. Their products with their adjoints are the true one-leg marginal \(\rho_i\) of \(\Gamma\) and \(U_i\rho_iU_i^*\), respectively. The square-root comparison
\[
 \|\sqrt{X_iX_i^*}-\sqrt{Y_iY_i^*}\|_{\rm HS}
                  \le\sqrt2\|X_i-Y_i\|_{\rm HS}
\]
follows by self-adjoint block dilation and the scalar modulus inequality in two spectral bases, proved explicitly in the algebraic companion. This applies to arbitrary ancillary systems; it removes the extra fourth root that would result from using a trace-distance perturbation first. Applying the genuine one-copy logarithmic gap of TRACE-1316 on the traceless square-root component and converting back to trace norm, exactly as there, gives
\[
   \|\rho_i-I/N\|_1\le \frac{CL}{s}
       \left(\frac1m+\sqrt{\frac{1-s^2}{m}}+N^{-b'}\right).          \tag{7}
\]

Let \(T=\lfloor(1/2+\zeta)L/\log\lambda\rfloor\). The TRACE-1318 area-good, signed prefix condition guarantees fixed spare expansion for every signed leg through \(T\), except for an inverse-power fraction on each ordinary grid. By (7), the probability under \(\mu_\Gamma\) of failing on any leg is bounded by four times that marginal error plus \(o(1)\). Every remaining center outside the structural ball \(Y\le C\lambda^{-T}\) has a buffered true hard exit on one signed date through \(T\). Use (5) at \(h=T\) on just those good centers. For \(s=1/2\) and \(m=\lceil C_*L^2\rceil\) it follows that
\[
 \mu_\Gamma(Y\le C\lambda^{-T})
 \ge 1-C_1 C_*^{-1/2}- C_2 C_*^{-1}-o(1).
\]
Choose \(C_*\) sufficiently large, after the fixed native constants, so that the right side is at least \(1/2\) for large \(N\). There is no assumption that a state in a long-power singular space is an eigenstate. The density cap \(\Gamma\le I/(Ms^2)\) and the actual grid collision law at radius \(C\lambda^{-T}\) now give \(M\le C s^{-2}N^4\lambda^{-T D_2}\le C N^{d_*}\), proving (1).

## 4. Exterior powers, longer times and scope

Take \(r_N=\max(1,\#\{j:\sigma_j(D^{m_*})\ge1/2\})\), \(R_N=2r_N\). At most \(r_N\) singular values of the block exceed \(1/2\), and all are \(\le1\). If \(R_N\) is within the dimension,
\[
 \|\bigwedge^{R_N} D^{m_*}\|
       =\prod_{j\le R_N}\sigma_j(D^{m_*})\le (1/2)^{R_N-r_N}.
\]
Use multiplicativity of exterior powers and submultiplicativity of their operator norms on full blocks in \(t\), bounding the remaining shorter block by one. Since \(\sigma_{R_N}(D^t)^{R_N}\le\|\bigwedge^{R_N}D^t\|\), this proves (2). In the other dimension case zero padding is trivial. The dimension times the first discarded singular value bounds the nuclear tail. Independently, if \(R_N\) algebraic eigenvalues have modulus at least \(e^{-c_1/m_*}\), then Schur triangularization gives exterior spectral radius at least \(e^{-c_1R_N}\) for the block. Taking \(c_1<\tfrac12\log2\) contradicts the preceding exterior norm bound. Choosing \(c>0\) sufficiently small converts this to the annulus \(\{|z|\ge 1-c/L^2\}\), agreeing with, not strengthening, the direct algebraic proof.

TRACE-1318 had strict subcubic singular rank at positive **Heisenberg times** and arbitrary *fixed* inverse-power approximation there. The separate smooth stopped proof supplies a larger \(O_\epsilon(N^{3+\epsilon})\) rank with arbitrary inverse-power approximation already at a **logarithmic** block and an almost-cubic upper at each fixed algebraic radius. Here the block is squared-logarithmic, the rank is strictly subcubic, and the long-power tail is exponentially small in \(t/L^2\); the fixed-radius strictly subcubic conclusion remains open. The time-tapered purification, two-sided first-exit budget averaged before estimating, and the explicit singular-frame normalization are essential. This is not a proof of a high-sector norm gap or of unmonitored spectral statistics.

**Source lineage.** Direct native TRACE-1307, TRACE-1312, TRACE-1318 (SHA-256 `216e4f4fa192906a1f316739291bd7e1f40c9b8c0a90ff8a39eec98fe6ce393c`), TRACE-1603; the shared finite frame accounting (capped-pressure SHA-256 `6226f3d5690a2dd67909aa387e1a40a11b1688ec643042b0615ea4b66142096c`) and the immediately preceding multiscale/purification algebraic proof (`2bb73294e301fbd3385bdca7d24cf110abc9594581086ed7e377ca5b31d47cf7`). No new external load-bearing theorem. The cited earlier scoped native proofs remain dependencies rather than consequences of numerical tests.
