# Every divergent microscopic age: conditional Sine and deterministic clock with the endogenous free density, from arbitrary spectra

**Universal joint-schedule theorem.** Let \(N\to\infty\) through odd dimensions, let \(U_N\) be *any* deterministic unitaries, possibly with multiplicities, and \(s=s_N\to\infty\), \(0<s_N\le C N\), however slowly. Take a single uniform unfolded origin \(o\) on the length-\(N\) circle. Denote by \(X_N\) its unheated point field, by \(Y_N\) the radially centered conditional **mean determinant roots** of the same matrix at normalized unitary time \(4\pi^2s/N\), and by \(Z_N\) the true circular Dyson spectrum of \(B_{4\pi^2s/N}U_N\). Define the exact deterministic free subordination density \(d_N(o)\ge0\) of the physical initial list by (1) below. Its mean is exactly one, but subsequential loss of mean is allowed.

1. For every fixed continuous \(f\ge0\) of compact support on the unfolded line,
\[
  \mathbb E_o\left|\mathbb E_{B}[e^{-\langle f,Z_N\rangle}\mid o]
            -\mathcal L_{\mathsf S_{d_N(o)}}(f)\right|\longrightarrow0.
\]
Here \(\mathsf S_d\) is the stationary sine determinantal process of density \(d\), \(\mathsf S_0\) the vacuum. This conditional assertion permits **any bounded marks of the whole original data and origin**, including \(X_N,Y_N\). There is no initial mesoscopic flatness, weak convergence, count UI or lower density hypothesis.
2. On any joint subsequential limit of \((X_N,Y_N,d_N(o),Z_N)\), writing \(d\) for the limit of the mark, \(Y\) conditional on \(d\) is a uniformly translated lattice of density \(d\); at \(d=0\) it is empty. The genuine sample conditional on \((X,Y,d)\) is fresh \(\mathsf S_d\). No independence of the *lattice phase* from \(X\) is asserted.
3. In particular every joint diverging-age local law of the actual fixed-tower heated sample is a Sine mixture, not just in the previously proved *iterated* limit. Its deterministic conditional-mean roots give the companion clock mixture with exactly the same mixing law; the law of that density need not be the invariant density of the initial weak limit at an arbitrary joint schedule. This is **positive-time** information. It does not show that the native density mark tends to one at all such ages, recover unheated weak Sine, or evaluate its signed band. The two comparisons here remain observables of the unchanged \(U_N\), not replacements for the native target.

## 1. Exact free characteristic and typical bulk regularity

Use unfolded coordinates throughout. For a finite spectrum at \(a_1,\ldots,a_N\) put \(F(x)=\prod_j2\sin(\pi(x-a_j)/N)\), \(H_0=-F'/F\). The upper half-plane Herglotz function \(H_0=-(\pi/N)\sum_j\cot(\pi(z-a_j)/N)\) tends to \(i\pi\) at vertical infinity. Write \(a\) for **all** periodically repeated lifts, multiplicities included. For \(z=u+ib\), \(b>0\),
\[
 \Im H_0(z)=b\sum_a |z-a|^{-2},\quad H_0'(z)=\sum_a(z-a)^{-2},\quad
 H_0''(z)=-2\sum_a(z-a)^{-3}.
\]
These convergent identities follow by differentiating or taking imaginary parts in the Euler sine product, not by an uncentered summation of reciprocals. The finite free characteristic is
\[
 w_s(z)=z+sH_0(w_s(z)),\quad H_s^f(z)=H_0(w_s(z)),\qquad
 d_N(x)=\pi^{-1}\Im H_s^f(x+i0).                                      \tag{1}
\]
This is the usual free unitary Brownian subordination, in lifted local units; its density/parametrization is prior work, cf. [P. Zhong, *On the free convolution with a free multiplicative analogue of the normal distribution*, §§2–3](https://arxiv.org/abs/1211.3160). The elementary finite description here also provides all facts we use.

At \(\Im z=\eta>0\), the fixed point exists in the half-plane: the map \(w\mapsto z+sH_0(w)\) preserves a compact convex disk segment with \(\Im w\ge\eta\), \(|w-z|\le s\pi\coth(\pi\eta/N)\), by the cotangent bound. Brouwer and the Schwarz lemma in the disk give uniqueness and nonunit derivative (the image has imaginary part \(>\eta\), so this is not an automorphism). Thus \(w_s\) and \(H_s^f\) are holomorphic, periodic up to the lift, and \(H_s^f(i\infty)=i\pi\). At a real parameter \(u\) let \(b=b_s(u)>0\) solve \(\sum_a[(u-a)^2+b^2]^{-1}=1/s\) if the sum at \(b=0\) exceeds \(1/s\); otherwise take \(b=0\). It is continuous, by strict decrease in \(b>0\) and the diverging value at any pole. The map \(\Theta_s(u)=u-s\Re H_0(u+ib_s(u))\) is a strictly increasing degree-one circle homeomorphism. Indeed on a positive arc, writing \(J_0=1-sH'_0(u+ib)\),
\[
 \gamma=\Re J_0=2sb^2\sum_a[(u-a)^2+b^2]^{-2}>0,
 \quad b'=-\Im J_0/\gamma,\qquad \Theta_s'=|J_0|^2/\gamma>0.            \tag{2}
\]
On a zero-height arc the derivative is \(1-s\sum_a(u-a)^{-2}\ge0\), vanishing only at isolated points since this finite trigonometric meromorphic function is nonconstant. The finite number of transitions follows by its rationality in the circle coordinate; no arc of degeneracy is possible. The map is continuous and increases by \(N\) on a period. As \(\eta\downarrow0\), the complex fixed point has bounded imaginary height for each fixed input since \(\Im w\le\eta+s\pi\coth(\pi\Im w/N)\). Also \(\sum_a|w-a|^{-2}=(1-\eta/\Im w)/s\le1/s\) keeps it away from every pole and hence keeps the periodic \(H_0(w)\) bounded at this fixed \(N,s\); its real part is bounded relative to \(\Re z\). Each cluster point is the unique corresponding boundary point on the above graph, including \(b=0\) by the same sum inequality. Thus if \(x=\Theta_s(u)\), \(d_N(x)=b_s(u)/(\pi s)\). The angular mean of \(H_s^f(x+i\eta)\) is exactly \(i\pi\), by periodic analyticity and its value at vertical infinity, and the just-given bounds permit taking the boundary mean at each fixed \(N,s\).

Uniformly in input and \(N\), the root-centered maximal mass \(L(o)=\sup_{r>0}\#\{a:|a-o|\le r\}/(2r)\) has tail \(P(L>M)\le C/M\) by the one-dimensional centered maximal inequality (full periods at large radii cost a fixed factor). At every height including zero for \(H_s^f\), \(P(|H|>M)\le C/\sqrt M\): the real part of \((-iH)^{1/2}\) is at least \(|H|^{1/2}/\sqrt2\) and has angular mean \(\sqrt\pi\), using periodic analyticity and the limit at infinity. These bounds apply also to any actual sample's finite starting list at positive height. They are angular probability estimates, not uniform deterministic pointwise estimates.

**Bulk lemma, without a flat initial Herglotz transform.** Fix \(\delta>0,M<\infty\). Suppose at \(z=o+i\eta\), \(\eta=o(s)\) (including zero), \(L(o)\le M, |H_s^f(z)|\le M, \Im H_s^f(z)\ge\delta\). Write \(w=u+ib=w_s(z)\). Then \(|u-o|\le Ms\), \(\delta s\le b\le(M+1)s\). For all large \(s\), the sum \(\sum|w-a|^{-2}=(1-\eta/b)/s\) is between \(1/(2s)\) and \(1/s\). The number of all lifted roots within radius \(r\) of \(u\) is \(\le2M(r+Ms)\), by the maximal mass at \(o\). A dyadic sum outside \(|a-u|\ge Ks\) therefore contributes at most \(C_M/(Ks)\) to \(\sum|w-a|^{-2}\) for \(K\ge M+1\). Choose \(K=K_M\) so this is \(\le1/(4s)\). On the retained roots \(|w-a|^2\le C_M s^2\); hence
\[
 \sum_a|w-a|^{-4}\ge c_M/s^3,\quad
 \Re(1-sH'_0(w))=\eta/b+2sb^2\sum_a|w-a|^{-4}\ge c_{\delta,M}>0.              \tag{3}
\]
On the disk \(|\zeta-w|\le c_\delta s\) one has \(|H'_0(\zeta)|\le C/s, |H''_0(\zeta)|\le C_\delta/s^2\) by comparability of distances to every pole. Consequently for \(q=o(s)\), \(|s'-s|+|z'-z|\le C_0 q\), \(\Im z'\ge0\), the same free branch satisfies
\[
 |w_{s'}(z')-w_s(z)|\le C_{\delta,M,C_0}q,\qquad
 |H_{s'}^f(z')-H_s^f(z)|\le C_{\delta,M,C_0} q/s .                                  \tag{4}
\]
For precision, Taylor expand \(w'\mapsto w'-s'H_0(w')-z'\) about \(w\). Its new constant error is \(O_M(q)\), linear derivative is bounded away from zero by (3), and its nonlinear error on radius \(K' q\) is \(O_{\delta,M,K'}(q^2/s)\). Rouché at sufficiently large fixed \(K'\) gives one solution in that disk, still in the open upper half-plane. The Pick fixed point or the positive boundary graph identifies it. Thus the original microscopic density need NOT have been essentially constant on an entire ball of radius \(s\); it is the **free endpoint** that self-regularizes on shorter scales at every regular positive-density origin.

## 2. A dimension-uniform finite viscosity comparison

Let \(H_v^m=-F_v'/F_v\) for the deterministic conditional mean roots at age \(v\), \(F_v=e^{-(v/2)\partial^2}F\) up to scalar. They are real at every \(v\ge0\), so the real-pole derivative bounds apply throughout without a spacing hypothesis. Their exact viscous Burgers equation is \(\partial_v H^m=H^m\partial_z H^m-\tfrac12\partial_z^2 H^m\). For terminal \(z=x+iy\), solve backwards \(Z'(v)=-H_v^m(Z(v))\), \(Z(s)=z\). The path stays in heights \(Y(v)\ge y\); at finite \(N\), the uniform cotangent bound there ensures existence to time zero, even for an initial multiple root. Along this characteristic,
\[
 \left|\tfrac d{dv}H_v^m(Z(v))\right|\le
 \sum_a|Z(v)-a(v)|^{-3}\le \frac{\Im H_v^m(Z(v))}{Y(v)^2}
 =\tfrac d{dv}(1/Y(v)).
\]
Every two such values on the path differ by at most \(1/y\). Thus if \(z'=Z(0)-sH_0(Z(0))\), integrating the velocity gives \(|z'-z|\le s/y\) and \(|H_0(Z(0))-H_s^m(z)|\le1/y\). If \(y^2\ge8s\), \(z'\) is in the upper half-plane and the free fixed-point identity gives \(H_s^f(z')=H_0(Z(0))\). Schwarz–Pick for the half-plane and Harnack for \(\Im H_s^f\) on \(|z-z'|\le y/8\) now yield the pointwise complex bound
\[
 |H_s^m(x+iy)-H_s^f(x+iy)|\le 1/y+C(s/y^2)\Im H_s^f(x+iy).                        \tag{5}
\]
In particular its angular \(L^1\) error is \(O(1/y+s/y^2)\) without any regularity assumptions. For the actual heated sample \(H_s^D\), the independently proved convex transport of mean roots and true Dyson particles gives a coupling with average expected label displacement \(\le\sqrt s\). Translation of the complex cotangent kernel on a horizontal line costs \(\le\pi |\Delta|/y\) in angular unnormalized \(L^1\): its derivative is bounded by the periodization of \(|x+iy|^{-2}\), of integral \(\pi/y\). Consequently
\[
 \mathbb E_{o,B}|H_s^D(o+iy)-H_s^f(o+iy)|\le C(1/y+s/y^2+\sqrt s/y).                \tag{6}
\]
Both estimates concern the entire complex transform, not just one smoothed density. For \(h=s^{3/4}\), evaluated at \(o+h\zeta\), they give \(o(1)\) angular-mean error uniformly on every compact upper half-plane set of \(\zeta\), also with the supremum INSIDE expectation: apply the analytic submean estimate on a slightly enlarged compact set and Fubini, using (5)/(6) there and angular translation. They apply equally at age \(s-h\) with the same \(h\) for large \(s\).

## 3. Bulk clock at the genuinely non-flat saddle

At a good positive boundary \(o\) in §1 (\(\eta=0\)), consider \(\theta\) in a fixed unfolded window about \(o\). Its saddle is \(w_\theta=u+ib\), with \(b/s=\pi d_N(o)+O(1/s)\), \(|u-\theta|\le C_Ms\), by (4). Put \(\mathcal A(z;\theta)=(z-\theta)^2/(2s)+\log F(z)\) and \(Q(y)=\Re\mathcal A(u+iy;\theta)\). One does not need to suppose that \(sH'_0(w_\theta)\) is small. Instead there is an exact vertical identity
\[
 Q(y)-Q(b)=\tfrac12\sum_a[\log(1+v_a)-v_a],\qquad
 v_a=\frac{y^2-b^2}{(u-a)^2+b^2}.                                                   \tag{7}
\]
It follows from \(\partial_y\log|F(u+iy)|=y\sum_a[(u-a)^2+y^2]^{-1}\) by integration and the saddle identity \(\sum_a|w_\theta-a|^{-2}=1/s\); at any real zero use the limiting \(-\infty\). For \(0\le y\le K s\) the \(v_a\) are bounded above at fixed \(K\) and are \(\ge-1\); \(v-\log(1+v)\ge c_K v^2\) on this whole range, with constants also depending on \(\delta\). By (3), (7) gives loss \(\ge c(y^2-b^2)^2/s^3\ge c_\delta(y-b)^2/s\). For \(y\ge K s\) with \(K\) sufficiently large, the maximal mass bound about \(u\), split in dyadic annuli, gives \(\sum_a[(u-a)^2+y^2]^{-1}\le C_M/y\le1/(2s)\). Thus \(Q'(y)\le-y/(2s)\) in the tail. Reflection gives the global loss \(c(|y|-b)^2/s\).

The imaginary-Gaussian integral for \(F_s\) may be moved to this vertical line. Write \(J=1/s-H'_0(w_\theta)\), \(E=e^{(w_\theta-\theta)^2/(2s)}F(w_\theta)\), \(a=|E(sJ)^{-1/2}|\), \(\phi=\arg E-\arg(sJ)/2\). Its two conjugate regular peaks give
\[
 F_s(\theta)/(2a)=\cos\phi+O(s^{-1/2}),\quad
 \partial_\theta(F_s/(2a))=(b/s)\sin\phi+O(s^{-1/2}),\quad
 \phi'=-b/s+O(1/s).                                                                  \tag{8}
\]
Indeed \(c/s\le\Re J\le |J|\le2/s\) by (3), and the third action derivative on the local upper disk is \(O(s^{-2})\); Taylor's exponential error integrates to \(O(1/\sqrt s)\) relative to \(|E|\) at width \(\sqrt s\), absorbing the cubic on a sufficiently small fixed multiple of \(s\). The remainder is exponentially suppressed by (7). For the differentiated integral insert \((\theta-z)/s\) holding the line fixed; on either peak replacing it by its saddle value costs \(O(1/\sqrt s)\), including the bounded real drift. The derivative of \(\log|E|\) is \((\theta-u)/s\), so this real term cancels under normalization; derivatives of \(\log(sJ)\) are \(O(1/s)\) since \(w'_\theta=(1-sH'_0(w_\theta))^{-1}\) is bounded. This proves (8) without ignoring the possible imaginary part of \(J\). On the fixed window \(b/s\) stays bounded away from zero. Signs alternate at successive \(\phi\in\pi\mathbb Z\); all roots are in shrinking neighborhoods of the cosine zeros, and there the derivative in (8) has strict sign. Thus every complete lobe has exactly one simple root, and all gaps around the fixed window are \(1/d_N(o)+O_{\delta,M,R}(s^{-1/2})\), enlarging the window by a fixed density-dependent amount to include both neighbors.

## 4. One shorter genuine heat interval, and why the nearly empty sector cannot be lost

Split the same genuine Brownian path at \(s-h\), \(h=s^{3/4}\). The last interval has \(h\to\infty\), raw length \(4\pi^2h/N\to0\). On the positive-density good origins \(\delta\le\Im H_s^f(o)\le M, |H_s^f(o)|\le M,L(o)\le M\), (4) and (6) imply that for the earlier **true** Dyson list, on any needed compact upper rectangle,
\[
 \sup_{\zeta\in K}|H_{s-h}^D(o+h\zeta)-H_s^f(o)|\longrightarrow0
 \quad\text{in probability on these origins}.                                         \tag{9}
\]
The earlier spectrum's own centered maximal mass is tight by the same uniform angular maximal bound, conditional on that spectrum, since the origin is independent of it. Impose a fixed sufficiently large cap on this quantity and then remove it; the fact that the positive-density subset also depends on the origin does not require independence. Now apply the **finite, conditional** local-flat positive-density lemma in §2 of [TRACE2550](native_full_iterated_conditional_sine_density_mixture.md) to the last independent increment. Its analytic hypotheses are precisely (9), a density bounded above and below, a bounded drift, and the aforementioned centered mass cap. The fixed constants converting unfolded \(H\) to the right-half-plane angular transform are harmless: \(F_{\rm angular}=-iH/\pi\), and one angular raw-time scale is \(2\pi h\) in unfolded units. The new input is flat at this shorter scale; we did NOT apply this lemma by assuming that the *original* input was flat at age \(s\). Its conditional Laplace error is \(O_{K,\delta,M,f}(e+h^{-1/2})\) at shape tolerance \(e\), the limit density in (9) is \(d_N(o)\), and the density-parametrized Sine Laplace functional is continuous uniformly on compact density intervals. Taking successively \(N\to\infty,e\downarrow0\) with mass caps fixed and then removing the caps proves the claimed integrated absolute conditional error on positive bounded density ranges. Conditional integration first over the earlier spectrum uses Jensen and then the original matrix semigroup, not an independence claim for the two spectra at this time.

The low-density region requires a separate argument because finite first intensities may disappear in the limit. Set \(\eta=h\). For every fixed \(\epsilon>0\),
\[
 P_o\{d_N(o)\le\epsilon,\ \Im H_s^f(o+i\eta)/\pi>2\epsilon\}\to0 .                    \tag{10}
\]
Indeed remove the uniformly negligible large-\(L\) and large-\(|H_s^f(o+i\eta)|\) events using §1. On the displayed interior positive-density event, (3)–(4) applied *from the positive height* \(\eta=o(s)\) down to the real boundary force \(\Im H_s^f(o)/\pi>\epsilon\) for all sufficiently large \(N\). The caps can then tend to infinity. By (5),(6), the width-\(\eta\) actual Poisson density of either \(Y_N\) or \(Z_N\) is consequently \(\le3\epsilon\), except on a set of joint probability \(o(1)\) on \(\{d_N(o)\le\epsilon\}\). This uses no second count moment.

For *any* finite periodic list \(Y\), its normalized Poisson density is \(R_\eta=\pi^{-1}\Im H_Y(o+i\eta)=\sum_a\eta/[\pi((a-o)^2+\eta^2)]\). Partition into bins of length \(N/\lfloor N/\eta\rfloor\in[\eta,2\eta]\), valid for \(1\ll\eta\ll N\). If any point of a bin has \(R_\eta\le3\epsilon\), its entire bin enlarged by a fixed observation radius \(R\) contains at most \(C\epsilon\eta\) labels by the positive Cauchy kernel lower bound there. The length of origins in that bin seeing a label within radius \(R\) is at most \(2R C\epsilon\eta\). Summing bins yields \(P_o(R_\eta\le3\epsilon, Y([-R,R])>0)\le C_R\epsilon\), deterministically. This also applies conditionally to a Brownian realization. Combined with (10), it shows that no surviving local particles appear on the zero limiting density sector. Since \(1-\mathcal L_{\mathsf S_d}(f)\le d\|f\|_1\), that sector gives the required absolute-error limit by sending \(\epsilon\downarrow0\). High density \(d_N>D\) costs at most \(1/D\). This proves statement 1 with all origins accounted for.

Tightness of all point readouts follows from their exact first intensity one; \(d_N\) is tight by its mean. For every fixed translation \(v\), \(d_N(o+v)-d_N(o)\to0\) in probability: on positive bounded density at either endpoint apply (4) there with its own good caps and \(q=1+|v|\); when both are small the conclusion is immediate. Thus any limit of \((Y_N,d_N)\) is stationary in its point component with unchanged scalar mark. Equations (8),(10) and the positive-density truncations imply that on \(d>0\) the limiting configuration is a translate of the lattice of spacing \(1/d\), and on \(d=0\) it is empty. Translation invariance conditional on \(d\) makes the phase exactly uniform. Finally statement 1 for a countable determining Laplace family, multiplied by arbitrary bounded continuous functions of \((X_N,Y_N,d_N)\), identifies the conditional joint genuine sample as \(\mathsf S_d\). This is weak point-process information; unbounded pair readouts require separate tail conditions.

**Provenance.** The finite subordination and its density are classical. Inputs are the genuine mean-zero/polynomial heat identity, the independently established Gaussian convex transport with the actual Dyson sample, and the *local* finite arbitrary-start positive-density kernel bound from TRACE2550 §2/FLOW014. No global bulk universality theorem at the new moving schedule is assumed. The finite viscous characteristic comparison, non-flat vertical identity, final shorter-interval argument and joint low-density control are the mechanisms upgrading iterated or unit-flat conclusions to every joint schedule.
