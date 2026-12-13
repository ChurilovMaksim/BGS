# One signed quadrature of the original Heisenberg graph

**BGS-TRACE-687.** This proof uses [the split-line Fejer bridge](physical_native_split_line_fejer_bridge.md).

## W7. One signed quadrature of the actual remaining graph

This addendum concerns the **unaltered** phases, not the diagnostic
arrays of the phase-precision obstruction. Use W1–W19 and write
\(\mathbf b_x=(\operatorname{Re}\beta_m(x),\operatorname{Im}\beta_m(x))^t\),
\(\mathbf Z_m=(\operatorname{Re}Z_m,\operatorname{Im}Z_m)^t\).
For a real matrix A put \(\operatorname{sym}(A)=(A+A^t)/2\).
In the remaining graph (W2), replace
\(\operatorname{Re}(\beta_m(x)\overline{\beta_m(y)})\) by
\(\operatorname{sym}(\mathbf b_x\mathbf b_y^t)\), keeping exactly
the same windows, lag weights and deletions. Denote the resulting
real symmetric matrix by \(\mathsf P_{m,H}(z)\), with eigenvalues
\(\lambda_{m,H}^-(z)\le\lambda_{m,H}^+(z)\). Its trace is the
original \(P_{m,H}(z)\). A change in the common phase conjugates the
matrix by a rotation, so both eigenvalues are convention independent.
The smaller eigenvalue is the least signed graph evaluated on
\(\operatorname{Re}(e^{-i\theta}\beta_m(x))\operatorname{Re}(e^{-i\theta}\beta_m(y))\)
over angles \(\theta\) **at that clock**. It is not a fixed sector of
the original conjugated-product sum.

### W7.1. Isotropy of every same-orbit rotation

For all integer rotations r and arbitrary centers c,d, uniformly
on a fixed clock band, one has
\[
 \left|\sum_{x\ {\rm primitive}}\beta_m(x)^2
                  K_N(x-c)K_N(F^r x-d)\right|\le C e^{-c_1m}.        \tag{W20}
\]
To see this, on the full group apply the representation used in W6
directly at dimensions N and \(2N\) and at the *same* clock m:
\[
 \beta_m(H_{\rm conj}X)^2
    =c'\lambda^{-m/2} b_{2N,m}(X)
                       \exp\big(2A_{N,m}(X)-A_{2N,m}(X)\big),
                     \qquad |c'|=1 .
\]
The action cancels exactly, including the winding half-sign.
The exponent has bare Wiener norm at most \(.001m+O(1)\);
each window costs \(\exp(O(\sqrt N))\) by W6. The second window
is pulled back through \(L^r\) on bare coordinates, isometric in
the Wiener norm **without** a loss growing in r. Use the integer-plane
all-character cap \(2N\). Removing imprimitive roots costs only their
exponentially small squared mass times the two window suprema.
This proves (W20) with no assumption about the scalar trace.

By cyclic invariance the same-orbit matrix at a rotation r uses
\(\mathbf b_x\mathbf b_x^t\), and
\[
 \mathbf b_x\mathbf b_x^t
 =\tfrac12 |\beta_m(x)|^2 I_2+
   \tfrac12\begin{pmatrix}
      \operatorname{Re}\beta_m(x)^2 & \operatorname{Im}\beta_m(x)^2\\
      \operatorname{Im}\beta_m(x)^2 &-\operatorname{Re}\beta_m(x)^2
   \end{pmatrix}.
\]
In this display the real and imaginary parts apply to the **square**.
Thus each such subtotal is its scalar trace times \(I_2/2\) up to
an exponentially small error, including short rotations.

### W7.2. An actual one-eigenvalue law

Write \(\mathbf Y_j=(\operatorname{Re}Y_j,\operatorname{Im}Y_j)^t\),
\[
 \mathsf C_{0,m}=\frac1T\sum_j \mathbf Y_j\mathbf Y_j^t,\quad
 \mathbf d_j=\frac1H\sum_{r<H}\mathbf Y_{j+r}-\mathbf Z_m,\quad
 \mathsf D_{m,H}(z)=\frac1T\sum_j\mathbf d_j\mathbf d_j^t .
\]
These two matrices are positive semidefinite and have traces
\(C_{0,m}\) and \(D_{m,H}(z)\). The first is independent of z by (W7).
Applying the real version of (W9) in each direction and polarizing
gives the exact full-pair matrix identity. Use (W20) and W4's
work on the same-orbit scalar, W6's signed imprimitive estimate
and (W1) for the other removals. The result is
\[
 \mathsf P_{m,H}(z)+\frac{m}{2N^2}I_2+\frac{\mathsf C_{0,m}}H
    =\mathbf Z_m\mathbf Z_m^t+\mathsf D_{m,H}(z)
           +O_{\rm op}\!\left(\frac{\log N}{N^2}+
                                 \frac{\log N}{HN}\right).            \tag{W21}
\]
The least eigenvalue of \(\mathbf Z_m\mathbf Z_m^t\) is **exactly zero**
regardless of the unknown trace. In particular at the full period
\(H=T\), when \(\mathsf D_{m,T}=0\), uniformly at every clock and center,
\[
 \lambda_{\min}(\mathsf P_{m,T}(z)+\mathsf C_{0,m}/T)
                         =-\frac{m}{2N^2}+O(\log N/N^2).              \tag{W22}
\]
For \(2\le H\le T\), set \(e_{N,H}=N/(H\log N)+\log N/H+\log N/N\).
Using the variational inequalities for eigenvalues and (W10)–(W11)
on the two positive errors gives
\[
 \begin{split}
 \sup_z\sum_{m\in I_N}\big(-m/(2N^2)-\lambda_{m,H}^-(z)\big)_+
          &\le C e_{N,H},\\
 \frac1T\sum_{\ell<T}\sum_{m\in I_N}
     \left|\lambda_{m,H}^-(z_0+v_\ell)+m/(2N^2)\right|
          &\le C e_{N,H}.                                            \tag{W23}
 \end{split}
\]
Indeed the lower deviation costs only \(C_{0,m}/H\) and the displayed
remainder in (W21); the upper deviation costs \(D_{m,H}\) and the
same remainder. This is a signed estimate for one extremal quadrature
of the remaining graph even at \(H=o(T)\).

For the canonical w of W5 and \(H\log N/N\to\infty\), one obtains
\[
  \min_{\ell<T}\sum_m w(m/N)\lambda_{m,H}^-(z_0+v_\ell)=-2+o(1).
\]
The same sum is \(-2+o(1)\) for all but a vanishing fraction of the
listed centers. The constant follows from \(N^{-2}\sum_m m\,w(m/N)
=3W_N/2\to4\). For the other eigenvalue, (W21) gives the same
two-sided transfer with reference
\(|Z_m|^2-m/(2N^2)\), not a value independent of the trace. In particular
\[
 \min_{\ell<T}\sum_m w(m/N)\lambda_{m,H}^+(z_0+v_\ell)
                        =V_N-2+o(1).
\]
This follows directly from (W21), not by subtracting two minima.
Thus the CUE band target for the remaining larger quadrature is
\(+2/3\), while one unconditional contribution is \(-2\). The sum
of the two targets is \(-4/3\). A strict upper bound \(2/3-\delta\)
on the larger-quadrature sum at just one common center, for a fixed
\(\delta>0\) on an infinite subsequence, would give a genuine plateau
deficit by (W21) and the clipping argument of W5. No such upper bound
is proved here. Nor does the result replace the sum of per-clock
minima by a minimum in a common phase orientation over the band.
