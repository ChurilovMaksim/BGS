# A lower bound for the unmarked no-meeting subtotal with a positive clock

Registered scope: **BGS-TRACE-870**.

Let \(d\) be the number of native physical ports, \(d/N\to4/7\), \(\mu=N/d\), and \(\Phi(w)\) the actual uncut inner return. The no-meeting operator \(T\) is the doubled return compressed off the paired equal-label space at each aligned return date. For fixed return count \(h\) let \(b_{h,m}\) be the equal physical-duration diagonal coefficient of \(\operatorname{Tr}T^h\) (both shores have duration \(m\)). Use the exact retained multiplier
\[
  \beta_h=\frac{(1-e^{-2h/d})^2}{(2h)^2}.
\]
For \(V_1\) a normalized nonnegative smooth positive-definite compact profile, for instance the autocorrelation of a nonzero compactly supported smooth nonnegative function, set \(V_B(t)=V_1(t/B)\), \(V_1(0)=1\). With this uncut profile, for every \(\varepsilon>0\) one can choose a sufficiently large fixed \(B\) such that
\[
 \liminf_{N\to\infty}
 \sum_{h,m\ge h}\beta_h V_B((m+\mu h)/N)\,b_{h,m}
 \ge Q_*-\log 2-\varepsilon,\qquad
 Q_*=\frac14\sum_{\ell=1}^\infty \frac{(1-e^{-2\ell})^2}{\ell^2}.
\]
Here \(Q_*=0.34572727435\ldots\), and the right-hand side is approximately \(-0.34741990621-\varepsilon\). This improves the trivial lower bound \(-\log 2\) by evaluating a guaranteed positive full-trace part. It is not a positivity claim and does not impose a lower macroscopic time cutoff.

## A sharp circle Poisson minimum

For every unitary \(d\)-by-\(d\) matrix \(A\), let \(r=e^{-a/d}\), \(a>0\), \(P_r(\theta)=(1-r^2)/(1+r^2-2r\cos\theta)\). Then
\[
  \frac1{d^2}\sum_{h\ge1} r^h |\operatorname{Tr}A^h|^2
  \ge \frac1{e^a-1}.
\]
To see this take the normalized Fejér polynomial \(F_d(\theta)=\sum_{|j|<d}(1-|j|/d)e^{ij\theta}\). Regard it as a polynomial of \(x=\cos\theta\), put \(t=(r+r^{-1})/2\), and denote its value at \(t\) by \(L=F_d(t)=\sum_j f_j r^j\) with \(f_j=(1-|j|/d)_+\). The function
\[
  H=P_r(1-F_d/L)
\]
is an algebraic polynomial of degree at most \(d-2\), since \(P_r=(1-r^2)/(2r(t-x))\). It minorizes \(P_r\) on the real circle because \(F_d\ge0\). Its nonnegative-frequency coefficients equal \(r^n-L^{-1}\sum_j f_j r^{|n-j|}\ge0\), since \(r^nL=\sum_j f_j r^{n-j}\) by symmetry and \(r^{|n-j|}\le r^{n-j}\). Add the exact diagonal correction \(d(P_r(0)-H(0))\) to the lower bound \(d^2\widehat H(0)\) for the pair potential. At equally spaced \(d\)th roots every off-diagonal difference is a zero of \(F_d\), and all nonconstant harmonics of \(H\) have vanishing power sum; hence the regular polygon attains the bound. Expanding its Poisson energy gives the displayed \(r^d/(1-r^d)\) after subtracting the constant coefficient and dividing by two.

## Retain a finite range of actual port and physical clocks

Fix \(a_0>0\) and \(a\in[a_0,4]\). For \(D=\lfloor Hd\rfloor\) the convolution \(P_r*F_D\) has Fourier coefficients \(r^{|h|}(1-|h|/D)_+\). Pointwise \(|(\log P_r)'|\le \sqrt r/(1-r)\le 2d/a_0\) for large \(N\). Fejér mass outside angular distance \(\delta/d\) is \(O((H\delta)^{-1})\), so
\[
 P_r*F_D \ge \kappa P_r,\qquad
 \kappa=e^{-2\delta/a_0}(1-O((H\delta)^{-1})).
\]
Choose first small fixed \(\delta\), then large fixed \(H\), making \(\kappa\) as close to one as desired. Apply this inequality to the spectral pair potential, subtract its \(h=0\) coefficient, and discard the Fejér factors \(\le1\) on the nonnegative \(h\)-terms:
\[
  \frac1{d^2}\sum_{1\le h\le D} r^h|\operatorname{Tr}A^h|^2
     \ge \kappa\left(\frac12+\frac1{e^a-1}\right)-\frac12 .
\]

Apply this for each real physical angle \(\theta\) to the unitary \(A=\Phi(e^{i\theta})\). Writing \(\operatorname{Tr}\Phi(w)^h=\sum_m t_{h,m}w^m\), common-angle Parseval gives the exact equal physical-duration square \(\sum_m|t_{h,m}|^2\). The actual native cyclic contour bound, with prescribed \(h\) port dates treated as forced dirty halos, gives [TRACE-860, Native Herglotz](physical_native_lone_pair_spectator_clocks.md)
\[
 |t_{h,m}|\le (h/m)\,C \rho^m C_1^h\binom mh,\qquad 0<\rho<1.
\]
There are only \(O(h)\) extra dirty dates, not a constant raised to the full physical length. For \(h\le Hd\le HN\) and \(m>MN\), the logarithm of \(C_1^h\binom mh\) is at most \(m\lambda\log(eC_1/\lambda)\) with \(\lambda=h/m\le H/M\). Choose \(M\) so large after \(H\) that this is at most \(-m\log\rho/2\). The tail of \(|t_{h,m}|^2\) is then exponentially small uniformly in the chosen finite port band.

It follows that the complete weighted physical sum
\[
 \sum_{h,m\ge h}\beta_h V_B((m+\mu h)/N)\,|t_{h,m}|^2
\]
has lower limit at least \(Q_*-\varepsilon\) when \(B\) is fixed sufficiently large. Indeed use the nonnegative mixture \(\beta_h=d^{-2}\int_{[0,1]^2}e^{-2(u+v)h/d}\,du\,dv\), temporarily discard \(a=2(u+v)<a_0\), apply the port truncation and the native physical tail, then keep the compact retained clocks with \(m/N+h/d\le M+H\); there \(V_B\ge1-o_B(1)\). The removed corner contributes at most \(a_0/4\) to the proposed lower constant, since \((e^a-1)^{-1}\le1/a\) and the density of \(a\) below 2 is \(a/4\). Take \(a_0\) small, then \(H,M,B\) in that order, then \(N\to\infty\). The remaining integral is
\[
  \int_{[0,1]^2}\frac{du\,dv}{e^{2(u+v)}-1}
       = \frac14\sum_{\ell\ge1}\frac{(1-e^{-2\ell})^2}{\ell^2}=Q_*.
\]

The exact joint positive-profile contact estimate of [TRACE-867](physical_native_signed_gram_joint_abel.md) bounds the associated \(Y-T\) coefficient sum in absolute value by \(\int_{[0,1]^2}[2(u+v)]^{-1}\,du\,dv=\log2\), since \(\widehat V_B\) is nonnegative of normalized mass one. Subtract this from the full positive lower bound to obtain the asserted unmarked no-meeting lower. In particular positivity of the full trace is used but does not assert positivity of either contact or no-meeting terms. The consistently rounded shift can be treated by the same \(o(1)\) total-contact error and by continuity on the retained compact range for the positive trace lower.

The small shifted-time region \(t\le c(\log N)/N\) may be removed at \(o(1)\) cost with a smooth cutoff for sufficiently small \(c\): since \(m\ge h\), it forces \(h=O(c\log N)\); the same cyclic coefficient bound summed at \(|w|=1\) gives \(\sup_\theta|\operatorname{Tr}\Phi(e^{i\theta})^h|\le C_0^h\), so Parseval and \(\beta_h\le d^{-2}\) suppress its full contribution. The signed contact prefix is \(O(\log N/d)\) by the bounded log-phase and smooth kernel estimate of TRACE-867. No removal of a fixed positive macroscopic lower interval follows from this argument.

## Exact nonnegative stiffness defect

If \(\alpha_j\) are the phases of \(A\), the same minorant in fact gives an equality for the deficit from the regular polygon:
\[
 \frac1{d^2}\sum_{h\ge1} r^h|\operatorname{Tr}A^h|^2
  =\frac1{e^a-1}
  +\frac1{d^2}\sum_{j=1}^{d-2}\widehat H(j)|\operatorname{Tr}A^j|^2
  +\frac1{2d^2 F_d(t)}\sum_{b\ne c}
          P_r(\alpha_b-\alpha_c)F_d(\alpha_b-\alpha_c).
\]
The two corrections are nonnegative. For each fixed \(0<\eta<2\pi\), the last term is bounded below by
\[
  (1-o(1))\frac{a}{a^2+\eta^2}
  \left(\frac{\operatorname{sinc}(\eta/2)}
                  {\sinh(a/2)/(a/2)}\right)^2
     \frac{\#\{(b,c):b\ne c,\ |\alpha_b-\alpha_c|_{2\pi}\le\eta/d\}}{d}.
\]
Indeed on these gaps \(P_r\ge(1-o(1))2ad/(a^2+\eta^2)\), \(F_d\ge d\,\operatorname{sinc}^2(\eta/2)\), and \(F_d(t)\le d[\sinh(a/2)/(a/2)]^2\). The error is uniform on compact positive \(a\)-ranges. The finite-clock Fejér lower and native duration tail retain this correction in the same broad positive profile after averaging the actual common angle. No uniform nonzero lower on that native ordered close-gap count is supplied here; a finite observation about \(U_N\) alone does not establish a stable angle-averaged microscopic gain for \(\Phi\).
