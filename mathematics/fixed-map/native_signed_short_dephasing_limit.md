# Short signed dephasing and the connected Hamiltonian rectangle

**BGS-TRACE-1054.**

Let \(U=e^{iN\tau A}M\), \(N=41^n\), \(\tau=10^{-80}\), be the unaltered zero-boundary map, \(A=\operatorname{Op}_N(g)\) its centered, nonzero actual Hamiltonian, and \(\mathcal Q=\operatorname{Ad}_U\). All matrix norms and traces are normalized by \(N\). Set \(A_d=\mathcal Q^d A\), \(B_r=A A_r\), \(C_d=A A_d\). Given any complex scalars \(\alpha_j\) on a consecutive block of \(J\) dates, \(\sum_j\alpha_j=1\), put \(Y_{\alpha,r}=\sum_j\alpha_j\mathcal Q^j B_r\). Its actual Floquet eigenbasis diagonal is the same as the diagonal of \(B_r\), so \(p_A(r)=\|\operatorname{diag}_U B_r\|_{2,N}^2\le\|Y_{\alpha,r}\|_{2,N}^2\). The previous elementary \(1/J\) positive coefficient floor used nonnegative \(\alpha_j\) and a positive Fejér average in r. The conclusion here includes all complex signed \(\alpha_j\) chosen independently of r and averaging just the positive Heisenberg band with its canonical weight. No lower bound on \(p_A\) itself or numerical value of a rare exact Pell clock is asserted.

Let \(w(t)=16(1-4|t-3/2|)_+^2\), \(w_r=w(r/N)\), \(W_N=\sum_r w_r\). Then for some \(c_*,c,C>0\) depending only on the fixed map and all sufficiently large N,
\[
   \frac1{W_N}\sum_{r>0} w_r\|Y_{\alpha,r}\|_{2,N}^2
       \ \ge\ c\sum_j|\alpha_j|^2
       \ \ge\ c/J,\qquad 1\le J\le c_*\log N.                 \tag{1}
\]
Uniform weights attain the same order \(O(1/J)\). The statement also holds with constants for any fixed nonnegative compactly supported weight of bounded-variation derivative and positive integral, on a positive relative time interval; and with canonical weights restricted to any fixed arithmetic progression of physical clocks. The \(\alpha_j\) may depend on \(N\), but not on the outside clock \(r\); a cross term with two different filters is not in general a nonnegative upper bound on the actual diagonal.

## 1. Exact signed Gram kernel

Using the convention \(\langle X,Y\rangle=\operatorname{tr}_N(X^*Y)\), cyclicity gives
\[
 \langle B_r,\mathcal Q^d B_r\rangle
   =\operatorname{tr}_N(A_0A_dA_{r+d}A_r)
   =\operatorname{tr}_N(C_d U^r C_d^* U^{-r}).
\]
Thus the average on the left of (1) is the quadratic form on \(\alpha\) of the Hermitian Toeplitz matrix with diagonal sequence
\[
 \Gamma_N(d)=W_N^{-1}\sum_{r>0} w_r
          \operatorname{tr}_N(C_d U^r C_d^*U^{-r}) .
\]
Write \(c_d^N=\operatorname{tr}_N C_d\) and \(C_d^\circ=C_d-c_d^NI\). The cross terms with \(I\) vanish identically, not just asymptotically. In an eigenbasis of U the remaining trace is a Fourier coefficient of the positive finite measure \(\mu_d=N^{-1}\sum_{a,b}|(C_d^\circ)_{ab}|^2\delta_{\theta_a-\theta_b}\) up to the harmless orientation of the gap. It gives the identity
\[
 \Gamma_N(d)=|c_d^N|^2+e_d,\qquad
 e_d=\int \kappa_N(\pm x)\,d\mu_d(x),\qquad
 \kappa_N(x)=W_N^{-1}\sum_{r>0}w_r e^{irx}.                    \tag{2}
\]
Here \(e_d\) need **not** be nonnegative; the canonical weights select a Heisenberg clock band rather than a positive angular kernel. We will bound its absolute value, including any cancellation. For the canonical tent, its derivative has fixed bounded total variation, so the sampled sequence has \(\sum_r|\Delta^2 w_r|=O(N^{-1})\) (integrate the derivative difference over adjacent mesh cells, including the corner and support ends). Twice summing by parts and using \(W_N\asymp N\) gives
\[
 |\kappa_N(x)|\le C(1+N^2 d(x,2\pi\mathbb Z)^2)^{-1}
\]
by combining with the trivial \(1\) bound. On a fixed progression \(r=u+d_0k\) the same argument applies to the \(d_0/N\) mesh and angular variable \(d_0x\); the bound has fixed finitely many equally spaced peaks, at the \(d_0\)-th roots.

## 2. Uniform native centered gap control for the entire logarithmic Toeplitz band

Define the stationary classical \(c_d=\int g(g\circ F^d)\). Smooth Weyl Egorov and product calculus approximate \(C_d^\circ\) by the quantization of \(h_d-c_d\), \(h_d=g(g\circ F^{\pm d})\), for \(|d|\le a\log N\) small. Moreover its quantum Fourier gap coefficient through \(|t|\le b\log N\) equals the centered classical autocorrelation of \(h_d-c_d\), with power-small \(O(N^{-\eta})\) error uniform in \(d,t\), by the same calculus. The fixed derivative norms used are \(O(e^{C(|d|+|t|)})\); choose \(a,b\) sufficiently small constants for the explicit logarithmic Egorov corridor. Also \(c_d^N=c_d+O(N^{-\eta})\) there.

The following covariance summability is the part that avoids logarithmic size loss for moving \(d\). For \(d\ge0\), \(1\le t\le d\), in the four-point expectation at dates \(0,t,d,d+t\) isolate the centered \(g_0\) from all future factors across the gap \(t\). Truncate the actual area Gibbs coding of each of the four fixed smooth factors to radius \(\lfloor t/4\rfloor\) cylinders (uniform exponential approximation). The future product is a bounded function of one finite future block, regardless of length or blanks. The stationary *relative* two-cylinder mixing estimate, expanded on the two partitions, decouples it with error \(O(e^{-c t})\) independent of \(d\); the first mean is zero, up to the same truncation error. Centering also costs \(c_d^2=O(e^{-2cd})\), summable across \(t\le d\) uniformly in \(d\). For \(t>d\), separate the two blocks \([0,d]\) and \([t,t+d]\) across gap \(t-d\); the same proof gives \(O(e^{-c(t-d)})\) for the centered covariance. For \(d<0\), stationarity shifts the product to \(h_{|d|}\). The \(t=0\) term is uniformly bounded because g is bounded. The stationary relative mixing with constants independent of both word lengths is the Gibbs distortion/rank-one estimate used in physical_native_raw_asynchronous_crossover.md §5 and physical_native_raw_leclerc_pressure_prefix.md §5. This proves an absolute classical covariance sum bounded independently of \(d\). It is the same short-symbol mechanism as equation (4) of the native Hamiltonian transport proof, applied here to the one-hop gap of \(C_d^\circ\).

Consequently \(\sum_{|t|\le b\log N}|\widehat\mu_d(t)|=O(1)\) uniformly over \(|d|\le a\log N\). Convolving with the positive Fejér kernel of degree \(b\log N\) shows \(\sup_{I:|I|\le1/(b\log N)}\mu_d(I)\ll(\log N)^{-1}\): on that arc the kernel is bounded below by \(c\log N\) after centering. This also applies to every arc of length \(1/N\). Sum \(|\kappa_N|\) on consecutive \(1/N\) cells around its peak(s), using its summable square denominator decay, to get
\[
      \sup_{|d|\le a\log N}|e_d|=O(1/\log N).                \tag{3}
\]
This stays true for any fixed residue progression. It uses no microscopic density estimate for the actual unweighted spectrum.

## 3. A genuinely positive spectral floor despite arbitrary signed filters

The correlation sequence \(c_d\) is real even, exponentially decaying and positive definite, as the orbit of the centered real g under the actual classical unitary on \(L^2\). Its spectral density \(h(x)=\sum_d c_d e^{idx}\) is nonnegative, real analytic and not identically zero because \(c_0=\int g^2>0\). Nonnegativity also follows from the positive approximate spectral measures of its finite Fejér kernels. A nontrivial real-analytic circle function has only finitely many zeros, and hence is strictly positive a.e. Its self-convolution with the reflected copy,
\[
    f(x)=(h*\widetilde h)(x)=\sum_d |c_d|^2 e^{idx},
\]
is strictly positive at every \(x\) (the two full-measure positivity sets overlap). It is continuous on the compact circle, so its minimum \(\lambda_*>0\) is a fixed map constant, no effective size required. Parseval then gives
\[
 \sum_{j,k}\bar\alpha_j\alpha_k |c_{k-j}|^2
  =\int f(x)\left|\sum_j\alpha_j e^{ijx}\right|^2\frac{dx}{2\pi}
  \ge \lambda_* \|\alpha\|_{\ell^2}^2
\]
(up to the even sign convention). The difference from the exact Hermitian \(\Gamma_N\) matrix has row and column sums of absolute values at most \(C J/\log N\) by (2), (3) and \(|c_d^N-c_d|=O(N^{-\eta})\). Hence choose \(c_*\le a\) sufficiently small that its operator norm is at most \(\lambda_*/2\) for \(J\le c_*\log N\). This proves (1); the second inequality is Cauchy with \(\sum\alpha=1\). The upper bound for uniform \(\alpha\) uses the finite supremum of \(f\) and the same matrix error.

Thus any signed short **linear dephasing estimator tested by a squared HS norm** has the same optimal averaged floor on this subset of the original Heisenberg clocks. It is not the scalar \(d=0\) term alone that forces the floor once signs are allowed; it is the strictly positive full **classical two-time power convolution**. A method that cancels this floor must either use an actual longer-time mechanism or subtract/model the off-commutant classical contribution before the squared-norm inequality. Subtracting the classical Toeplitz kernel from the Gram without such an argument is not justified: at finite N the phase frequencies of \(\Gamma_N\) are single original Floquet differences whereas \(|c_d^N|^2\) carries four-phase frequencies, so positivity of this formal difference is not guaranteed. This proof neither estimates \(\nu^{A,2}_N([-R/N,R/N])\) at Haar scale nor controls the isolated bare return clocks.

## Connected two-time target: the short square is genuinely summable after removing both baselines

There is a useful exact identification of what a longer signed argument would need to control. Put
\[
 R_N(d,r)=\operatorname{tr}_N(A_0A_dA_{r+d}A_r),\qquad
 L_N(d,r)=R_N(d,r)-|c_d^N|^2-|c_r^N|^2,\quad c_d^N=\operatorname{tr}_N(A A_d).
\]
Exchange \(d,r\) conjugates the first term; the baselines are symmetric. On the literal classical dynamics, the corresponding \(L(d,r)\) is absolutely summable on all of \(\mathbb Z^2\), with exponential absolute decay in \(\max(|r|,|d|)\), rather than merely summable on each line. To prove this, by stationarity and commutativity of the classical products reduce to \(r\ge d\ge0\). Isolating the centered earliest factor at gap \(d\) bounds the four-point expectation by \(C e^{-cd}\); each subtracted baseline is also \(O(e^{-2cd})\). Independently, separating the pair of blocks \([0,d]\) and \([r,r+d]\) across gap \(r-d\) approximates that expectation by \(c_d^2\) with error \(C e^{-c(r-d)}\), and \(c_r^2\) obeys the same bound. These are precisely the uniform block estimates of §2. Taking the better bound gives \(C e^{-c\max(d,r-d)}\le C e^{-cr/2}\). The axes suit the adjacent-block estimate, with the origin bounded trivially. This argument uses two different block separations, not a division by an individual classical covariance.

For actual \(|r|,|d|\le a'\log N\), take \(a'\) small enough that logarithmic Egorov and product calculus apply uniformly through \(|r+d|\le2a'\log N\). They give \(L_N(d,r)=L(d,r)+O(N^{-\eta})\); thus any two normalized time weights supported respectively on \(|r|\le H\), \(|d|\le J\), with sup norms \(O(1/H)\) and \(O(1/J)\), have connected average \(O((H J)^{-1}+N^{-\eta})\) when \(H,J\le a'\log N\). No corresponding estimate at \(H,J\asymp N\) is being inferred.

The exact finite late-\(d\) mean of the same connected diagnostic is also explicit:
\[
 \operatorname{Ces\grave aro}_d L_N(d,r)
 = p_A(r)-|c_r^N|^2-\operatorname{Ces\grave aro}_d|c_d^N|^2.
\]
Indeed \(R_N(d,r)=\langle B_r,\mathcal Q^d B_r\rangle\), whose late mean is its exact projection norm onto the commutant. The first difference \(p_A(r)-|c_r^N|^2\) is nonnegative, the squared centered Floquet diagonal of \(B_r\). For the literal projectively independent simple spectrum (TRACE-1005) the last mean is
\[
  \left(N^{-1}\sum_a |A_{aa}|^2\right)^2
            +N^{-2}\sum_{a\ne b}|A_{ab}|^4,
\]
because the nonzero ordered gaps have no exact coincidences. This last formula has no onset estimate. These identities distinguish a real withdrawal of both classical baselines from simply signing a short filter. They suggest a connected rectangle term as the target for a long-clock argument, but do not give its sign, its averaged microscopic size, or an unweighted form-factor estimate.

For a genuinely rare bare clock this yields an explicit two-signature test with no density-one qualifier. The \(A^2\) diagonal QE bound proved in the native Hamiltonian transport gives \(c_0|q_r|\le\sqrt{p_A(r)}+O((\log N)^{-1/2})\), with \(c_0=\int g^2>0\). The exact late baseline just displayed is \(O((\log N)^{-2})\): the first term by the centered \(A\) conjugation-average variance, the second by \(\sum_{a,b}|A_{ab}|^4\le\|A\|^2\operatorname{Tr}A^2=O(N)\). Consequently a fixed order-one \(|q_{jT}|\) requires either an order-one actual Hamiltonian echo \(|\operatorname{tr}_N(A A_{jT})|\) or a strictly positive order-one late mean of the connected rectangle at that specific \(jT\). More quantitatively, over the cumulative bare return shell with \(O(q)\) clocks from the native Hamiltonian transport proof,
\[
 \sum_{r\in\mathcal R_{N,q}}w(r/N)|q_r|^2
 \le C_\tau\sum_{r\in\mathcal R_{N,q}}w(r/N)
   \left(|c_r^N|^2+[\operatorname{Ces\grave aro}_d L_N(d,r)]_+\right)
       +O_\tau(q/\log N).
\]
Use \(p_A(r)=|c_r^N|^2+\operatorname{Ces\grave aro}_d L_N(d,r)+O((\log N)^{-2})\) and square the QE inequality. For fixed q, suppressing the two explicitly distinguished signatures at those dates would imply that all of their native rare unmarked energy tends to zero. This statement does not evaluate either signature.
