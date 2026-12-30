# The literal seventh geometric harmonic and effective entropy defects at the fixed physical kick

Work with exactly FM001's ordinary midpoint Hamiltonian \(g\), \(S=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right)\), \(G=S\Phi_g^\kappa\), \(\kappa=10^{-80}/(2\pi)>0\), \(H=\log(3+2\sqrt2)\), and its near-identity structural conjugacy \(\chi S=G\chi\). Write \(u\) for Haar on the bare torus, \(\pi=(\chi^{-1})_*dx\) for the actual area Gibbs measure in bare coordinates, \(\sigma=\pi*\check\pi\), and \(\widehat\pi(k)=\int e^{-2\pi i k\cdot z}\,d\pi(z)\). This is the \(t=1\) square-sector temperature of the pair-displacement theorem. For \(k=(7,0)\), at the *specified* physical parameter,
\[
 \left|\widehat\pi(k)+{441\pi^2\over5\sqrt2}\kappa\right|
       \le 10^{10}\kappa^{3/2},\qquad
 -630\kappa<\Re\widehat\pi(k)<-600\kappa,\qquad
 (600\kappa)^2<\widehat\sigma(k)<(630\kappa)^2 .                   \tag{1}
\]
In the constant in (1), the unadorned numerical \(\pi^2\) is the square of the circle constant. In particular
\[
        H-h(\pi)\ \ge\ (600\kappa)^2/2,\qquad
        H-h(\sigma)\ \ge\ (600\kappa)^4/2.                        \tag{2}
\]
These are effective **sufficient margins**, not assertions of optimality or of the exact entropy values. They are at the actual nonzero coupling, not just asymptotic perturbative coefficients with an unknown onset. The corresponding W6 sector observables concern the original unheated quantizer, not its eigenangle microscopic density.

## 1. Quantitative inverse conjugacy without differentiating it

Write \(\chi(x)=x+w(x)\) with the unique near-identity bounded periodic displacement. Let \({\cal L}w=w\circ S-Sw\), \(R(x)=S(\Phi_g^\kappa(x)-x)\). Then \({\cal L}w=R\circ({\rm id}+w)\). By FM001 (5),
\(\|X_g\|_\infty\le400,\ \mathrm {Lip}(X_g)\le3000\). The Euclidean projection norms on the two eigenspaces are \(<2\), \(\|S\|<7\) (the maximum singular value is \(<7\), e.g. column-sum/row-sum), \(\|S^{\pm j}\|\le\sqrt2\,\lambda^j<2\lambda^j\), \(\lambda=3+2\sqrt2\). The inverse Green formula, FM001 §3.1 or FM006 (11), is
\[
 ({\cal L}^{-1}f)_u=-\sum_{j\ge0}\lambda^{-j-1}P_u f(S^jx),
 \qquad
 ({\cal L}^{-1}f)_s=\sum_{j\ge1}\lambda^{-(j-1)}P_s f(S^{-j}x).
\]
Its uniform norm is bounded by \(2(1+\lambda)/(\lambda-1)<4\). The elementary flow integral gives \(\|R\|\le 2800\kappa\) and
\(\|R-\kappa S X_g\|\le 7\cdot3000\cdot400\,\kappa^2/2\). Set \(w_1={\cal L}^{-1}(SX_g)\). The preceding inverse implies
\[
 \|w\|_\infty\le 2\cdot10^4\kappa,\quad
 \|w-\kappa w_1\|_\infty\le
 4[7\cdot3000\cdot400/2+7\cdot3000\cdot2\cdot10^4]\kappa^2
       <2\cdot10^9\kappa^2 .                                     \tag{3}
\]
All bounds apply to periodic lifts and ordinary flat torus distances. By \(\min(800,3000r)\le\sqrt{800\cdot3000r}\), the \(1/2\)-Hölder seminorm of \(S X_g\) is \(<1.1\cdot10^4\). Applying the Green series using \(\|S^{\pm j}\|^{1/2}\le\sqrt2\,\lambda^{j/2}\) gives
\[
 [w_1]_{1/2}\le (1.1\cdot10^4)\,
     {2\sqrt2(\lambda^{-1}+\lambda^{1/2})\over 1-\lambda^{-1/2}}
           <2\cdot10^5 .                                          \tag{4}
\]
For \(v=\chi^{-1}-{\rm id}\) exactly \(v=-w\circ\chi^{-1}\). Thus \(\|v\|\le 2\cdot10^4\kappa\) and, by (3) and (4),
\[
 \|v+\kappa w_1\|_\infty
 \le 2\cdot10^9\kappa^2+2\cdot10^5\sqrt{2\cdot10^4}\,\kappa^{3/2}
 <4\cdot10^7\kappa^{3/2}.                                       \tag{5}
\]
No derivative in the spatial coordinates of \(\chi\) or \(\chi^{-1}\), and no absolute continuity of either map, is used.

## 2. An isolated true Fourier coefficient

In FM001 (1), \(\cos(14\pi q)\) contributes \(1/2\) to \(g_k\), \(r(q)/10\) contributes \(-1/20\). The \(\sin(2\pi q)\,r(q)\) term gives zero at \(k\): the \(\cos(12\pi q)\) and \(\cos(16\pi q)\) pieces have equal coefficients and opposite contributions there. The \(p\)-dependent and constant terms give zero. Thus \(g_k=9/20\), and all Fourier modes of \(g\) have vertical component of absolute value at most one. For every \(j\ne0\), the vertical component of \((S^\top)^j(7,0)\) has magnitude at least 28: the first forward/backward values are \(28,-28\), and its magnitude increases by the same positive-matrix recurrence in either direction. Thus only \(j=0\) contributes at \(k\) in the Green series. With \(J(k_1,k_2)=(k_2,-k_1)\), \((X_g)_k=2\pi i Jk\,g_k\) and
\[
 (w_1)_k=-P_u(X_g)_k,\quad
 P_u={1\over2}\begin{pmatrix}1&\sqrt2\\ 1/\sqrt2&1\end{pmatrix},
 \qquad k\cdot P_uJk=-49/\sqrt2 .
\]
Expanding \(\int e^{-2\pi ik\cdot(z+v(z))}\,dz\) to first order yields \(2\pi i\kappa\, k\cdot(w_1)_k=4\pi^2\kappa\, (k\cdot P_uJk) g_k\).
The error is at most \(2\pi |k|\,4\cdot10^7\kappa^{3/2}+(2\pi |k|\,2\cdot10^4\kappa)^2/2<10^{10}\kappa^{3/2}\) at \(\kappa<10^{-80}\). Since \(600+1<441\pi^2/(5\sqrt2)<630-1\), this proves (1), including the complex modulus bounds for \(\widehat\pi(k)\) required for \(\widehat\sigma(k)=|\widehat\pi(k)|^2\).

## 3. Dissociated harmonic pressure and literal sector selection

Put \(f(z)=\cos(2\pi k\cdot z)\). The vectors \(k_j=(S^\top)^j k,\ j\ge0\), are dissociated for coefficients \(0,\pm1\): project on an unstable left eigenvector of \(S^\top\) not orthogonal to \(k\), and the last nonzero \(\lambda^j\) dominates the sum of all earlier values since \(\lambda>2\). Thus by Haar orthogonality the integral of
\(\prod_{j<m}(\cosh(s)+\sinh(s) f(S^jz))\) equals \(\cosh(s)^m\). By the secant-line bound \(e^{s x}\le\cosh(s)+x\sinh(s)\) for \(-1\le x\le1\), valid for both signs of \(s\), it follows that
\(\int e^{s S_m f}\,du\le\cosh(s)^m\).

The exponential rate of this Haar integral equals \(P_S(s f)-H\): this is the Gibbs-cylinder comparison of FM006 §2 (the argument for (6) for the Hölder pair \(0,sf\) and the ordinary pressure normalization). More explicitly on a mixing Markov coding, the Gibbs cylinder mass for potential zero is comparable to \(e^{-Hm}\); distortion of \(S_m(s f)\) on each length-\(m\) cylinder is bounded independently of \(m\). The normalized \(s f\)-Gibbs cylinder masses sum to one, forcing the integral to be \(\asymp_s e^{m(P_S(sf)-H)}\). The zero-potential pushforward is bare Haar, not the physical area Gibbs measure. Therefore for every invariant probability \(\nu\),
\[
 H-h(\nu)\ge s\int f\,d\nu-\log\cosh s
      \ge s\int f\,d\nu-s^2/2
\]
for all real \(s\). Take \(s=\int f\,d\nu\) and use (1) with \(\nu=\pi,\sigma\) to get (2).

The \(t=1\) native pair mass \(q_{m,1}\) of (1) of the pair-displacement theorem tends weakly to \(\sigma\), so its true seventh cosine tends to the strictly positive interval of (1). For all full roots one can sharpen the weak error to \(O(m/N^2+e^{-cm})\): use the period-uniform pointwise amplitude comparison and the exponential classical area-weighted periodic theorem against the fixed Hölder function \(e^{-2\pi i k\cdot\chi^{-1}x}\); the difference between inverse unstable multiplier and \(|\det(I-DG^m)|^{-1}\) is relative \(O(e^{-cm})\). Its pushforward factor has squared Fourier coefficient. Removing proper roots and same-cycle partners costs another \(O(e^{-cm})\), as in the main theorem. No effective value for this last convergence constant or an actual numerical tower onset is asserted.

For the explicit set \(A_m=\{d:m^{-1} S_m f(d)\ge b\}\), \(b=10^5\kappa^2\), the true squared-sector pair law assigns probability \(1-O(e^{-cm})\), since the mean lies strictly above \(b\) and the Gibbs-factor deviation theorem applies. The selected bare *fraction* satisfies the effective rate bound
\[
 \limsup m^{-1}\log(|A_m|/|\Gamma_m|)\ \le\ -b^2/2 .
\]
Indeed the periodic-orbit pressure of the numerator tilt is \(P_S(s f)\), the denominator rate is \(H\), and the preceding pressure bound with \(s=b\) applies. It is not necessary to assert dissociation modulo each finite periodic group; Haar dissociation enters the pressure estimate before the periodic limit. Independently optimized translation estimators of subexponential diagonal cost put exponentially little mass there by (7) of the pair-displacement theorem. This does not control the remaining signed pair sum or select a microscopic eigenangle process.

**Sources and scope.** FM001 §1 (correct ordinary-midpoint symbol), §3 (5) and §3.1; FM006 §§2,4,5 (pressure cylinder comparison, Green inverse and support of the same symbol); the weighted periodic equidistribution source and the actual per-sector amplitude sources of TRACE651; the companion factor-entropy theorem, source 62f6057d. FM006 (5) already computes an asymptotic pressure curvature in a different potential; it explicitly does not certify its Taylor remainder at this fixed kick. We use a first-order inverse-conjugacy bound for a single bare Fourier coefficient and a sign-insensitive tensor-square diagnostic, not an asserted effective evaluation of FM006 (5).
