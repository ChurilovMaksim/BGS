# A real-heat sign tube and positive macroscopic inverse-secular escape on the true level 32

**Finite, unconditional physical theorem.** On the unchanged zero-character \(U_N=e^{iN10^{-80}A_N}M_N\), \(N=41^{32}=4065214023175683899921868126254722311886802750234881\), form \(D^-_{N,s}=\sum_{j=0}^N a_{j,N}\exp(2\pi^2s j(N-j)/N^2)w^j\) from the true \(\det(I-wU_N^*)\). At the single fixed microscopic age \(s_*=1/100\), more than **21.5 percent** of all roots are strictly inside the disk and equally many are outside. The full circle log Mahler integral \(L_N(1)>1.34\). At all \(s\ge s_*\), \(L_N(s)^2\ge4\pi^2(s-s_*)(.215)^2\). Since the escaped fraction is nondecreasing, the previous [small-window proof](native_inverse_heat_hermite_eight_escape_through31.md) and this theorem give the same common-age pair of lower bounds \(m_N(1/100)/N>.215\), \(L_N(1)>1.34\) **at every actual level \(1\le n\le32\)**. This is a fixed finite range, not an infinite tower or an unheated weak limit. The earlier theorem has much stronger small-time and quantitative conclusions through level 31, including exact height bands. The argument here is different: broad clusters can no longer be compared in complex disks to eight individual Hermite zeros. We instead exclude *all* real roots by tracking a sign-preserving parabolic tube, using the exact uniform-origin law of the physical logarithmic slope.

## Deterministic local criterion: an even cloud annihilates inside a moving sign tube

Let \(F(x)\) be the actual centered real sine determinant on a circle of length \(N\ge41\), with multiplicities. At a center \(c\) suppose exactly eight physical lifts have offsets \(e_j\in[-\delta,\delta]\), \(\delta=1/25\), and every other lift has absolute offset \(\ge R=27/10\). Let \(E\le26\) bound the sum of the inverse squared offsets of all remaining lifts, including nonprincipal copies of the eight. Divide out the eight factors and real exponential as in the earlier finite theorem:
\[
 F(c+z)=C e^{hz}\prod_{j=1}^8(z-e_j)G(z),\quad C\ne0,\quad G(0)=1,\quad G'(0)=0.
\]
The normalized entire factor is the genus-one product of \((1-z/x)e^{z/x}\) over the remaining offsets. For all real \(w\), \(|G(w)|\le e^{Ew^2/2}\), and on \(|w|<R\)
\[
 1\ge G(w)\ge \exp\{-Ew^2/[2(1-|w|/R)]\}>0,
 \qquad |G'(w)/G(w)|\le E|w|/(1-|w|/R).                         \tag{1}
\]
Indeed \(\log(1-v)+v\le0\) there and its power series is bounded below by \(-v^2/[2(1-|v|)]\). The derivative formula follows by summing \(-w/[x(x-w)]\). Both bounds use the genuine finite-period factor, not a local truncation.

For \(0\le u\le s_*\) the ordinary real Gaussian convolution \(A_{-u}F\) has the zeros of the actual inverse polynomial on the lifted line. At \(x=c-uh+z\), conjugating out \(e^{hz-uh^2/2}\) and the nonzero \(C\), its sign equals that of
\[
 K_u(z)= E\left[\prod_{j=1}^8(W-e_j)G(W)\right],\qquad W=z+\sqrt u\,G_0,\quad G_0\sim N(0,1).
\]
We claim \(K_u(\pm b)>0\) throughout \(0\le u\le s_*\), \(b=.36\), and \(K_{s_*}(z)>0\) for **every** \(|z|\le b\). In \(\delta<|W|<R\) the integrand is positive since the number of local factors is even. At \(|W|\le\delta\) its absolute value is at most \((2\delta)^8\). For \(|W|>R\) and \(|z|\le b\) the entire negative contribution in absolute value is at most \(10^{-40}\), uniformly in \(u\). To see this, for \(|w|\ge R\) the Gaussian density is at most \(4e^{-50(|w|-b)^2}\): the variance is at most .01 and the density increases with standard deviation below the distance to the mean. Thus its product with our upper bound for \(|G|\) is at most \(4e^{-23w^2}\) there, because \(36|w|\le14w^2\). Also \((|w|+.04)^8\le(2|w|)^8\le e^{2w^2}\) for \(|w|\ge2.7\) (check the left endpoint and logarithmic derivatives). The total tail is at most \(8e^{-20R^2}\int_0^\infty e^{-w^2}dw<10^{-40}\). The zero variance case has no far tail.

At terminal time \(u=.01\), choose the outward Gaussian event \(1.8\le\operatorname{sgn}(z)G_0\le2.7\), taking positive sign for zero. Its probability is more than \(1/120\), since \(.9e^{-2.7^2/2}/\sqrt{2\pi}>1/120\). Here \(.18\le|W|\le.63\). The strictly positive integrand is at least
\[
 p(w)=(w-.04)^8\exp\{-13 w^2/(1-w/2.7)\},\qquad w=|W|.
\]
Its logarithm is concave on \((.04,2.7)\): \(w^2/(1-w/R)\) has positive second derivative \(2/(1-w/R)^3\). The minimum on this interval of possible \(|W|\) is therefore at an endpoint, and the two endpoint values exceed \((.14)^8/2\) (the two exponents in absolute value are respectively below \(1/2\) and 7). The central negative contribution is at most \(.32(.08)^8\), since its Gaussian probability is at most \(2\delta/(.1\sqrt{2\pi})<.32\). The positive lower bound \((.14)^8/240\) strictly exceeds this cost plus \(10^{-40}\).

For the two moving boundaries at any \(u\in[0,.01]\), choose the outward event \(0\le\operatorname{sgn}(z)G_0\le1\). Its probability exceeds \(1/5\), and \(.36\le|W|\le.46\). The interior lower bound now gives at least \((.32)^8 e^{-4}\) on this event. Even without a probability gain on the central region, \((.32)^8 e^{-4}/5>(.08)^8+10^{-40}\). This proves both positivity claims.

The moving tube \(|x-c+uh|\le b\) contains precisely the eight real roots initially and none terminally. No real root crosses its boundaries during evolution. In the finite discriminant and local Hermite event analysis of the [escape-flux theorem](native_inverse_heat_mahler_escape_flux.md), each real multiple collision only *annihilates* real roots as time increases (with multiplicity prior to the collision); nonreal collisions do not affect real count. Thus the loss of all eight real branches inside this tube contributes at least four upper roots to the global terminal \(m_N(s_*)\). More precisely sum real-count losses over collision spacetime locations in pairwise disjoint tubes; the rest of the real circle also has no collision that creates real roots. This argument counts total escape with multiplicity, not the terminal location of any particular escaped nonreal branch.

## Genuine native teeth and a dimension-free slope cut

As in TRACE807 §§1–2 and the earlier eight-root theorem, the bare Cartan support has \(T=5N/41\) rotated teeth at spacing \(D=41/5\); \(40/41\) of all teeth have exactly eight bare labels. Apply the genuine native barrier bound (7) of the earlier theorem, at widths \(\varepsilon=\delta/D\) and \(1/3\). With \(a=1.151,\gamma=.9,\log T<120\) and \(N^3 10^{-160}<6.72\cdot10^{-6}\), the respective losses in fractions of all teeth are \(<.123\) and \(<.082\). The native Cayley guards \(aN10^{-80}\le1/2\) and \((aN10^{-80})^3T/(3\varepsilon)<1-\gamma\) both hold. Thus at all remaining regular teeth eight true roots are within \(.04\) and none of the others closer than \(D/3>R\). The mean truncated exterior \(H_2\) from (8) of the earlier theorem is at most \(11\pi^2/(2D)<6.63\), so at most fraction \(6.63/25\) are lost to \(H_2>25\); including the remote copies of the eight local points raises the remaining \(E\) by less than 1.

A bound on the true **signed** slope is important here: a crude sum of absolute cotangents would allow different tubes to intersect. At a uniform angular origin \(X\), \(F'(X)/F(X)\) has the centered Cauchy distribution of scale \(\pi\), for *every* deterministic spectrum. For completeness, on the disk average the \(N\) functions \((1+\overline\zeta_j z)/(1-\overline\zeta_j z)\) at the unit-circle roots \(\zeta_j\). The average \(H\) has positive real part, \(H(0)=1\), and is purely imaginary on almost every boundary point; its imaginary part there equals \((F'/F)/\pi\) (up to an irrelevant orientation sign). The Cayley map \((H-1)/(H+1)\) is bounded analytic, zero at the origin and unimodular on almost every boundary point. Every positive Fourier moment of the pushforward of uniform boundary measure vanishes by the mean-value property and bounded convergence; conjugation gives the negative ones. Hence the pushforward is uniform, and the inverse Cayley transform gives the claimed Cauchy law. In particular \(P(|F'(X)/F(X)|>v)\le2/v\).

At an otherwise qualified tooth and every offset \(.4\le|v|\le.9\), subtracting the eight reciprocals and using (1) shows
\[
 |F'(c+v)/F(c+v)-h|\le8/(.4-.04)+.9\cdot26/(1-.9/2.7)<59.
\]
Therefore each such tooth with \(|h|>320\) supplies total **length one** of disjoint angular offsets on which \(|F'/F|>261\). Since the circle length is \(DT\), at most a fraction \(2D/261\) of all teeth are lost. For all the others \(|uh|+b\le3.56<D/2\), so the entire projected tubes stay pairwise disjoint and the preceding local loss can be summed. The resulting fraction of all teeth is larger than
\[
  40/41-.123-.082-6.63/25-2D/261.
\]
Multiplication by \(4T/N=20/41\) gives \(m_N(1/100)/N>.215\). Finally the flux at age one gives \(L_N(1)\ge 2\pi\sqrt{.99}\,m_N(.01)/N>1.34\).

**Scope.** The proof is a deterministic statement about the unheated matrix's actual coefficients. No auxiliary Brownian sample, phase average, lower bound on each native trace, small uniform eigenvalue velocity at level 32, or all-tower collision assumption is used. It passes a *necessary* unheated Sine test on one new physical dimension, by a decidedly non-Sine near-Cartan mechanism. The proof cannot be extrapolated to arbitrary \(n\) by ignoring the growth of the true rail budget \(N^3 10^{-160}\).
