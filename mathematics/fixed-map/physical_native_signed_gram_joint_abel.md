# Signed temporal-exclusion Gram bounds at the microscopic radius

Registered scope: **BGS-TRACE-867**.

Actual application: \(Y=\Phi_+\otimes\bar\Phi_-\) is the doubled native return at boundary angles, \(P=P_\Delta\) projects onto paired equal labels and has rank \(d\), \(Q=I-P\), \(T=QYQ\) on the complement. The algebra below holds for any finite-dimensional unitary \(Y\) and this rank. It does not assume microscopic phase mixing, does not determine the near-gap contact term, and does not infer a sign for the rough canonical clock kernel.

Let \(G(z)=P(I-zY)^{-1}P\) on the \(P\)-space. An inverse principal-minor identity gives \(\det G=\det(I-zT)/\det(I-zY)\). The logarithms are analytic at zero; for \(h\ge1\),
\[
 \operatorname{Tr}Y^h-\operatorname{Tr}T^h=h[z^h]\log\det G(z).
\]
Choose an orthonormal eigenbasis \(Y v_j=\lambda_j v_j\), \(w_j=Pv_j\), \(B_j=w_jw_j^*\). Thus \(\sum_j B_j=I_d\), and \(G=\sum_j k_j B_j\), \(k_j=(1-z\lambda_j)^{-1}\).

## A signed microscopic angular derivative

Set \(r=|z|<1\), \(m_j=\Re k_j\) and \(C=\Re G\). Here \(m_j\ge1/(1+r)\). Writing \(G=C^{1/2}(I+iD)C^{1/2}\) with \(D=D^*\), the normal matrix \((I+iD)^{-1}\) has spectrum on the circle with center and radius \(1/2\). Consequently
\[
  \Re[(k_j^2-k_j)\operatorname{Tr}(G^{-1}B_j)]\le \pi_j c_r(m_j),\qquad
  \pi_j=m_j\operatorname{Tr}(C^{-1}B_j),\qquad
  c_r(m)=m-\tfrac12-\frac1{1+r}+\frac1{2(1+r)m}.
\]
Indeed on the circle the maximum of \(\Re(a u)\) is \((\Re a+|a|)/2\); apply this to \(a=k_j^2-k_j\) in the vector \(C^{-1/2}w_j\), and use \(|k_j-1|=r|k_j|\), \(2m_j-1=(1-r^2)|k_j|^2\). Since \(m_jB_j\preceq C\) and \(B_j\) has rank at most one, \(0\le \pi_j\le1\); summing gives \(\sum_j\pi_j=d\). The function \(c_r\) is increasing on its domain. Therefore the exact signed derivative \(\Re\operatorname{Tr}(G^{-1}zG')\) is at most the sum of the \(d\) largest values \(c_r(m_j)\), from the \(d\) closest phase gaps to the angle of \(z^{-1}\). At equal return angles and real \(z=r\), the same-angle stationary pairs provide at least \(d\) exact zero gaps, giving the cap \(dr/(1-r)\).

At \(z=e^{-a/d}e^{iy/d}\) with fixed \(a>0\), separate the eigenvalues by \(|\arg(e^{iy/d}\lambda_j)|\ge R/d\), \(R\ge C a\). Since \(c_r(m_j)\le m_j-1/2\) there, the far part has upper bound \(O_a(d^2/R^2)\); hence its contribution to \(d^{-1}\partial_y\Im\log\det G\) is at most \(O_a(R^{-2})\). This classification is applied to terms of the derivative at a fixed point, not differentiated as a cutoff. It is an upper bound only, not a bound on the magnitude of the far contribution.

A stronger version preserves dissipation. Write \(\delta=1-r\), \(\xi_j=e^{iy/d}\lambda_j\), and \(D_F=\sum_F B_j/|1-\xi_j|^2\). Put \(a_r=r\xi_j/(1-r\xi_j)^2\); the ratio to \(a_1=-|1-\xi_j|^{-2}\) is \(1+O(\delta/|1-\xi_j|)\), because
\[
 \frac{a_r}{a_1}-1=-\frac{(1-r)(1-r\xi_j^2)}{(1-r\xi_j)^2}.
\]
By normalizing the positive weights by \(D_F^{-1/2}\) on its range and applying Cauchy, \(zG'_F=-D_F+D_F^{1/2}E D_F^{1/2}\), \(\|E\|\le C_a/R\). Accretivity gives \(C\succeq c\delta D_F\), and with \(X=D_F^{1/2}G^{-1}D_F^{1/2}\), the identity \(\Re G^{-1}=G^{-*} C G^{-1}\) yields
\[
 \Re\operatorname{Tr}(G^{-1}zG'_F)
 \le -c\delta\|X\|_{\rm HS}^2+(C_a/R)\sqrt d\,\|X\|_{\rm HS}.
\]
Complete the square to recover the same normalized one-sided \(R^{-2}\) bound, retaining a negative quadratic term if desired.

## Stationary mass and the real Abel ray

At equal angles and \(z=r\), let \(E_0\) be the spectral projector of \(Y\) at 1 and \(S=PE_0P\). Then \(C\succeq S/(1-r)+(I-S)/2\) and \(0\preceq\Re G^{-1}\preceq C^{-1}\). The stationary part of the normalized real Abel contact sum is therefore between zero and
\[
 \frac{r}{d^2(1-r)}
 \sum_{j=1}^d \frac{s_j}{s_j+(1-r)(1-s_j)/2}\le
 \frac{r \operatorname{rank}E_0}{d^2(1-r)}.
\]
It cannot exceed the stationary mass already present in \(\sum_h r^h\operatorname{Tr}Y^h\). This separates the actual off-diagonal phase-gap terms in the possible positive contact excess; it does not control them, and does not assert a corresponding positivity property for the canonical squared tent.

## Short Gram contributions in a positive regularization

Define \(G_J=I+\sum_{j=1}^{J-1}(1-j/J)z^j PY^j P\). This is the angular Fejér convolution of \(G\); on \(|z|\le1\) it has real part at least \(I/2\). On the slightly larger disk \(|z|\le1+c/J^2\), the derivative bound \(O(J^2)\) gives real part at least \(I/4\). Since its norm is \(O(J)\), Cauchy's inequality for the analytic logarithm gives
\[
 |[z^h]\log\det G_J|\le C d\log(2J)\exp(-c'h/J^2).
\]
Thus the explicit positive regularization of short clocks has negligible Heisenberg coefficients for logarithmic \(J\). This is not an exponentiation of individual cumulant bounds for \(G\). The exact omitted scalar kernel is \(t(1-t^J)/(J(1-t)^2)\), \(t=z\lambda_j\); it retains the microscopic near-gap Cauchy contribution. In the actual return eigenbases its off-diagonal weights are \(w_{ab}(x)=\psi_a^+(x)\overline{\psi_b^-(x)}\) compressed to the diagonal ports. The signed near-gap leverage with those weights is the unresolved object.

## A joint positive physical-duration and port Abel test

Take boundary angles \(\theta,\sigma\) in radians with normalized Haar. Let \(\Phi_+=\Phi(e^{i(\theta+\sigma)})\), \(\Phi_-=\Phi(e^{i\theta})\) be the actual uncut one-port return on the two shores. Write \(Z_h=\operatorname{Tr}Y^h-\operatorname{Tr}T^h\); this is the meeting/contact contribution, not the complete spectral trace or the unmarked no-meeting contribution. For each fixed \(h\) its two unilateral physical-duration expansions are
\[
 Z_h(\theta,\sigma)=\sum_{m_+,m_-\ge h}c_h(m_+,m_-)
       e^{i(m_+-m_-)\theta}e^{im_+\sigma}.
\]
Return analyticity beyond the boundary (or first work at smaller radii and pass to the boundary) justifies the coefficient extraction. Shore swap and conjugation give \(c_h(n,m)=\overline{c_h(m,n)}\), so the diagonal coefficient is real. Unit boundary contractions give \(|Z_h|\le 2d^2\) and thus \(|c_h(m_+,m_-)|\le 2d^2\). For \(r,s\in(0,1)\) the joint diagonal sum is absolutely summable, bounded after taking absolute values by \(2d^2\sum_h(rs)^h/(1-s)\).

Take \(r=e^{-a/d}\), \(s=e^{-b/N}\) with fixed \(a,b>0\), and use the physical Poisson weight \(P_s(\sigma)=(1-s^2)/(1+s^2-2s\cos\sigma)\). Its Fourier coefficient at \(\pm m\) is \(s^{|m|}\), and it is nonnegative of normalized mean one. Integrating first in the actual common angle \(\theta\) selects exactly \(m_+=m_-\). Then
\[
 \frac1{d^2}\sum_{h\ge1,m\ge h} r^h s^m c_h(m,m)
 =\int \! \int P_s(\sigma)\,
       \frac1{d^2}\Re\operatorname{Tr}\bigl(G(r)^{-1}rG'(r)\bigr)
       \frac{d\theta\,d\sigma}{(2\pi)^2}.
\]
Here the radial derivative is in the port count variable \(z\) and \(G,T,Y\) depend on the indicated \(\theta,\sigma\). Taking the real part before or after the integrals is valid by the real diagonal coefficients and absolute summability. This is a joint physical-duration/equal-port-count test, with equality of the physical durations imposed by exact Fourier integration.

Because \(P_s\ge0\), the far-phase estimate survives integration with the same upper error \(C_a/R^2\). For any subset of gaps the absolute normalized current is at most \(1/[d\sinh(a/d)]\le1/a\): indeed \(|k_j^2-k_j|/\Re k_j\le2r/(1-r^2)\), \(|\operatorname{Tr}(G^{-1}B_j)|\le\operatorname{Tr}(C^{-1}B_j)\), and \(\sum\pi_j=d\). The Poisson mass at \(|\sigma|>L/N\) is \(O_b(1/L)\), so this joint test may further restrict to that true physical-angle scale with an \(O_{a,b}(1/L)\) error. This gives a one-sided reduction for a positive exponential physical-duration weight. It is not Abel positivity or the shifted compact canonical squared tent.

The adjacent fixed-count normalization \(h^{-2}\) would reproduce the displayed test exactly only with the extra port weight \((h/d)^2e^{-a h/d}\); for a \(k^{-2}\) normalization with \(k=2h\), use \(4(h/d)^2e^{-a h/d}\). No formal macro approximation is claimed. In particular a separate compact-clock all-lone linkage cannot be extended to this noncompact Abel test merely by notation.

## Harmonic-mean sufficient criterion (conditional, even in the port test)

The exact factorization \(m c_r(m)=(m-\tfrac12)(m-\frac1{1+r})\) gives the bound
\[
 \Re\operatorname{Tr}(G^{-1}zG')
 \le \left(\frac1{1-r}-\frac1{1+r}\right)
              \left(d-\tfrac12\operatorname{Tr}(\Re G)^{-1}\right).
\]
At equal angles and \(z=r\), the full normalized Abel score is at least \(r/[d(1-r)]-1/2\) by its at least \(d\) stationary modes and the real-resolvent floor. Therefore \(H_d=d^{-1}\operatorname{Tr}(\Re G)^{-1}\) with \(\liminf H_d>a\) would suffice for a strictly positive unmarked no-meeting port Abel limit inferior at \(r=e^{-a/d}\). This actual microscopic input is not established; known short times give only \(H_d\gtrsim(\log d)/d\). At the larger angular smoothing scale \(1/\log d\), the Fejér-smoothed operator is flat in normalized Hilbert--Schmidt norm and harmonic mean tends to one. Operator Jensen then gives the corresponding averaged lower bound for the unsmoothed inverse. This does not localize the estimate at microscopic angle or at the exact stationary point. Large near-gap trace alone is not the relevant obstruction, since PSD spikes affecting only \(o(d)\) directions can alter the normalized harmonic mean by \(o(1)\).

## Exact positive mixture for the retained half-turn contact factor

The retained half-turn factor admits the exact identity
\[
  \frac{(1-e^{-2h/d})^2}{(2h)^2}
     =\frac1{d^2}\int_0^1\int_0^1 e^{-2(u+v)h/d}\,du\,dv.
\]
Let \(V=\phi*\tilde\phi/\|\phi\|_2^2\) for any nonzero smooth compactly supported nonnegative real \(\phi\), \(\tilde\phi(t)=\phi(-t)\). Then \(V\) is real, smooth, compactly supported, and its Fourier transform is nonnegative. Draw a real relative angle \(\sigma\) in the positive probability measure \(N\widehat V(N\sigma)d\sigma/(2\pi)\), using \(\widehat V(\omega)=\int e^{-i\omega t}V(t)dt\). Only the physical angles passed to \(\Phi\) are reduced modulo \(2\pi\). For each \(u,v\) set the port variable \(z=e^{-2(u+v)/d}e^{i\mu\sigma}\) with \(\mu=N/d\), and then perform the same common \(\theta\)-average. Its diagonal mode at \(h,m\) contributes \(e^{i(m+\mu h)\sigma}\); integrating the **real** lift of \(\sigma\) gives the exact factor \(V((m+\mu h)/N)\), with no integer approximation to \(\mu h\).

Thus the signed contact contribution, with that exact retained multiplicity and shift, is
\[
 \sum_{h,m\ge h}\frac{(1-e^{-2h/d})^2}{(2h)^2}
             V((m+\mu h)/N)\,c_h(m,m).
\]
Its far shifted-gap contribution has the same one-sided \(O(R^{-2})\) bound with fixed profile. The absolute current bound \(1/[2(u+v)]\) is integrable over the unit square. For fixed \(d\) absolute interchange over \(h\) before extracting the physical coefficient follows also from \(d^{-2}|Z_h|\le2\) and \(\int(1-e^{-2(u+v)/d})^{-1}du\,dv<\infty\); then the fixed-\(h\) return analyticity justifies the \(\theta,\sigma\) coefficient manipulations, and compact support makes the resulting double series finite for each \(N\). The far leverage bound has a constant uniform for \(0<a=2(u+v)\le4\), using \(\delta d\le a\). This is an exact positive-definite clock profile for the contact term with the retained spectator factor, including physical small clocks. It does not extend an original all-lone approximation outside its established compact macro scope, nor handle a compact test supported away from zero.

## Obstruction to a universal bounded positive lift of a macro-only tent

Suppose a nonnegative test measure over the port and physical angles reproduces prescribed clock coefficients uniformly up to \(o(1)\), even if coefficients outside the permitted physical cone \(m\ge h\ge1\) are allowed to be arbitrary. On an integer ray \((h,m)=(n,\ell n)\) lying inside that cone, push the measure to the circle by the relative frequency \(\omega+\ell\sigma\). If the target profile vanishes for \(n\le cN\) and has a positive block of length proportional to \(N\) within \(n\asymp N\), denote the resulting circle measure by \(\nu\) and its mass by \(M\). These hypotheses apply to a ray crossing the support of the shifted canonical test; a fixed bounded nonzero factor \(e^{ah/d}\) on the positive block does not change them.

Let the uniform approximation error be \(\varepsilon_N=o(1)\). Fejér convolution of size proportional to \(N\) in the initial zero block shows that every arc of width \(1/N\) has \(\nu\)-mass at most \(C(M/N+\varepsilon_N)\). Indeed convolution is at most \(M+CN\varepsilon_N\), using the small nonzero Fourier coefficients with both signs, and the Fejér kernel is at least \(c'N\) on such an arc. Pick a smooth nonnegative Fourier multiplier \(\chi(n/N)\) with support compactly inside the positive block. Its trigonometric kernel has absolute value at most \(C N(1+N\,\operatorname{dist}(t,2\pi\mathbb Z))^{-2}\) by discrete summation by parts. The Fourier coefficients in the positive block then give
\[
    c''N\ \le\ \Re\sum_n\chi(n/N)\widehat\nu(n)
             \ \le C(M+N\varepsilon_N),
\]
where the upper bound follows by summing the kernel against the arc estimates. Hence the mass of any such lift is at least a constant times \(N\). This rules out a uniformly bounded positive **coefficientwise** extension to the macro-only tent by adding unobserved modes. It imposes no obstruction to a method using signed cancellations or a functional tailored to additional native information.

For the rounded clock \(q_h=\lfloor\mu h+1/2\rfloor\), the same profile changes the signed test by \(o(1)\). Write \(\mu=p/q\) in lowest terms, \(q\le d\). The sequence \(\delta_h=q_h-\mu h\) is \(q\)-periodic. The discrete Fourier \(\ell^1\) norm of \(e^{i\sigma\delta_h}-1\) is \(O(|\sigma|\log(q+1))\) for \(|\sigma|\le1\): multiplication by \(p\) permutes the sampled residues and the transformed Fourier frequencies, while the natural-order sequence has total variation \(O(|\sigma|)\); discrete summation by parts applies. An all-\(\sigma\) bound is \(2\sqrt q\) by Parseval. Each Fourier mode just rotates the port angle \(z/|z|\); the full complex normalized contact current is bounded by \(1/a\) there. Integrating the DFT weights against the scaled Fourier density of the compact smooth \(V\), and then over \(a=2(u+v)\), gives \(O(\log^2 N/N+\sqrt d/N)\) even under the weaker decay \(\widehat V(q_0)=O((1+q_0^2)^{-1})\). Thus the smooth positive-definite test permits the actual rounded shift as well, but this small error bound does not produce a positive lift of the canonical tent.

A smooth small-port-count cutoff also has a uniform total signed cost. Since \(G(z)\) is accretive, the imaginary part of its analytic \(\log\det G(z)\) stays between \(-\pi d/2\) and \(\pi d/2\). For any fixed smooth \(\chi\) supported in a bounded interval and equal to one near zero, the one-sided frequency kernel \(\sum_{h\ge1} h\,\chi(h/H)e^{ih\alpha}\) has \(L^1\) norm \(O(H)\): its second-difference \(\ell^1\) norm is \(O(1)\), and its maximum is \(O(H^2)\). The positive Fourier harmonics of \(\Im\log\det G\) are the holomorphic coefficients divided by \(2i\). Thus the normalized small-\(h\) contact subtotal with \(H=\varepsilon d\) costs \(O(\varepsilon)\), uniformly in the angle pair, radius and angular shift. A small shifted physical time \(t=(m+\mu h)/N\le2\varepsilon\) implies \(h=O(\varepsilon d)\). Incorporating \(V(t)\chi(t/\varepsilon)\), whose Fourier \(L^1\) norm stays bounded, gives the same \(O(\varepsilon)\) total signed cutoff error; the rounded case is handled by the preceding estimate for each fixed smooth cutoff. This bound concerns the entire signed contact test, not the signs of its near and far parts with a new cutoff imposed.
