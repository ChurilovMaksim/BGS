# The two genuine unmatched-charge shores of physical spectral parity

Fix the literal native odd tower \(N=41^n\), \(\tau=10^{-80}\), zero characteristic, and the original \(U_N\). On the unfolded circle of length \(N\) use the single common uniform origin \(x\), normalized measure \(dx/N\). Let \(g=\sum_{\ell=1}^k h_\ell{\bf1}_{I_\ell}\), where the \(h_\ell\) are fixed integers and the unfolded intervals lie in a fixed bounded set. They can overlap; combine all jumps \(c_v=g(v+)-g(v-)\) at the same endpoint, discard zero jumps and assume \(g\not\equiv0\) almost everywhere. Write \(\Lambda=\int g\), \(G=\|g\|_1\), \(C_g(x)=\sum_j g(u_j-x)\), where \(p_m=\operatorname{Tr}U_N^m=\sum_j e^{2\pi i m u_j/N}\). Endpoints do not matter almost everywhere. The bounded observable considered is the **unweighted actual spectral parity** \(P_g(x)=(-1)^{C_g(x)}\), not the sign of a weighted inverse-secular field.

For \(0<a\le1\) let \(h_m(a)=2e^{-am/N}-e^{-2am/N}\) and
\[
 A_m=\frac{h_m(a)}{N}\int g(y)e^{-2\pi i m y/N}\,dy,\qquad
 S=\pi^2\sum_{m\ge1}m|A_m|^2
   =\frac14\sum_{m\ge1}\frac{h_m(a)^2}{m}
                         \left|\sum_v c_v e^{-2\pi i m v/N}\right|^2 .       \tag{1}
\]
As \(a=a_N\downarrow0\), \(S=\frac14\sum_v c_v^2\log(1/a)+O_g(1)\), with no lower restriction on \(a\). This is the deterministic endpoint Gram form, not a physical count variance.

For each genuine geometric primitive \(\gamma\) of period \(d\), use its **whole exact** W6 monodromy \(T_\gamma=T_{\gamma,N}\), including the physical action, and define
\[
 \begin{split}
 v_\gamma(x;\theta)&=2\pi\operatorname{Re}\sum_{r\ge1}
       d A_{rd}\operatorname{Tr}(T_\gamma^r)
          e^{-2\pi i rd x/N}e^{ir\theta},\\
 j_\gamma&=\int_0^{2\pi} e^{i v_\gamma(x;\theta)}\,\frac{d\theta}{2\pi},
 \qquad
 \mathcal E(z,x)=\lim_{D\to\infty}\prod_{d_\gamma\le D}
        \left[j_\gamma+z\big(e^{iv_\gamma(x;0)}-j_\gamma\big)\right],
 \qquad B_j(x)=[z^j]\mathcal E(z,x).                                     \end{split}\tag{2}
\]
The integral in (2) is independent of \(x\) by translation of \(\theta\); it need not be real or a single Bessel factor because all laps are present. It is the coefficient projector onto zero *net* phase charge of this primitive: a factor at lap \(r\) has charge \(r\), its conjugate charge \(-r\). Thus \(B_j\) is the entire signed subtotal with exactly \(j\) **different primitive orbits carrying nonzero net charge**, summed over all individual charges, neutral insertions, lap numbers and total temporal harmonics at the specified origin. At finite \(D\) this is literal Fourier expansion of finite many smooth circle functions; at infinite \(D\) the coefficients have the displayed locally uniform limiting interpretation. We do not independently randomize a single phase of the physical operator. At \(z=1\) there is no projection or alteration anywhere.

**Theorem.** Let \(C_{g,a}\) be the convolution of the exact count with the positive two-radius circle kernel having multipliers \(h_{|m|}(a)\), with \(h_0=1\), and set \(\Phi(x)=\pi(C_{g,a}(x)-\Lambda)\). Uniformly in all \(x\), all \(0<a\le1\), and \(|z|\le R\) for any fixed \(R\), for sufficiently large \(N\) the exact ordered product has the representation
\[
 \boxed{\quad\mathcal E(z,x)
 =\exp\{i z\Phi(x)+(z^2-1)S+\mathcal R_N(z,x)\},\qquad
 \sup|\mathcal R_N|\le C_{g,R}\log^2(2N)/N^2 .\quad}                       \tag{3}
\]
The amount of error here is logarithmic/relative; no bound on a huge complex exponential is replaced by an absolute one. In particular \(\mathcal E(1,x)=e^{i\Phi(x)}\) **exactly**.

**Fully signed parity selection.** For every \(a_N\downarrow0\), in absolute \(L^1(dx/N)\), with errors \(O_g(a_N+\log^2(2N)/N^2)\),
\[
 \boxed{\quad
   \sum_{j\ {\rm even}} B_j(x)=P_g(x)\cos(\pi\Lambda)+o_{L^1}(1),\qquad
   \sum_{j\ {\rm odd}} B_j(x)=-iP_g(x)\sin(\pi\Lambda)+o_{L^1}(1).
 \quad}                                                                    \tag{4}
\]
In particular for integer \(\Lambda\) the **full odd shore cancels**, and for half-odd-integer \(\Lambda\) the **entire even shore cancels**. The surviving shore has absolute \(L^1\) norm tending to one. For a single interval \(0<L<1/2\), \(\int P_g\,dx/N\ge1-2L>0\) unconditionally. Both complete signed shores therefore have nonvanishing directional means in (4), with the indicated real or imaginary sign; this is not a heuristic sign choice. A real mark \(z_N\in[-1,1]\) tending to \(\sigma\in\{-1,1\}\) with \((1-z_N^2)S\to b\ge0\) gives the full critical response
\[
 \mathcal E(z_N,x)=e^{-b-i\sigma\pi\Lambda}P_g(x)+o_{L^1}(1).             \tag{5}
\]
When \((1-z_N^2)S\to+\infty\) the marked field tends uniformly to zero.

**Where the actual parity is carried.** For every fixed \(0<\epsilon<2\), whenever \(S\to\infty\), on a set of origins of probability \(1-O_{g,\epsilon}(1/S)\),
\[
  \sum_{j:\,|j-2S|>\epsilon S}|B_j(x)|\le C_{g,\epsilon}e^{-c_\epsilon S}. \tag{6}
\]
This takes absolute values of the *full signed coefficient at each cardinality*, not of individual microscopic histories. If \(S/(N/\log(2N))\to\infty\), (6) holds at **every** origin eventually. In particular for the genuine regulator \(a=e^{-N^2}\) and one fixed interval, \(2S=N^2+O_L(1)\). The complete signed subtotal with, for example, at most \(3N^2/4\) charge-carrying primitives is uniformly exponentially small, as is the corresponding subtotal with more than \(5N^2/4\) (use a slightly smaller fixed \(\epsilon\) to absorb bounded offsets). The remaining full middle subtotal, multiplied by \(e^{i\pi L}\), is \(P_g+o_{L^1}(1)\). Its real mean is at least \(1-2L-o(1)\) when \(L<1/2\). This is an absolute evaluation relative to the **true** parity, and a strictly positive lower bound on the actual complete high-cardinality interference, not a subcollection chosen by microscopic phase signs.

The resolved signed central coefficients themselves have two contributions. For integers \(j\) with \(t_j=(j-2S)/(2\sqrt S)\) in any bounded set,
\[
 \sqrt{2\pi S}\, B_j(x)=e^{-t_j^2/2}
 \begin{cases}
    \cos\Phi(x), &j\ \mathrm{even},\\
    i\sin\Phi(x), &j\ \mathrm{odd}
 \end{cases}
 +o(1).                                                                     \tag{7}
\]
The error is uniform over these \(j\) and over \(|\Phi(x)|\le \delta_N\sqrt S\) for any \(\delta_N\downarrow0\). For general \(a_N\downarrow0\) it is thus \(o(1)\) in common-origin probability (e.g. use \(\delta_N=S^{-1/4}\)). If \(\sqrt S/(N/\log(2N))\to\infty\), including \(a=e^{-N^2}\), the error is uniform in \(x\). In this last regime one may put \(P_g\cos(\pi\Lambda)\) and \(-iP_g\sin(\pi\Lambda)\), respectively, in (7) with \(o_{L^1}(1)\) error; at unrestricted regulators this last replacement is asserted in probability only. No signed coefficient has been treated as a probability, and an unconditional high count moment is not presumed.

## 1. Exact primitive charges and uniform quadratic cancellation

The native inputs are the full trace law of TRACE1208, the exact all-clock zero pressure TRACE1249, and the all-clock signed same-charge estimate in TRACE1237 and TRACE1229. In the precise summarized form of TRACE1879 §1, if \(\beta_\gamma=\operatorname{Tr}T_\gamma\) and \(\alpha_\gamma\) is its genuine ground eigenvalue, then for a fixed \(q<1\)
\[
 \begin{split}
 &|\alpha_\gamma|\le q^d,\qquad
 |\operatorname{Tr}T_\gamma^r|\le C|\alpha_\gamma|^r,\qquad
 d\sum_{\gamma:d}|\alpha_\gamma|^2\le C,\\
 &d\sum_{\gamma:d}|\beta_\gamma|^2=1+O(e^{-cd}),\qquad
 d\left|\sum_{\gamma:d}\beta_\gamma^2\right|
                  \le C\min(1,N e^{-cd}).                                  \end{split}\tag{8}
\]
The last estimate is for the true **unconjugated square**, not a consequence of positive stability. It depends on the physical auxiliary-level phase identity. The constants are uniform in all periods, including \(d\gg N^2\). The exact primitive clock sum is bounded by \(N+C\) by TRACE1237 and unitarity.

Let \(b_{\gamma,r}=2\pi d A_{rd}\operatorname{Tr}T_\gamma^r\); then \(v_\gamma(x;\theta)\) is the real part of the corresponding Fourier series. We have \(|A_m|\le G h_m/N\) and \(|A_m|\le C_g h_m/m\). The first lap grouped by period is uniformly convergent in \(x\) for each fixed \(N,a>0\) because \(h_m\) decays exponentially and the full signed primitive clock sum is bounded. The repeat series is absolutely convergent at each such \(N,a\): for lap \(r\ge2\), (8) gives \(d\sum_{\gamma:d}|\operatorname{Tr}T_\gamma^r|\le C q^{(r-2)d}\), with the factor \(h_{2d}\) supplying convergence for \(r=2\). Hence grouping by primitive period versus total clock does not change the result, and the full trace formula gives
\[
                    \sum_\gamma v_\gamma(x;0)=\Phi(x)                       \tag{9}
\]
in this ordering. In particular the left side has not been replaced by a model of its principal actions.

Write \(v_\gamma=v_\gamma(x;0)\) where no marker argument is specified, and \(Q_\gamma=\int v_\gamma(x;\theta)^2\,d\theta/(2\pi)
=\tfrac12\sum_{r\ge1}|b_{\gamma,r}|^2\) by elementary Fourier orthogonality. The single-orbit sup norm \(M_\gamma=\sup_{x,\theta}|v_\gamma(x;\theta)|\le C_g d|\alpha_\gamma|/N\). The sum of \(|b_{\gamma,r}|\) over all \(r\ge2\) on that orbit costs at most \(C_g d|\alpha_\gamma|q^d/N\). Consequently
\[
  \max M_\gamma\le C_g/N,\quad \sum_\gamma M_\gamma^3\le C_g/N^3,\quad
  \left|\sum_\gamma Q_\gamma-2S\right|\le C_g/N^2.                         \tag{10}
\]
For the cube sum use \(d\sum|\alpha|^2\le C\) and \(\sum d^2q^d<\infty\). For the last estimate the main term is \(2\pi^2\sum_d d^2|A_d|^2\sum_{\gamma:d}|\beta_\gamma|^2\); the exponential error in (8) costs \(C_g N^{-2}\sum d e^{-cd}\). All repeat squares cost \(C_g N^{-2}\sum d q^{2d}\). Likewise all repeats or cross terms with a repeat in \(\sum_\gamma v_\gamma^2\) cost \(C_g N^{-2}\sum d q^d\), absolutely, using the single-orbit bounds above. For two first laps at a single \(\gamma\), \((\operatorname{Re}u)^2=(|u|^2+\operatorname{Re}u^2)/2\). The remaining non-neutral square is bounded by
\[
 C_g N^{-2}\sum_{d\ge1}d\min(1,N e^{-cd})
     \le C'_g\log^2(2N)/N^2.
\]
The \(\min\) here is essential at the early clocks. Together these give
\[
              \sup_x\left|\sum_\gamma v_\gamma^2-2S\right|
                            \le C_g\log^2(2N)/N^2.                           \tag{11}
\]
In particular every quadratic sum used here is convergent for fixed \(N,a>0\).

Since each \(v_\gamma(x;\theta)\) has circle mean zero, \(j_\gamma=1-Q_\gamma/2+O(M_\gamma^3)\). The analytic logarithm at one of each factor in (2) is well defined for fixed \(|z|\le R\) and large \(N\) and equals
\[
 i z v_\gamma-\frac{z-z^2}{2}\,v_\gamma^2
                 -\frac{1-z}{2}Q_\gamma+O_R(M_\gamma^3).                  \tag{12}
\]
This includes the imaginary part of the true neutral factor in its cubic remainder; no reality of \(j_\gamma\) was assumed. Sum (12) in primitive-period order, using (9)--(11). The two quadratic sums combine to \((z^2-1)S\). This proves (3). The product defines an entire function of \(z\) for each \(N,a,x\): for any larger compact disk, finitely many short factors can be held outside the logarithm; the remaining factors have small \(M_\gamma\), convergent first-order signed sum (9) and absolutely convergent quadratic remainders. Uniform convergence on compact disks justifies coefficient extraction and evaluation at both \(+1\) and \(-1\); the sum of absolute coefficients at any fixed argument is then finite at each \(N,a,x\), not uniformly bounded in dimension by that fact alone.

## 2. Passing back to the unweighted sharp spectrum

For \(s=a/N\) on the angular circle the smoothing kernel \(Q_s^{\rm sm}=2P_s-P_{2s}\), \(P_s(t)=\sinh(s)/(\cosh(s)-\cos t)\), is positive and of mass one. Indeed its numerator over \((\cosh(s)-\cos t)(\cosh(2s)-\cos t)\) equals \(2\sinh(s)(\cosh(s)-1)(\cosh(s)+1+\cos t)\). In unfolded normalization its density is bounded by \(C a^3/(a^2+y^2)^2\) for \(|y|\le N/2\); its first absolute displacement moment is \(O(a)\). Each shifted interval differs from itself in length at most twice the shift displacement. Averaging the translation errors of all \(N\) eigenlevels against \(dx/N\) therefore gives
\[
 \|C_{g,a}-C_g\|_{L^1}\le C_g a,\quad
 \int|\Phi|\,dx/N\le \pi(G+|\Lambda|),\quad
 \|e^{\pm i\Phi}-e^{\mp i\pi\Lambda}P_g\|_1\le C_g a .                  \tag{13}
\]
For the second inequality use positive kernel and \(\int\sum_j|g(u_j-x)|\,dx/N=G\). No information on gaps, simplicity, or uniform integrability of count powers is used.

For completeness the stronger supremum input used only for the uniform versions of (6)--(7) is
\[
                              \|\Phi\|_\infty\le C_g N/\log(2N).            \tag{14}
\]
Indeed TRACE113 gives \(|p_m|\le C b^m\) with fixed \(b>1\) for positive \(m\). Choose \(J=\lfloor\log N/(3\log b)\rfloor\). The centered Fejér kernel of order \(J\) is at least \(cJ\) on each angular interval of radius \(c/J\), and its convolution sum over the \(N\) levels is at most \(N+2\sum_{m<J}|p_m|=O(N)\) at every center. Every fixed unfolded interval is eventually inside such an angular arc. This bounds every sharp count in these finitely many intervals by \(C N/\log(2N)\); positive unit-mass convolution and the fixed coefficients give (14).

To verify (1)'s divergence uniformly even for extremely small \(a\), expand \(h_m^2=4e^{-2am/N}-4e^{-3am/N}+e^{-4am/N}\) and use \(\sum r^m\cos(mt)/m=-\log|1-r e^{it}|\). At coincident endpoints the resulting kernel equals \(\log N-\log a+O(1)\), at each fixed distinct pair \(\log N+O_g(1)\), by \(|1-e^z|=|z|(1+O(|z|))\) near zero. The common \(\log N\) cancels since \(\sum c_v=0\). This is the known endpoint Gram in TRACE1879, not a variance hypothesis.

At \(z=-1\), (3) gives \(\mathcal E(-1,x)=e^{-i\Phi(x)}+O_g(\log^2(2N)/N^2)\) **in supremum norm**. Combining with the exactly unmodified \(z=1\) value, the even and odd series are \(\cos\Phi+O(\log^2(2N)/N^2)\) and \(i\sin\Phi+O(\log^2(2N)/N^2)\). Now (13) and integer-valued \(C_g\) prove (4). For \(0<L<1/2\), \(\mathbb P(C_{[0,L)}\text{ odd})\le\mathbb E C_{[0,L)}=L\); this proves the claimed lower bound without any local-limit hypothesis. For real \(z_N\), \(\|e^{iz_N\Phi}-e^{i\sigma\Phi}\|_1\le |z_N-\sigma|\int|\Phi|\,dx/N\), proving (5). The uniform zero assertion follows directly since \(iz_N\Phi\) is imaginary.

## 3. Complete unmatched cardinalities, not a selected microscopic path family

For \(r<1\), Cauchy's bound from (3) on \(|z|=r\) gives
\[
 \sum_{j\le(2-\epsilon)S}|B_j|
 \le C_r \exp\{[r^2-1-(2-\epsilon)\log r]S+r|\Phi|+O_g(1)\}.             \tag{15}
\]
For \(r>1\) the upper tail \(j\ge(2+\epsilon)S\) has the same bound with \(2+\epsilon\). Choose \(r\) close to one on the appropriate side: the corresponding linear coefficient has the strict sign needed to make each bracket negative. Thus both tails are exponentially small on \(|\Phi|\le c_\epsilon S\). The second bound in (13) gives the asserted exceptional probability; (14) gives the stronger uniform regime. This proves (6) and its sharp parity consequence. One cannot automatically integrate unbounded absolute partial coefficient sums on rare origins in an arbitrary regulator regime, which is why the regimes are distinguished.

For the central local limit use Fourier inversion in the marker on \(|z|=1\). Its absolute integrand at \(z=e^{it}\) is at most \(C\exp[-2S\sin^2t+|\Phi||\sin t|]\). On \(|\Phi|/\sqrt S\le\delta_N\to0\) only the two neighborhoods of \(0,\pi\) contribute at order \(S^{-1/2}\); on each half-circle this majorant is \(C e^{-cS\,{\rm dist}(t,\{0,\pi\})^2}\) by completing the square and using the elementary sine bound. At zero set \(y=2\sqrt S\,t\). After extracting \(e^{i\Phi}\), \(e^{-ijt+S(e^{2it}-1)}\) tends on bounded \(y\) to \(\exp(-it_j y-y^2/2)\) uniformly for bounded \(t_j\); the remaining factor \(e^{i\Phi(e^{it}-1)}\) tends uniformly to one there. The error multiplier from (3) is uniformly \(1+o(1)\) and multiplies the same integrable envelope. At \(\pi\) the corresponding constant is \((-1)^j e^{-i\Phi}\). Each Gaussian integral including the angular Jacobian contributes \(e^{-t_j^2/2}/(2\sqrt{2\pi S})\) times its constant. This proves (7) with its stated modes of convergence and signs.

**Boundary and prior art.** TRACE113 supplies a true pinned trace input, and TRACE1237 already proves exact sharp count recovery from primitive-only coefficients; that reconstruction is not a new sign evaluation here. TRACE1879 proves the distinct-factor product \(\prod_\gamma(1+t z_\gamma)\), its quadratic Gram and reciprocal-lattice quantization; applying a half harmonic there does *not* by itself give its unknown parity expectation. TRACE2262's unmarked parity obstruction and its secular-surrogate companion compare the actual sign to a reflected finite polynomial. Here (2) is instead the exact all-lap projection generating function for the **number of charged primitives** of the whole nonlinear parity character. Its \(z=-1\) reciprocal shore, coalescence-free integer/half-integer selection, critical attenuation, and two-saddle cardinality law use the true doubled-charge cancellation, not positive independent phases. None of (3)--(7) gives the unresolved value \(\int P_g\) for a general fixed interval/mask, decay of the maximal native unweighted sign harmonic, the full form factor, or the Sine₂ law. The large cardinalities for tiny \(a\) are properties of the specified ultraviolet regularization and are not counts of distinct physical eigenlevels or an efficient algorithm.
