# The original pressure-scale density and the all-angle Sine bulk just above the critical constant four

Let \(U_N=e^{iN10^{-80}A_N}M_N\) be the actual zero-character map, \(N=41^n\). Write \(\mu=N^{-1}\sum\delta_{\alpha_j}\) for its original eigenangles in radians and
\[
 q=\lfloor(\log N)/P\rfloor,\quad
 F(s+iy)=\int\frac{1+e^{-y+i(s-\alpha)}}{1-e^{-y+i(s-\alpha)}}\,d\mu(\alpha),
 \qquad R(s,y)=\Re F(s+iy).
\]
Here \(P>0\) is the true half-pressure of TRACE632. At the common origin \(s\), \(R(s,r/N)\) is precisely the unheated periodized Cauchy-smoothed microscopic density at height \(r>0\), normalized to mean one. The following assertions are simultaneous on the original tower, not claims about altered spectra.

1. For every \(s\) and every \(y>0\),
\[
(1-\varepsilon_q)\tanh(qy/2)\le R(s,y)\le
 (1+\varepsilon_q)\coth(qy/2),\qquad \varepsilon_q=O((1+\log q)/q).
\tag{1}
\]
For \(0<y\le P/2,\ qy\ge C\), the stronger *complex* estimate is
\(\sup_s|F(s+iy)-1|\le C e^{-qy}\). The decay is in the full native pressure length \(q\), not a fraction from taking a twice-as-long Toeplitz prefix.

2. Apply actual normalized full circular unitary Brownian motion \(B_t\), \(\mathbb E B_t=e^{-t/2}I\), to this \(U_N\). Fix \(\eta>0\). Uniformly along \(t=t_N\to0\) with \(a=qt\ge4+\eta\), the original data define a unique positive periodic function \(b(s)\) and an increasing bi-Lipschitz angular lift \(\Theta\) by
\[
 b(s)=\tfrac t2R(s,b(s)),\qquad
 \Theta(s)=s+\tfrac t2\Im F(s+i b(s)),\qquad
 d_{N,t}(\Theta(s))=2b(s)/t .
 \tag{2}
\]
The density \(d\) has **exact** normalized mean one. It is uniformly bounded above and strictly away from zero (constants may depend on \(\eta\)). If \(qt\to a_0>4\) is finite, then, uniformly in angle,
\[
 d_-(a_0)-o(1)\le d\le d_+(a_0)+o(1),
 \quad d_-=\tanh(a_0d_-/4)>0,\qquad d_+=\coth(a_0d_+/4).
 \tag{3}
\]
If \(qt\) is large then \(\sup|d-1|\le C e^{-qt/2}\), with system constants. At *every* deterministic angle \(\theta_0\), scale offsets as \(\theta=\theta_0+2\pi x/N\). On each fixed compact square the genuine correlation kernel of \(B_t U_N\), in a local determinant-preserving gauge, satisfies
\[
 N^{-1}K^{\rm loc}(\theta_0+2\pi x/N,\theta_0+2\pi x'/N)
  =\frac{\sin(\pi d_{N,t}(\theta_0)(x-x'))}{\pi(x-x')}
       + O_{\eta,R_0}((Nt)^{-1/2}),\qquad |x|,|x'|\le R_0.
 \tag{4}
\]
Hence unfolding by its endogenous density \(N d_{N,t}(\theta_0)/(2\pi)\) gives the unit-intensity Sine process uniformly in the angle, including all fixed bounded-window count moments and compact Laplace tests. This is already at any **fixed constant** \(a_0>4\); on the usual mean-spacing scale (4) retains the potentially varying density. In the regime \(qt\to\infty\), on the usual scale the error to the unit-density Sine kernel is \(O_{R_0}(e^{-qt/2}+(Nt)^{-1/2})\). The profile can also be replaced in (4) by the true deterministic one-point density \(K(\theta_0,\theta_0)/N\) at the same error. These are positive heat claims, not statements about a fixed microscopic Brownian age or the original BGS law.

## I. Pressure input and the all-height unheated bound

Write \(F=1+2\ell(z)\) with \(z=e^{-y+is}\). By TRACE632 (C4), the coefficients \(h_j=[z^j]\ell\) satisfy \(|h_j|\le C e^{Pj}/N\) for \(1\le j<q\); §5 there gives arc discrepancy \(O(1/q)\), with half-open arcs. The latter follows there from the squared Fejér convolution and the same genuine short traces. The disk Schur function \(f=\ell/(1+\ell)=(F-1)/(F+1)\) has \(f(0)=0\), \(|f|<1\). Expanding the quotient to degree \(m<q\) and counting positive compositions,
\[
 |[z^m]f|\le (C/N)e^{Pm}(1+C/N)^{m-1}\le C' e^{Pm}/N.
 \tag{5}
\]
Thus if \(S_{q-1}\) is its degree \(q-1\) Taylor truncation, the analytic remainder divided by \(z^q\) has disk supremum \(\le1+\sum_{j<q}|[z^j]f|\le C\) by the maximum principle, using radii tending to one. For \(0<y\le P/2\) the geometric sum in \(S_{q-1}\) likewise costs at most \(C e^{-qy}\). This proves the claimed complex estimate where \(qy\) is large.

For the multiplicative control arbitrarily close to the boundary, let \(k=q-\lceil 2P^{-1}\log q\rceil\). The coefficient sum to degree \(k-1\) of \(f\) is \(O(q^{-2})\). Apply exactly \(k\) elementary scalar Schur steps, starting \(f_0=f\):
\(\gamma_j=f_j(0),\ f_{j+1}=(f_j-\gamma_j)/(z(1-\bar\gamma_j f_j))\).
The disk bound follows at each step from the disk automorphism and Schwarz. If the current truncated absolute coefficient sum is \(L<1/2\), the next truncation, one degree shorter, has sum at most \((L-|\gamma_j|)/(1-|\gamma_j|L)\), by multiplication in the truncated power-series algebra. Thus \(L-L_{\rm next}\ge(1-L^2)|\gamma_j|\); for the final constant polynomial take the next sum zero. This proves \(\sum_{j<k}|\gamma_j|=O(q^{-2})\), prevents any premature unimodular constant and requires no high-moment hypothesis. The inverse disk step gives, with \(u=e^{-y}\),
\[
 \operatorname{artanh}|f_j(z)|
 \le\operatorname{artanh}|\gamma_j|
       +\operatorname{artanh}(u |f_{j+1}(z)|).
\]
The map \(v\mapsto\operatorname{artanh}(u\tanh v)\) is 1-Lipschitz and its \(k\)-fold iterate at \(+\infty\) is \(\operatorname{artanh}(u^k)\). Hence \(\operatorname{artanh}|f(z)|\le \operatorname{artanh}(u^k)+O(q^{-2})\). Since \(\Re[(1+f)/(1-f)]\) lies between \(\exp(\mp2\operatorname{artanh}|f|)\), and \(|F|\le\exp(2\operatorname{artanh}|f|)\), this gives a multiplicative \(e^{O(q^{-2})}\) times the order-\(k\) \(\tanh/\coth\) envelope (and the same upper for \(|F|\)). By concavity of \(\tanh\), replacing \(k\) by \(q\) incurs only the relative loss \(q/k=1+O((1+\log q)/q)\) uniformly for all \(y>0\). This proves (1).

## II. A positive globally nondegenerate saddle curve at the critical pressure scale

The positive Poisson kernel \(p_y(v)=\sinh y/(\cosh y-\cos v)\) obeys \(\partial_y\log(p_y(v)/y)=\coth y-1/y-\sinh y/(\cosh y-\cos v)\le1/\sinh y-1/y<0\). Thus \(R(s,y)/y\) strictly decreases from its limit at zero to zero at infinity. For \(a\ge4+\eta\), choose a small \(m>0\) so that \(\tanh((4+\eta)m/4)>m\), and a large \(M\) so that \(\coth((4+\eta)M/4)<M\). Equation (1) at \(y=tm/2,tM/2\) gives the unique positive root \(mt/2<b(s)<Mt/2\) for all large \(N\). The same comparison gives (3) by uniqueness of the positive fixed points and compactness. Equations (1) and the disk bound in I yield \(\sup|F(s+ib(s))|\le C_\eta\). At large \(a\), (5) at \(y=b\) first gives \(|2b/t-1|\le C e^{-c_\eta a}\); feeding this into \(e^{-qb}\) then gives \(O(e^{-a/2})\), since \(a e^{-c_\eta a}\) is bounded. Universal constants work for \(a\) beyond a fixed large cutoff, taking a fixed margin there.

Here are uniform derivative and **global** contour estimates; positivity of density alone would not suffice. For any fixed \(0<c_1<C_1\) and \(c_1t\le y\le C_1 t\),
\[
 R/y-\partial_y R\ge c'/t,\qquad
 |F'|\le R/\sinh y\le C'/t.                                             \tag{6}
\]
Indeed the integrand in the first inequality is
\(p_y(v)[1/y-\coth y+\sinh y/(\cosh y-\cos v)]>0\). The input arc discrepancy \(O(1/q)\) implies mass \(\ge c_L t\) in \(|v|\le Lt\) at every center upon choosing \(L\) sufficiently large depending on the fixed pressure/discrepancy constants and \(4+\eta\). There \(p_y(v)\ge c_L'/t\), and the bracket is \(\ge c_L''/t\) for all sufficiently small \(t\), by the Taylor estimates for \(\cosh,\sinh,\cos\) and \(1/y-\coth y=O(y)\). This proves the lower bound. The second follows by differentiating each complex kernel, whose modulus derivative is \(p_y(v)/\sinh y\), and the upper envelope.

At \(y=b(s)\), \(D=1-t R_y/2=(t/2)(R/b-R_y)\) lies between two positive constants. Implicit differentiation gives \(b'=tR_s/(2D)\) bounded. The Cauchy–Riemann equations give
\(\Theta'=D+(t/2)R_s b'=D(1+(b')^2)\); hence the claimed global angular diffeomorphism and uniform bi-Lipschitz bounds, \(|s-\Theta(s)|\le C t\) and \(|\partial_\theta d|\le C/t\). For the exact mass, integrate the holomorphic periodic function \(F\) along the lifted contour \(s+i b(s)\). Its constant Fourier term is one, so \(\int_0^{2\pi}F(s+ib)(1+i b')ds=2\pi\). Writing \(J(s)=\Im F(s+i b)\), integration by parts and \(b=tR/2\) on this curve give
\(\int d(\theta)\,d\theta=\int R(ds+t\,dJ/2)=\int R\,ds-\int J b'\,ds=2\pi\).

## III. Genuine finite heat kernel on curved contours

Use FLOW014 (U6)–(U12): for distinct starts in odd dimension its exact biorthogonal heat kernel relative to \(d\theta/(2\pi)\), sine-product \(P_0(z)=\prod_j2\sin((z-\alpha_j)/2)\), phase
\(\mathcal S(z;\theta)=(z-\theta)^2/(2t)+N^{-1}\log P_0(z)\), and the periodized Gaussian winding convention. The logarithm is used only in derivatives, real parts or complete product quotients. In the (U10) residue rectangle use instead the curves \(x\pm i b(x)\), joined at periodic endpoints. Periodicity, the enclosed real nodes and the negative moving-pole residue are unchanged. Unfolding the windings gives the (U12) double integral with the same prefactor and oriented difference of these two curves. For \(u=s+iy\), the (U11) crossed-residue term is unchanged except its integration bounds are \(\pm b(s)\). Endpoints can avoid nodes; the isolated intersections are absolutely integrable as shown below. This step uses no saddle approximation to the finite determinant.

Let \(s_\theta=\Theta^{-1}(\theta)\), \(A(\theta)=\Re\mathcal S(s_\theta+i b(s_\theta);\theta)\); the lower graph is its reflection. The stationary equation is \(\mathcal S'=(z-\theta)/t-iF(z)/2=0\) in the upper half-plane at that point. On either graph, the derivative of the real action with respect to the graph parameter \(x\) equals \((\Theta(x)-\phi)/t\): the derivative in the height vanishes there. Therefore
\[
 \Re\mathcal S(x\pm ib(x);\phi)\ge A(\phi)+c|x-s_\phi|^2/t
 \quad\text{for all real lifts }x .
 \tag{7}
\]
On the vertical line through \(s_\theta\), write \(y\ge0\). Its real-action derivative is \(L'(y)=y[R(s_\theta,y)/y-2/t]/2\), so the unique maximum is at \(b=b(s_\theta)\). To quantify it, for \(mt/4\le y\le B t\) with \(B\) fixed large, (6) gives \(-\partial_y(R/y)\ge c/t^2\); integrating first from \(b\) then back to the action proves \(L(y)\le A(\theta)-c(y-b)^2/t\). For \(0\le y\le mt/4\) monotonicity below \(b\) gives a loss \(c t\), also sufficient for this Gaussian bound after decreasing \(c\); if there is a real zero allow log potential \(-\infty\). For \(y\ge B t\), (1) bounds \(R(s,y)\le C_\eta\); choose \(B\) larger than that bound and \(M\). Then \(L'(y)\le-y/(2t)\). Combining the pieces and reflecting proves \(L(y)\le A(\theta)-c(|y|-b)^2/t\) for all real \(y\). Moreover \(A'(\theta)=(\theta-s_\theta)/t=O(1)\) by stationarity. All constants here may depend on the fixed margin \(\eta\), not on \(N,t,\theta\).

For local offsets \(|x_0|,|x'_0|\le R_0\) one has \(N|A(\theta)-A(\phi)|\le C_{R_0}\). Let \(w=\sqrt{t/N}\). Each of the two graph measures has bounded Jacobian. In the real period cell centered at \(s_\theta+2\pi k\), the inverse sine denominator is bounded by
\[
 C\big((x-s_\theta-2\pi k)^2+(y\mp b(s_\theta))^2\big)^{-1/2}.
\]
Indeed \(|2\sin((\xi+i v)/2)|^2=4(\sin^2(\xi/2)+\sinh^2(v/2))\), and the graph is periodic Lipschitz. For \(k=0\), (7) and the vertical Gaussian give integral at most \(Cw\): a centered or translated Gaussian in the two coordinates times the inverse distance has this bound uniformly in translation (on the disk of radius \(w\) use the supremum of the Gaussian, outside use \(1/w\) and the two-dimensional Gaussian mass). Either of the two vertical Gaussian peaks is allowed there. For \(k\ne0\) the horizontal Gaussian contributes \(e^{-c k^2/w^2}\) after retaining half the exponent, since \(|s_\phi-s_\theta|=O(1/N)\); the same uniform integral estimate covers the translated pole. Multiplying by the (U12) prefactor \(N/t\) gives \(O_{R_0,\eta}(\sqrt{N/t})\) for the *full* remainder. The \(k\ne0\) crossed residues are exponentially small, as \(|s_\theta-\theta|\le Ct=o(1)\) and \(|\phi-\theta|=O(1/N)\), exactly as in FLOW014 after (U22).

For the principal residue put \(\delta=\phi-\theta\). Its exact value is
\[
 \exp\{N\delta[s_\theta-(\theta+\phi)/2]/t\}
          \frac{2\sin(N\delta b(s_\theta)/t)}{\delta}.
\]
Remove the determinant-preserving linear local gauge \(\exp\{N\delta(s_{\theta_0}-\theta_0)/t\}\). It and its inverse are uniformly bounded on the local square. By the Lipschitz estimates in II the residual exponential is \(1+O_{R_0}((Nt)^{-1})\) and \(2b(s_\theta)/t=d(\theta_0)+O_{R_0}((Nt)^{-1})\). Division by \(N\) now proves (4), with the continuous diagonal. The standard determinant telescoping, Hadamard bound and Fredholm summation of FLOW014 (U24) give the claimed compact observables. Bounded-window ordinary/mixed moments use their finite factorial expansions, and one higher count moment gives uniform integrability. At a repeated starting node one can approximate by arbitrarily close distinct lists at fixed \(N,t\): (5) and discrepancy hold with a fixed factor of slack for sufficiently close approximations, the positive implicit saddle and its inverse converge uniformly, and the same Brownian sample gives continuous convergence of bounded compact tests. Interval endpoints are hit with probability zero by the independent scalar Brownian component. Only observable convergence, rather than a particular confluent kernel gauge, is needed in this extension. The literal large native levels also have simple spectrum by TRACE1005.

## Boundary and attribution

* The positive regular \(q\)-clock has \(R(s,y)=\tanh(qy/2)\) at a midpoint and \(\coth(qy/2)\) at a tooth. Substitution in (2) gives no positive midpoint height for \(qt\le4\), and for \(qt>4\) gives exactly the two positive roots of (3) at these two angles. This explains the sharp constant four for strict uniform positivity under missing-moment information and the generic order \(e^{-qt/2}\); it does not identify a regular clock with the native spectrum or claim a native gap below this heat. The true unheated envelope at \(r\) fixed allows a lower bound tending to zero. TRACE632, and more explicitly TRACE1599 §5, explain why actual short trace/monitor information cannot imply unit intensity of every original common-origin component. Neither \(I=1\) there nor an unheated microscopic second-count estimate has been proved.
* Direct inputs: TRACE632 (C4), §5 (physical half-pressure and discrepancy); FLOW014 (U6)–(U12),(U24) (true finite unitary heat, residues, Fredholm); TRACE1847 (exact vanishing-prefix Schur antecedent for a different integrated observable); 9cf92810 (previous uniform-intensity result above a *diverging* inverse-log multiple, with discrepancy-based error); TRACE1005 only for literal simplicity if a pointwise kernel is desired. All quantitative curved contour estimates above are proved for this source.
* Neither the free-boundary profile nor its single-atom transition is new in free probability. The angular map/density in (2), up to reflection from the Cauchy convention and conversion from arc-length to normalized angle, is the established free multiplicative heat formula of P. Zhong, [arXiv:1211.3160](https://arxiv.org/abs/1211.3160), Theorems 3.2 and 3.8, Example 3.11 for the Biane transition. This is contextual identification; the proof above does not import it. The finite arbitrary-start kernel is the cyclic Pólya ensemble formula of Kieburg–Li–Zhang–Forrester, [arXiv:2012.11993v2](https://arxiv.org/html/2012.11993v2), Proposition 21 in the setting of Theorem 7(3), as already used in FLOW014. No general new priority claim for bulk universality or the sine kernel.
