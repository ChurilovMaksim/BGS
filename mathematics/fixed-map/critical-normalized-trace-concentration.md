# Conditional normalized complex trace concentration throughout the critical band

**Registry:** BGS-TRACE-1734. Scoped analytic result; independent mathematical review and finite certificates; mandatory exact-head checks remain pending.

This corollary identifies an actual probabilistic scalar observable of the compatible finite-grid return at critical strength, not merely its operator norm. It is not a statement at a fixed pinned characteristic.

Use the same native centered family as the critical-window-effective-channel theorem. Write \(V_{h,m,x}=B_m(x)W_{Jh}\) at the genuine compatible fibre \(D_mx=h/N\), \(V_0=M_N^mW_{Jh}\), and normalized trace \(\operatorname{tr}_N=\operatorname{Tr}/N\). For any fixed \(B<\infty\), \(0<a<A<\infty\), uniformly in \(0\le N\beta^2\le B,\ aN\le m\le AN\), real \(\beta\) and every compatible \(h\),
\[
 \boxed{\quad
   \mathbb E_{h,m}\left|
      \operatorname{tr}_N V_{h,m,x}
            -e^{-\sigma_g^2m\beta^2/2}\operatorname{tr}_N V_0
                    \right|^2 \longrightarrow0,\qquad
           \sigma_g^2=\frac{1650797}{4000000}.
    \quad}                                                     \tag{1}
\]
The expectation is the **uniform positive** average on the full single specified genuine fibre (no average over h). Consequently, uniformly in every parameter above, the probability of deviation by any fixed \(\epsilon>0\) tends to zero, and every fixed bounded-moment polynomial in the complex normalized trace and its conjugate has the deterministic comparison in (1). In particular if \(N\beta^2\to b\) and \(m/N\to a_0>0\) and \(m\) is a bare scalar-resonance multiple, at h=0 the trace after dividing by the scalar bare phase converges in probability and in all fixed \(L^p\), \(p>0\), to \(e^{-a_0\sigma_g^2 b/2}\). At arbitrary h,m the deterministic comparison is the actual \(\operatorname{tr}_N V_0\) times attenuation; it need not have an independent limit.

**Proof.** The actual complex mean is known exactly in TRACE1609, in this very common-cover gauge:
\[
  \mathbb E_{h,m}\operatorname{tr}_N V_{h,m,x}
                    = Z_{N,m}(\beta)\operatorname{tr}_N V_0.
\]
There the magnetic scalar has uniformly
\(Z_{N,m}(\beta)=\Lambda_N(\beta)^m+O(4000\cdot.975^{m-1})\),
\(\Lambda_N(\beta)=1-\tfrac12\sigma_g^2\beta^2+O(|\beta|^3)\).
At bounded \(m\beta^2\) and positive Heisenberg clocks, \(m|\beta|^3=O(N^{-1/2})\); using the principal logarithm near 1 proves
\(Z_{N,m}(\beta)=e^{-\sigma_g^2m\beta^2/2}+o(1)\), uniformly even as a **complex** identity for the centered score. A retained scalar score term \(g_0\) contributes \(e^{im\beta g_0}\) on both sides of the actual coherent comparison and may simply be restored.

For the second moment in precisely the same fibre use the degree-one effective operator theorem:
\[
 \mathcal M_{h,m}^{(1)}
       =e^{-m\beta^2\bar G_{N,1}}\rho_1(V_0)+o_{2\to2}(1).
\]
Its error is uniform. In the normalized single-Weyl basis \(\bar G_{N,1}\) is diagonal, with scalar eigenvalues
\(\lambda_s(a_s)=\sigma_g^2(1-r_s(a_s))\) for conductor \(p^s\), and zero at the identity. At conductor \(s>S_n=\lfloor n/2\rfloor\) the simple untwisted stationary bound gives \(\sup|r_s(a_s)|=O(N^{-1/4})\). The remaining low-conductor labels, including zero, have count \(\le p^{2S_n}\), hence fraction \(\le1/N\) in the \(N^2\)-dimensional HS space. All eigenvalues are nonnegative and at most \(2\sigma_g^2\). Thus by a scalar Lipschitz bound uniform in bounded \(m\beta^2\),
\[
 N^{-2}\|e^{-m\beta^2\bar G_{N,1}}-e^{-m\beta^2\sigma_g^2}I\|_1
           = O(N^{-1/4}+1/N).
\]
There is no claim of unnormalized trace-norm closeness. Since the right bare factor acts unitarily on normalized HS, and the trace of the ordinary adjoint superoperator is \(|\operatorname{Tr}V|^2\), we have
\[
\begin{split}
 \mathbb E_{h,m}|\operatorname{tr}_N V_{h,m,x}|^2
 &=N^{-2}\operatorname{Tr}_{\mathcal K_1}\mathcal M_{h,m}^{(1)}\\
 &=e^{-m\beta^2\sigma_g^2}N^{-2}
                 \operatorname{Tr}_{\mathcal K_1}\rho_1(V_0)+o(1)\\
 &=e^{-m\beta^2\sigma_g^2}|\operatorname{tr}_N V_0|^2+o(1).
\end{split}
\]
The \(o_{2\to2}(1)\) of the effective operator gives an \(o(1)\) only after dividing the trace by the **exact dimension \(N^2\)**. This is the norm distinction essential to the proof.

Combining this second moment with the coherent complex mean, put \(z_* = e^{-\sigma_g^2m\beta^2/2}\operatorname{tr}_N V_0\); since \(|z_*|\le1\),
\[
 \mathbb E |\operatorname{tr}_N V-z_*|^2
   = \mathbb E|\operatorname{tr}_N V|^2
                      -2\Re(\bar z_*\mathbb E\operatorname{tr}_N V)+|z_*|^2=o(1).
\]
The uniformity is inherited from both the raw matrix-valued partial trace and the scalar coherent law, with no phase/index relabeling between them. Chebyshev gives probability; all fixed powers follow since both complex numbers lie in the closed unit disk, so any fixed polynomial is uniformly Lipschitz there. At a bare resonance and h=0, \(\omega_N=\operatorname{tr}_N M_N^m\) has unit modulus, so dividing all terms by it gives the stated phase-aligned law. This statement even supplies conditional concentration when the bare marked trace is zero.

**Scope.** This is about almost every point under the actual conditional finite-grid measure and is uniform in the deck, but the exceptional set in a given fibre can include a distinguished point. It gives no probability or randomness to the pinned twist. Small error for a normalized trace whose physical unnormalized magnitude could be \(N\) is not a claim about a Frobenius or scalar Haar trace law at Heisenberg scale. In particular at the finite critical parameter \(b>0\), the nonzero coherent trace on a resonant sector is consistent with the previously proved large strong-norm obstruction. The much stronger original BGS pinned limit at fixed \(t=10^{-80}\) remains outside this window.
