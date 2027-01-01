# Zero-frequency tomography, exact coherent return clocks of every order, and a deterministic finite native delay gap

The port Schur function is \(S_N=1-1/g_N\), \(g_N(z)=\sum_j w_j/(1-z\lambda_j)\), \(w_j=|\langle v,\psi_j\rangle|^2\); coincident active residues add. Put \(b_{k,m}=[z^m]S_N^k\), \(\mu_{k,N}=\sum_m|b_{k,m}|^2\delta_{m/N}\), \(\nu_N=\zeta(2)^{-1}\sum_{k\ge1}\mu_{k,N}/k^2\). Degrees are at most \(N\) and \(S_N(0)=0\). We distinguish unconditionally true finite assertions, semiclassical cold criteria, a proved varying-coupling arithmetic law, and the still unresolved fixed-strength infinite tower.

## 1. The collapsed clock is a complete detector of component density and escaped Hilbert gauge

Take the genuine Haar or almost every single frozen native good port of 63e45eb4. For any stationary joint subsequential limit of the original unheated rooted array, its marks, and the real escaped tag, let \(\Lambda\) be the component density in *turn* units and \(G\) the real unnormalized cotangent/Stieltjes tag of (4) in 8ebf2209. With \(a=(\Lambda+iG/\pi-1)/(\Lambda+iG/\pi+1)\), one has exactly
\[
  \mu_k(\{0\})=\mathbb E|a|^{2k},\qquad
  \nu(\{0\})=\frac{\mathbb E\operatorname{Li}_2
  \bigl(((\Lambda-1)^2+(G/\pi)^2)/((\Lambda+1)^2+(G/\pi)^2)\bigr)}
  {\zeta(2)}.                                                     \tag{1}
\]
In particular no zero atom in even a single \(\mu_k\), or in \(\nu\), is equivalent to \(\Lambda=1\) and \(G=0\) almost surely. Vacuum has \(|a|=1\) even if \(G\) varies. Only \(\mathbb E\Lambda\le1\) is automatic, not \(\Lambda\le1\) on each component.

Indeed on the stationary extension of ff14ebd8 the genuine boundary value \(F=W(0)\) satisfies \(P_y*(F^k)=(P_y*F)^k\) for the real-line Poisson kernel, and its spectral measure is \(\mu_k\). At radian height \(y\), inside the circle established positive-height marked convergence identifies
\[
  P_y*F=\frac{H_y-1}{H_y+1},\qquad
  H_y=\frac{i}{\pi}\,[F_X^m(iy/(2\pi))+G],
  \qquad F_X^m(z)=\operatorname{PV}_{\rm sym}\sum_{x\in X} E_x/(z-x).
\]
Here \(X\) is in turn coordinates, the radian coordinate is oriented so the inverse eigenangle is a pole, and \(E_x\) are the genuine iid exponential marks per label. To check the sign and factor, a finite circle kernel \((1+\mathrm e^{i\alpha})/(1-\mathrm e^{i\alpha})=i\cot(\alpha/2)\) turns at distance \(2\pi(u-x)/N\) into \(i/\pi\) times \((\pi/N)\cot(\pi(u-x)/N)\) after normalization by \(w=E/N\). Equivalently joint convergence at a positive height follows by subtracting the real height-one unmarked anchor; compensated kernels have integrable \(O_y((1+|x|)^{-2})\) tails and the centered marked tail is controlled by 63e45eb4. Boundary \(L^2_{\rm loc}\) convergence identifies this same Poisson extension, so no change of coupling or new independent scalar occurs.

The stationary symmetric PV of \(\sum_{x\ne0}-E_x/x\) exists: apply the canonical unmarked two-sided Hilbert theorem of 8ebf2209 and conditionally square-summable independent centered marks outside \([-1,1]\). The origin is a.s. not a point. The real part of \(F_X^m(iY)\) multiplies the radial summands of that convergent symmetric series by \(|x|^2/(|x|^2+Y^2)\). Each multiplier tends to zero at fixed radius, increases to one along the radius with total variation at most one, so Abel summation of the convergent tails gives \(\Re F_X^m(iY)\to0\) a.s. The positive marked counting measure has two-sided density \(\Lambda\): use the count ergodic theorem on \(X\) and the strong law on the ordered independent marks on each infinite ray (with the null component vacuum). Therefore \(-\Im F_X^m(iY)=\sum E_xY/(x^2+Y^2)\to\pi\Lambda\), by integration by parts of the radial counting function \(2\Lambda R+o(R)\); control compact radii directly and bound the \(o(R)\) tail by \(\epsilon R\). Thus the displayed \(H_y\) tends to \(\Lambda+iG/\pi\). On the other hand \(P_y*(F^k)\to\mathbb E(F^k\mid{\cal I})\) in \(L^2\) by the spectral theorem. The two limits yield \(\mathbb E(F^k\mid{\cal I})=a^k\), whose squared norm is the zero atom. This proves (1), including nonergodic density mixtures. It also gives
\[
 \mathbb{P}\!\left(\frac{(\Lambda-1)^2+(G/\pi)^2}
 {(\Lambda+1)^2+(G/\pi)^2}\ge\eta\right)
 \le\zeta(2)\nu(\{0\})/\eta,\quad \eta>0 .
\]
This controls precisely the bounded Cayley defect, not an unbounded Euclidean second moment of the tag.

There is an equivalent scalar finite test using only one port compression and no external density calibration:
\[
    \lim_{y\to\infty}\limsup_N\int_{\mathbb T}
       |S_N(e^{-y/N}e^{i\theta})|^2\,\frac{d\theta}{2\pi}=0.        \tag{2}
\]
Average also over the port when it is sampled, not frozen. The integral is \(\int e^{-2yt}\,d\mu_{1,N}(t)\). Tightness from the Kac first moment and monotonicity in \(y\) give equivalence to absence of the zero atom on every subsequential limit. For clarity, if the limsup remains positive at heights \(y_j\uparrow\infty\), choose increasing \(N_j\) with that lower bound, take a tight convergent subsequence and compare first to each FIXED height, then send it to infinity. Finite \(S_N\) can be recovered up to a constant phase from the port compression spectrum as in 4a31cb40; (2) is blind to that phase. Together (2) and the one-reflection phase-blind self-averaging (7) of 8ebf2209 are necessary and sufficient for **weak original unit Sine₂**: the first pins density one, the second makes every limit ergodic after the mixed update and implies the cold retrospective at its own density. Conversely unit Sine yields the canonical marked field without escaped tag and that same Sine output at every phase. This does not prove (2) or self-averaging for the infinite fixed-\(\tau\) family. In particular excluding only \(O(\log N)\) first clocks does not exclude mass from a whole \(o(N)\) band.

## 2. Finite Haar formula for every coherent return order, with no independent-renewal replacement

For the CUE reference, \(N\ge2,\ m,k\ge1\), define \(B_{l,k}=0\) for \(0\le l<k\), and otherwise
\(B_{l,k}=\binom{l}{k}/\binom{l+N-1}{k}\). Then
\[
 \boxed{\quad \mathbb E_{\rm CUE}|b_{k,m}|^2
       ={k\over m}\left(B_{m,k}-B_{(m-N)_+,k}\right).\quad}          \tag{3}
\]
The same matching port is used at both phases and throughout all \(k\) returns. The coherent power \(S_N^k\) is not a product of independently sampled return-time amplitudes.

Write \(R_q=I+(q-1)vv^*\), with arbitrary fixed unit \(v\), and \(U\) Haar. For independent uniform \(q\) and fixed \(|z|=1\), the common-phase covariance of \({\rm Tr}(R_{qz}U)^m\) against \(\overline{{\rm Tr}(R_qU)^m}\) has \(z^k\) coefficient \((m/k)^2\mathbb E|b_{k,m}|^2\) for \(k\ge1\). This follows by the characteristic factorization \(\det(I-wR_qU)=\det(I-w C)(1-q S_N(w))\), \(C\) the rank-one principal compression to \(v^\perp\), logarithmic expansion and \(q\)-orthogonality. Explicitly \({\rm Tr}(R_qU)^m={\rm Tr}C^m+\sum_{j=1}^m q^j (m/j)b_{j,m}\).

On the other hand \(R_qU\) is Haar and \(R_{qz}U=R_z R_qU\). Decompose \(p_m=\sum_{b=0}^{\min(m-1,N-1)}(-1)^b s_{(m-b,1^b)}\), the power-sum/hook identity (also a direct consequence of Jacobi--Trudi and the Newton identities). Schur orthogonality leaves just \(\sum_\lambda s_\lambda(R_z)/s_\lambda(1^N)\): integrate the two irreducible matrix coefficients over the same \(U\); the signs square. For a hook \(\lambda=(a,1^b)\), \(a+b=m\), let
\[
 H_N(a,b)=\frac{(N+a-1)!}{(N-b-1)!\ m\,(a-1)!\ b!}
\]
be its dimension by the hook-content formula. The coefficient of \(z^k\) in \(s_\lambda(1^{N-1},z)/H_N(a,b)\) counts normalized tableaux with \(k\) symbols \(N\): deleting those symbols removes a horizontal strip (at most one per column). For \(k\ge1\) the residual shapes are \((a-k,1^b)\) or \((a-k+1,1^{b-1})\) in \(N-1\) letters; discard invalid terms, with empty shape allowed when \(a=m=k,b=0\). In particular there is no term if \(k>a\). For \(a\ge k,\ m>k\) the two dimension ratios, after extracting \(m(a-1)_{\underline{k-1}}/[(m-k)(N+a-1)_{\underline{k+1}}]\), have remaining numerators \((N-b-1)(a-k)\) and \(b(N+a-k-1)\). Their sum is \((N-1)(m-k)\). Zero factors implement invalid terms also at \(b=N-1,\ b=0,\ a=k\). Hence the coefficient for this hook equals
\[
 \frac{m(N-1)(a-1)_{\underline{k-1}}}{(N+a-1)_{\underline{k+1}}}
   =\frac{m}{k}(B_{a,k}-B_{a-1,k}).
\]
For \(m=k\) only the row of length \(k\) contributes; its coefficient is \(1/H_N(k,0)\), exactly the same formula. Sum over \(a=m-\min(m-1,N-1),\ldots,m\) and divide by \((m/k)^2\). This proves (3). For \(N=1\) directly \(\mu_{k,1}=\delta_k\). Character and dimension identities used above are classical; for the hook-content and trace/power-sum conventions see M. Magee, *Random unitary representations of surface groups I*, Eq. (2.5) and §2.4, https://doi.org/10.1007/s00220-021-04295-5.

Setting \(\mathbb E|b_{k,m}|^2=0\) for \(m<k\), equation (3) is a nonnegative probability mass function over \(m\): this is automatic by inner Parseval; directly telescope after a shift of \(N\) using \(B_{l,k}\). It has exact mean \(kN\) because \(\sum_{m\le M}(B_{m,k}-B_{(m-N)_+,k})\to N\), a discrete Kac check. At \(m/N\to t>0\), fixed \(k\ge1\), (3) gives a continuous density for the annealed reference:
\[
   f_k(t)=\frac{k}{t}\left[\left(\frac{t}{1+t}\right)^k
          -\left(\frac{(t-1)_+}{1+(t-1)_+}\right)^k\right].           \tag{4}
\]
Convergence of \(N\) times the masses is uniform on compact positive \(t\)-intervals, by the finite products (including \(t=1\)). Its integral is one: writing \(A(t)=t/(1+t)\), one obtains after shifting the second integral and cancelling the logarithmic endpoint \(k\int_0^\infty A(t)^k(1/t-1/(1+t))\,dt=1\). Its mean is \(k\) by telescoping the same unit shift without \(1/t\). Thus no zero atom or unaccounted infinity mass need be added. In particular \(f_1(t)=1/(1+t)\) for \(t\le1\) and \(1/[t^2(1+t)]\) for \(t\ge1\): genuine first-return mass through the Heisenberg scale is \(\log2\), not the all-order aggregate \(1/2\). Summing (4) with weights \(1/(k^2\zeta(2))\) recovers \(\log(1+\min(t,t^{-1}))/(\zeta(2)t)\) of 38730753. Canonical marked-field convergence of that paper transfers each fixed-\(k\) reference to **any actual weak unit-sine input**, with its genuine good port, no square-count uniform integrability. This is a necessary outcome, not a sufficient one.

## 3. Increasing coherent powers and the true distribution of angular phase speed

Let \(V_N(\theta)=N^{-1}\partial_\theta\arg S_N(e^{i\theta})\ge0\). For \(\mathbb U(N)\) Haar, arbitrary fixed port, the exact finite delay law under a uniform angle is \(V_N\stackrel{\cal L}=1/(NX_N)\), \(X_N\sim{\rm Beta}(2,N-1)\). For \(s\ge0\),
\[
            \mathbb E\min(sV_N,1)=1-(1-\min(s/N,1))^N.               \tag{5}
\]
For proof, apply the one-dimensional change of variables to the monotone phase of the finite Blaschke product. At the inverse eigenangles of \(R_qU\), \(qS_N=1\), the transformed Schur function is \(qS_N\) (use the resolvent identity, or replace the multiplier in the determinant factorization). Its Herglotz spectral residues are the actual port weights \(w_{q,j}\) in that eigenbasis. The reciprocal of the positive angular phase derivative at such a point equals \(w_{q,j}\) by the simple pole of \(g_q\). For finite Haar \(U\) a.s. every site is simple and active, for almost every \(q\). Integration over one uniform \(q\) gives \(\mathbb E_\theta f(V_N)=\mathbb E_q\sum_j w_{q,j}f(1/(Nw_{q,j}))\), before averaging \(U\). The joint Haar average makes each \(w_{q,j}\) marginal \({\rm Beta}(1,N-1)\); size bias gives the stated beta law. In particular (5) follows by integrating the scalar tail \((1-x)^{N-1}\) up to \(\min(s/N,1)\). This uses neither independent spectral weights at distinct phases nor an iid renewal process. The limiting one-channel delay is the classical inverse-Gamma law (compare Brouwer--Frahm--Beenakker, *Physical Review Letters* **78** (1997) 4737, https://doi.org/10.1103/PhysRevLett.78.4737); no priority for that distribution is intended.

The **whole coherent clock** has the same speed limit on every joint \(N\to\infty,\ k=k_N\to\infty\). Under Haar, at \(m/(Nk)\to u>0\), multiply the mass (3) by \(Nk\). For \(l=m-N+1,\ldots,m\), uniformly on compact \(u\)-sets,
\[
 B_{l,k}\to e^{-1/u},\qquad
 B_{l,k}-B_{l-1,k}=B_{l,k}\frac{k(N-1)}{l(l+N-1-k)} .
\]
Indeed \(k/l=O(1/N)\) and \((N-1)/l=O(1/k)\); summing the logarithms in its finite product has error \(O(1/N+1/k)\) uniformly on those sets. Hence
\[
      Nk\,\mathbb E|b_{k,m}|^2\longrightarrow
                  h(u)=e^{-1/u}/u^3,\quad 0<u<\infty.               \tag{6}
\]
Both integral and mean of \(h\) are one by \(x=1/u\). Full weak and first-moment convergence follow. There is no condition on the relative growth of \(k\) and \(N\). This is a broad, nonconcentrating wave of coherent powers, not the law of large numbers for independent copies of \(f_1\).

More generally, on every subsequence of ANY original arrays with the genuine Haar/frozen-good port and convergent joint tagged unheated law as in §1, push forward \(\mu_{k_N,N}\) by \(t\mapsto t/k_N\). The limit is the law of \(V=\partial_t\arg W(t)|_{t=0}\) on the true marked limit (radian convention), for every \(k_N\to\infty\). This remains valid with lost density, an invariant real tag, disordered or repeated sites, and vacuum \(V=0\). Here is the local justification missing from mere \(L^2\) convergence of the fields. A uniform origin is a.s. not a point of the locally finite limit. Given \(\epsilon>0\), choose a small interval around it whose probability of containing a finite input point is \(<\epsilon\) uniformly (expectation of the count is exactly length/\(2\pi\)). On the complement, take a half-sized interval. At its origin the raw real Herglotz value is tight by the unmarked anchor plus centered mark/tail convergence at fixed probes away from sites, as in 8ebf2209 and 63e45eb4; equivalently evaluate the truncated finite cot sum there, then send the far cutoff to infinity. The first and second derivatives are tight in sup norm on the interval: there are no near poles, and the absolute radian cot derivative kernels for labels a distance \(d\) beyond that gap are bounded by \(C_\epsilon(1+d)^{-2}\) and \(C_\epsilon(1+d)^{-3}\) respectively, uniformly on the half interval and on one full centered circle. Marked intensity is exactly \(1/(2\pi)\), so Markov bounds apply after excluding near poles, without conditioning the intensity. The first derivative tail beyond \(R\) is \(O(1/R)\) in expected modulus, and the finite near derivative is determined by the local marked data. Thus \(W_N(0)\) and \(\partial_t W_N(0)\) converge jointly to those of the canonical \(W\) off the poles by removing the exceptional origin event. The boundary Cayley denominator is at least one in modulus; the tight derivative estimates give tight second derivatives of its phase there as well (and unit boundary modulus). A secant of \(W_N\) at \(h/k_N\) can therefore be exponentiated \(k_N\) times with vanishing remainder in probability:
\[
     \mathbb E\big[(\overline{W_N(0)}W_N(h/k_N))^{k_N}\big]
                \longrightarrow \mathbb E e^{ihV}.
\]
This is exactly convergence of the characteristic functions of the pushed-forward positive measures; it proves the assertion. It does NOT follow from weak boundary-field convergence alone for arbitrary unmarked inner functions. At true weak Sine the limit field is the same as the CUE reference, so (6) transfers as a weak law, **not** a pointwise finite local limit theorem for the true spectral coefficients. Since the limit mean is one and finite means are at most one, these positive first moments are also uniformly integrable along such a Sine sequence.

The general limit speed has a physical mean: \(\mathbb EV\) is the intensity of DISTINCT sites of \(X\) in turn units, not necessarily its full label intensity. Indeed the canonical marked cotangent function is real on a gap, strictly decreasing between its positive poles, with one full boundary phase turn per interval between two consecutive sites. At repeated sites the aggregate residue is positive and still contributes exactly one turn. Across each pole the Cayley function and its phase derivative extend smoothly (the inverse of its simple pole has a simple zero). Analytic convergence on compact subsets follows from the same integrable derivative tails and compensated PV; no singular phase winding remains between points. On any interval the number of phase turns therefore differs by at most one from its count of distinct sites, as both count the crossings of the value \(1\), up to two fractional ends whose net lies in \([-1,1]\). An entirely empty component is spatially constant and both counts vanish. Stationarity, Tonelli for nonnegative speed, and division by a growing length identify their common mean in the indicated units. Consequently on the actual corridor (A) of 63e45eb4, every such joint large-power clock has a limit with \(\mathbb EV=5/41\), the bare tooth density. In particular \(\mathbb E\min(2V,1)\le10/41\), in contrast to the sine value \(1-e^{-2}\). The loss of mean can be real if simple finite active sites collapse into repeated limiting teeth; without control of that collapse no equality of finite and limiting first moments should be assumed.

## 4. Every prescribed port of the literal physical matrix already fails a bounded CUE delay test at all 33 levels

This last statement is deterministic in the direction, includes dark poles, and uses the actual physical matching, not CUE replacement. Suppose an \(N\)-label input admits a matching to at most \(T\) teeth on the same circle with mean unfolded length \(W\) (circumference \(N\)). Then at every \(s\ge0\),
\[
     \int_{\mathbb T}\min(sV_N(\theta),1)\frac{d\theta}{2\pi}
                           \le\min(1,W+sT/N).                         \tag{7}
\]
Join each physical inverse eigenangle by a shortest arc to its assigned inverse tooth, retaining point arcs of zero length. The resulting union contains every physical eigenangle, its normalized length is at most \(\sum_j|\delta_j|/N=W\), and it has at most \(T\) connected components since all arcs assigned to a tooth meet there. If there is a complement, it has at most \(T\) components on the circle. Their interiors contain no physical poles. Between active poles the positive angular phase increases by at most \(2\pi\) before the next value \(S_N=1\); equivalently this is the monotone Cayley transform of the finite positive cotangent sum. Each exposed interval therefore has phase increase at most \(2\pi\), even if some input labels are dark. On the covered part bound the integrand by 1, on the exposed arcs by \(sV_N\), and sum. This proves (7) without independent marks, a phase choice or any regularity of the displaced labels.

For the literal unheated strength \(10^{-80}\), \(T/N=5/41\), the maintained transport bounds quoted in 38730753 give \(W<(41/5)/10000\) for \(1\le n\le32\), and \(W<.355\) for \(n=33\). Thus at \(s=2\) the actual integral in (7) is \(<.245\) and \(<.599\), respectively, for **every** direction, whereas the same-dimensional mean Haar-CUE (5) exceeds \(.864\). The gaps exceed \(.619\) and \(.265\), respectively. These are inequalities for the bounded single-port time-delay observable, not for unmarked microscopic pair or gap statistics. At fixed finite \(N\), the scaled high-power clock converges to the same angular speed by ordinary smooth phase differentiation; no finite cut on \(k\) uniform in the true eigenangle splitting is asserted. The estimates at \(n=33\) and on the varying-strength infinite corridor do not settle the literal infinite fixed-strength BGS/Sine₂ question.

