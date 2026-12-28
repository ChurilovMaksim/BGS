# The true signed critical half-order transition: a one-sided singular Gaussian and a polynomial cancellation law

Use the original all-odd W6 Heisenberg band, true signed completed geometric-multiplicity layers \(c_q=C_{r,r-q}/(r!A^r)\), \(0\le q\le r\), and \(x=|\operatorname{Tr}U_N^m|^2/A\), as in the actual all-order symbol LS (ce000c736c816fe9d4dc5510f394677cf1fb3ebc9777e4622c753ddf01331606). Assume \(r\to\infty\), \(\log(1+r)=o(m)\), and a *true* transition sequence
\[
           \lambda_r=(x-2r)/\sqrt r\ \longrightarrow\ \lambda\in\mathbb R .
\]
This need not occur at every clock. Write \(s_q=(q-r/2)/\sqrt r\), \(p(s)=\sqrt{2/\pi}\,e^{-2s^2}\), \(W^\pm=\sum_q(\pm c_q)_+\), and
\[
 I(\lambda)=\frac{2^{-1/4}}{\pi^{3/2}}\int_{\lambda/4}^{\infty}
                       p(s)(s-\lambda/4)^{-1/4}\,ds>0.
\]
Then the two **actual sign measures** have the same finite weak limit
\[
 \frac{\sum_q(\pm c_q)_+\delta_{s_q}}{2^r e^{x/2}r^{-3/8}}\ \Longrightarrow\
 \frac{2^{-1/4}}{\pi^{3/2}}p(s)(s-\lambda/4)^{-1/4}
                       {\bf1}_{s>\lambda/4}\,ds .                                      \tag{1}
\]
Every fixed absolute moment converges in this normalization. In particular
\[
 W^\pm\sim I(\lambda)\,2^r e^{x/2}r^{-3/8},\qquad
 \frac{W^+-W^-}{W^++W^-}\sim
               \frac{e^{-\lambda^2/8}}{2\sqrt{2\pi}\,I(\lambda)}\,r^{-1/8}.            \tag{2}
\]
Both independently normalized sign laws converge to the probability obtained by dividing the right side of (1) by \(I(\lambda)\). This resolves a finite critical window left open by the macroscopic signed rate diagram PD (36f06f92): the mere equal exponential rates at \(\xi=2\) cannot prove (1) or even their mass ratio. It is not the central Gaussian for \(x=o(r)\), nor the bounded-lattice negative law for limiting \(2<x/r<4\). It concerns signed geometric orbit multiplicities, not eigenvalue-edge statistics, realization of the window, or the unmarked order-one ramp. Scalar Laguerre asymptotics themselves are classical (Tricomi 1949, Frenzen–Wong 1988, as credited in PD); what follows uses an elementary turning-to-oscillatory estimate with exact physical normalization and phase averaging on the integer lattice.

## 1. An exact Fourier line and uniform turning envelope

Put \(V_q=(-1)^qL_q\), \(F_q=e^{-x/2}V_q(x)\). For real \(x>0\) and integer \(q\ge0\), the exact convergent improper Fourier integral is
\[
 F_q=\frac1{2\pi}\int_{\mathbb R} e^{i\Phi_q(u)}
                    \frac{du}{\sqrt{1+u^2}},\qquad
 \Phi_q(u)=\tfrac x2 u-(2q+1)\arctan u .
\]
Indeed the rational factor before \(e^{i x u/2}\) equals \((1-iu)^q/(1+iu)^{q+1}\). Expand \(1-iu=2-(1+iu)\); the inverse Fourier transform of \((1+iu)^{-j-1}\) at \(x/2>0\) is \(e^{-x/2}(x/2)^j/j!\), by an upper-half-plane residue, also for the conditionally convergent \(j=0\). The finite sum is exactly the defining Laguerre polynomial with this sign. In particular there is no noninteger contour interpolation to normalize.

Write \(\mu=(4q+2-x)/x\). Then
\[
 \Phi'_q(u)=\tfrac x2 (u^2-\mu)/(1+u^2),\qquad
 \Phi''_q(u)=x(1+\mu)u/(1+u^2)^2.
\]
Uniformly for \(x\) large and \(|\mu|\le1/2\),
\[
 |F_q|\le C x^{-1/3}(1+x^{2/3}|\mu|)^{-1/4}.
 \quad\text{When }\mu<0,\qquad |F_q|\le C/(x|\mu|).                                \tag{3}
\]
Here is a direct proof. Work on \(u\ge0\), using conjugate symmetry on \(u\le0\). On any interval where the monotone derivative has constant sign and magnitude \(\ge D\), integration by parts of \(e^{i\Phi}/(i\Phi')\) gives \(O(1/D)\) with the decreasing amplitude \((1+u^2)^{-1/2}\): the reciprocal derivative and the amplitude have total variations bounded by their suprema. This includes the infinite tail by taking a finite endpoint and a limit. For \(|\mu|\le x^{-2/3}\), the interval \(0\le u\le2x^{-1/3}\) has trivial bound \(O(x^{-1/3})\); beyond it the increasing derivative is \(\ge c x^{1/3}\). For \(\mu<0\) the derivative is positive everywhere and at least \(x|\mu|/2\); when \(|\mu|\ge x^{-2/3}\) this bound is no larger than \(C x^{-1/2}|\mu|^{-1/4}\). Finally for \(\mu>x^{-2/3}\), outside \([\sqrt\mu/2,2\sqrt\mu]\) the first derivative has magnitude \(\gg x\mu\) separately on each side. Inside that interval the second derivative is \(\gg x\sqrt\mu\). Split away the interval where \(|\Phi'|\le(x\sqrt\mu)^{1/2}\), of length \(O((x\sqrt\mu)^{-1/2})\) by this second derivative, and integrate by parts on the two remaining pieces. This gives (3) on the last region too.

If \(|\mu|>1/2\) and \(x/r\to2\), then \(|q/r-1/2|\ge c>0\) eventually. There, the global bound \(|F_q|\le e(q+1)\) follows from the elementary generating-function Cauchy bound PD (4), also for \(q=0\). These estimates are upper bounds for the entire polynomial, even close to arbitrary moving zeros, and need no relative lower bound there.

## 2. Two separated saddles with exact amplitude on the diffusive count window

On a compact interval \(\lambda/4+\delta\le s_q\le B\), \(\delta>0\), we have \(\mu>0\), \(\mu\asymp r^{-1/2}\), and \(M=(x/2)\mu^{3/2}\asymp r^{1/4}\). Scale \(u=\sqrt\mu\,v\). The phase is \(M\Psi_\mu(v)\), with
\[
 \Psi_\mu'(v)=\frac{v^2-1}{1+\mu v^2},\qquad
 \Psi_\mu''(\pm1)=\pm \frac2{1+\mu}.
\]
Thus, uniformly on this compact \(s\)-window,
\[
 F_q=\sqrt{\frac{2}{\pi x}}\,\mu^{-1/4}
                   \cos\{\Phi_q(\sqrt\mu)+\pi/4\}
                   +O(\sqrt\mu/M).                                                    \tag{4}
\]
For explicit error control take fixed smooth cutoffs near \(v=\pm1\), contained in \(|v|\le2\). The phase and amplitude and finitely many derivatives on these compact neighborhoods are uniformly bounded, and the Hessians are bounded away from zero. The change of variable \(t=\operatorname{sgn}(v-v_*)\sqrt{2|\Psi_\mu(v)-\Psi_\mu(v_*)|}\) has uniformly smooth inverse on a smaller fixed neighborhood (factor out \((v-v_*)^2\) by Taylor's integral formula). The resulting compact smooth amplitude is its value at zero times a fixed cutoff equal to one near zero, plus \(t\) times a uniformly bounded smooth compact function; integrating the latter against \(e^{\pm i M t^2/2}\) gives \(O(M^{-1})\) by parts. The former contributes \((2\pi/M)^{1/2}e^{\pm i\pi/4}\) up to \(O(M^{-1})\), by the Gaussian Fresnel integral and a tail integration by parts. Off the two cutoffs in \(|v|\le2\) the derivative stays away from zero and derivatives are uniform. The remaining half-lines \(|v|\ge2\) cost \(O(M^{-1})\) uniformly as well: \(|\Psi_\mu'|\) is increasing in \(|v|\) and bounded below there, while \((1+\mu v^2)^{-1/2}\) has bounded total variation. All these estimates precede multiplication by \(\sqrt\mu/(2\pi)\). At the saddle the amplitude \(1/\sqrt{1+\mu}\) cancels the corresponding Hessian factor; the two conjugate terms give precisely (4).

Define \(\varphi(q)=\Phi_q(\sqrt{\mu(q)})+\pi/4\) on this positive-\(\mu\) interval, extending \(q\) to a real variable only in its phase. Differentiating at the stationary point gives exactly \(\varphi'(q)=-2\arctan\sqrt{\mu(q)}\). Its magnitude is monotone and comparable to \(r^{-1/4}\) on every such compact interval. Thus the two half-rectified cosines \((\pm\cos\varphi(q))_+\) have asymptotic mean \(1/\pi\) in the \(s_q\) lattice, against any continuous weight compactly supported there. In detail, for fixed nonzero integer frequency \(k\), consecutive increments \(k[\varphi(q+1)-\varphi(q)]\) are monotone, of one sign, bounded away from 0 by \(c_k r^{-1/4}\) and eventually strictly smaller than \(\pi/2\) in absolute value. Telescoping
\(e^{ik\varphi(q)}=(e^{ik\varphi(q+1)}-e^{ik\varphi(q)})/(e^{ik[\varphi(q+1)-\varphi(q)]}-1)\)
bounds each subinterval sum by \(C_k r^{1/4}\), since \(1/(e^{it}-1)=-1/2-(i/2)\cot(t/2)\) has total variation \(O_k(r^{1/4})\) on these monotone increments. Dividing by \(\sqrt r\) gives zero. Approximate a continuous weight by step functions and each continuous rectified cosine uniformly by trigonometric polynomials; its constant Fourier mode is \(1/\pi\). This treats all integer phase ties, never assigning an individual sign from a leading term near its zero.

At this scale \(\mu\sqrt r\to2(s_q-\lambda/4)\) uniformly on bounded \(s_q\) after meaning the difference tends to zero; hence the amplitude in (4) times \(r^{3/8}\) tends uniformly to \(2^{-1/4}\pi^{-1/2}(s_q-\lambda/4)^{-1/4}\) away from the boundary. The remainder is \(O(r^{-1/2})\) before rescaling. The symmetric binomial local limit \(\sqrt r\,2^{-r}\binom rq=p(s_q)+o(1)\) is uniform on compact sets by Stirling. Since \(t\mapsto(\pm t)_+\) is 1-Lipschitz, (4) and the phase averaging now give (1) on tests compactly supported strictly to the right of the boundary. To the left away from it, (3)'s nonstationary \(O(1/(x|\mu|))=O(r^{-1/2})\) makes the normalized mass vanish on compact tests.

## 3. No missing mass at the moving turning point or in remote count tails

Write \(s_{0,r}=\lambda_r/4-1/(2\sqrt r)\), so \(\mu=(4\sqrt r/x)(s_q-s_{0,r})\) **exactly**. For \(|\mu|\le1/2\), (3) gives
\[
 r^{3/8}|F_q|\le C\big(|s_q-s_{0,r}|+r^{-1/6}\big)^{-1/4}.
\]
On that same region the binomial mass is bounded by \(C r^{-1/2}e^{-c s_q^2}\): both \(q/r\) and \(1-q/r\) are bounded away from zero there, so Stirling's bound and \(h(1/2)-h(t)\ge2(t-1/2)^2\) apply. The contribution from any \(2\delta\)-neighborhood of the moving seam is at most \(C\delta^{3/4}+o(1)\), by summing the decreasing integrable envelope on both sides; a nearest lattice site costs at most \(C r^{-1/2}r^{1/24}=o(1)\). For \(|s_q|\ge B\) the Gaussian bounds yield tails tending to zero as \(B\to\infty\), with any fixed polynomial moment. In \(|\mu|>1/2\) the binomial tail loses \(e^{-cr}\); the global polynomial bound after (3) absorbs every fixed polynomial in \(\sqrt r\). This proves tightness and moment convergence, without assuming the large-negative-argument Airy approximation is uniform across a seam.

Finally the actual LS per-binomial absolute error \(O(e^{-c m})\) in \(c_q/\binom rq - V_q(x)\) gives vanishing normalized variation in (1), even against each fixed polynomial weight by \(\log(1+r)=o(m)\). The algebraic residual is the exact \(W^+-W^-=x^r/r!\). By Stirling
\[
 \frac{x^r/r!}{2^r e^{x/2}}
   \sim (2\pi r)^{-1/2}
        \exp\{r[\log(1+\lambda_r/(2\sqrt r))-\lambda_r/(2\sqrt r)]\}
   \sim e^{-\lambda^2/8}(2\pi r)^{-1/2}.
\]
Dividing by twice the single sign mass in (1) proves (2). The new \(r^{-1/8}\) is relative cancellation between the two completed signed orbit-sector totals, not a phase-cancellation rate for individual paths or a proof of the BGS conjecture.
