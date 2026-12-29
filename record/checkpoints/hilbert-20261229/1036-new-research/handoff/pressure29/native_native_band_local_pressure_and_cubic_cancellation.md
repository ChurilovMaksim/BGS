# Local pressure forces signed cancellation throughout the actual unfiltered band, with a cubic onset at its high-clock edge

Use the zero-characteristic native map at literal fixed coupling in all odd dimensions. At every physical clock \(N<m<2N\) let \(r_m\ge1\) be an integer. In the complete genuine W6 orbit-sharing array \(D_{\mathbf j,h}\) of the whole-band variation theorem (WB, 954aa399), set \(V=\sum_{\mathbf j,h}|D_{\mathbf j,h}|\), \(J=\sum_{\mathbf j,h}D_{\mathbf j,h}\). There is no coloring, clock sampling, ensemble or choice of individual phases. Write \(x_m=|\operatorname{Tr}U_N^m|^2/A_m\), \(A_m=m(1+O(e^{-cN}))\), and \(q=\lfloor\log N/P\rfloor\) with the actual half pressure \(P>0\) of TRACE632. Use \(+\infty\) for \(\log(V/J)\) when \(J=0\). Define
\[
 \psi(s)=\begin{cases}\log(2/s)+s/2-1&0<s<2,\\0&s\ge2,\end{cases}\qquad \psi(0)=+\infty .
\]

**Theorem.** For any fixed strictly positive continuous slot density \(\lambda:[1,2]\to(0,\infty)\), take integers with \(\sup_{N<m<2N}|r_m q/N-\lambda(m/N)|\to0\). Then
\[
 \liminf_{N\to\infty\text{ odd}}\frac q{N^2}\log(V/J)
 \ \ge\ {\cal I}(\lambda):=\int_1^2\lambda(t)\psi\bigl(1/[t\lambda(t)]\bigr)\,dt. \tag{1}
\]
In particular a strictly positive rate is forced when \(2t\lambda(t)>1\) anywhere in \([1,2]\). This is a lower bound, not an equality or a necessity statement for the physical map. With homogeneous density the sufficient threshold is \(1/4\), not the weaker \(\log(2)/2\) obtained from a single application of Jensen over the entire interval.

**A quantitative shrinking-window result.** Put \(r_m=\lfloor(1+\varepsilon)N/(4q)\rfloor\) at every clock, with \(\varepsilon=\varepsilon_N\downarrow0\) and \(\varepsilon q^2\to\infty\). Then, including exact trace zeros,
\[
 \log(V/J)\ \ge\ (1/12-o(1))\,\varepsilon^3 N^2/q .                 \tag{2}
\]
Thus on each dimension for which \(J>0\), the two sign classes of the actual subtotals have fractions \((1\pm J/V)/2\) of the variation, which differ by at most the exponential of the negative right side. If \(J=0\), these fractions are equal exactly. This does not claim optimality of the constant or rule out earlier actual cancellation. The cubic power is the edge profile of the continuum pressure certificate.

**Whole-band action transfer.** WB at neutral fields gives \(|V/\prod_m H_{r_m}(x_m)-1|\le e^{-cN}\) where \(H_r(x)=\sum_j\binom rj|L_{r-j}(x)|\); each factor is positive. The exact unrestricted sum is \(J=\prod_m x_m^{r_m}/r_m!\), by evaluation before binning. The scalar estimate in TRACE2183 (55913d00), independently of any original restriction on its *number* of clocks, yields for every nonzero residual
\[
 \left|\log(V/J)-\sum_m r_m\psi(x_m/r_m)\right|
 \le C\sum_m\log(1+r_m).                                            \tag{3}
\]
In fact (3) holds for arbitrary distinct band clocks with \(\log(2+\sum r_m)=o(N)\), and also whenever the neutral-field exponential-order extension of WB (fa87bbcf) has strict positive margin. It is the WB transfer, not the old restricted multi-clock transfer, that permits all clocks. Original terms occur with their conjugates after swapping the two shores, which fixes all \(\mathbf j,h\); hence each \(D\) is real. \(V>0\) and \(J\ge0\), including if \(J=0\). The normalization and reality justify the sign-fraction interpretation.

**Localizing without conditioning on unknown intensities.** Let \(t_m=m/N\), \(p_m=\operatorname{Tr}U_N^m\) and \(\eta_N=(q/N^3)\sum_{N<m<2N}|p_m|^2\delta_{t_m}\). The all-start bound C1 in TRACE632 gives, for any consecutive string of \(H\ge1\) admissible indices,
\[
 \eta_N(\text{string})\le (H/N)(1+C/q^2)+Cq^2/N.                    \tag{4}
\]
Therefore for every fixed nonnegative continuous \(u\) one has \(\limsup\int u\,d\eta_N\le\int_1^2u(t)\,dt\). For completeness, on each interval of a fixed partition majorize by its supremum, apply (4), and then refine after passing to the limsup. Endpoint removal costs only the bounded-mesh Riemann convention; one may take half-open intervals throughout.

For \(y(t)=1/[t\lambda(t)]\) and \(g(t)=-\psi'(y(t))=(t\lambda(t)-1/2)_+\), convexity gives \(r_m\psi(x_m/r_m)\ge r_m\psi(y(t_m))+g(t_m)(r_m y(t_m)-x_m)\). The first term tends after \(q/N^2\) normalization to the integral in (1). The positive deterministic linear term tends to \(\int g/t\). The term \(qN^{-2}\sum g(t_m)x_m\) equals \(\int(g/t)\,d\eta_N+o(1)\), since \(A_m/m=1+O(e^{-cN})\) uniformly and the measure has bounded mass. Estimate it above by (4). The error in (3) after normalization is \(O(q\log N/N)\). This proves (1).

**Quantitative edge proof.** Here \(\lambda=(1+\varepsilon)/4\), \(u(t)=g(t)/t=(\lambda-1/(2t))_+\) is nondecreasing. Its supremum is \(\varepsilon/4\) and its support has length at most \(2\varepsilon\), so \(\int u\le\varepsilon^2/2\). The layer sets \(\{u>s\}\) inside the discrete band are terminal index intervals. Their cardinalities divided by \(N\) differ from their Lebesgue lengths by \(O(1/N)\), uniformly. Integrating (4) over \(0<s<\varepsilon/4\) yields
\[
 \int u\,d\eta_N\le\int_1^2u(t)\,dt+
     O(\varepsilon^2/q^2+\varepsilon q^2/N).                         \tag{5}
\]
Uniform replacement of \(A_m\) by \(m\) costs \(O(e^{-c'N})\). In the deterministic terms after scaling, rounding \(r_m\) and replacing ordinary Lipschitz Riemann sums by integrals costs \(O(q/N)\), uniformly for \(0<\varepsilon<1/2\). These functions, including the joined \(\psi(y)\), have bounded Lipschitz constants uniformly; in particular this error has no inverse powers of \(\varepsilon\). The error \(O(q\log N/N)\) from (3) and both errors in (5) are \(o(\varepsilon^3)\) under the stated condition, since \(q\asymp\log N\). Use (5) in the same tangent argument, not (1) with a varying profile.

Finally the integration interval where \(\psi(y)>0\) is \(2/(1+\varepsilon)<t\le2\). Set \(t=2-\varepsilon z\), \(0\le z\le2/(1+\varepsilon)\). There \(2-y=\varepsilon(2-z)+O(\varepsilon^2)\) uniformly; \(\psi(2-d)=d^2/8+O(d^3)\), \(\lambda=1/4+O(\varepsilon)\), and hence \({\cal I}(\lambda)=\varepsilon^3\int_0^2(2-z)^2\,dz/32+O(\varepsilon^4)=\varepsilon^3/12+O(\varepsilon^4)\). This proves (2). The absolute measure (4) is used only against nonnegative functions; replacing it by unsigned equality or inferring equidistribution of trace energy is not legitimate.

**Two consequences with different hypotheses.** First, even without the pressure gain, unitarity gives \(x_m\le(1+o(1))N\) uniformly. If \(r_m=\lfloor e^{\rho N}\rfloor\) on every clock with fixed \(0<\rho<\log(5)/9\), (3) and monotonicity on its active range force \(\log(V/J)\ge[\rho N-O(\log N)]\sum r_m\), allowing exact zero residual. The rate ceiling here is that of the exponential WB approximation, not an asserted transition. Second, for general allowed positive traces, let \(A=\sum r_m\psi(x_m/r_m)\), \(L=\sum\log(1+r_m)\). The neutral-field WB tail and (3) show
\[
 \left|\sum_{\mathbf j,\,h<b}D_{\mathbf j,h}/J-1\right|
   \le C\exp\{A+CL-(c+\alpha b)N\}\qquad(b\ge1)
\]
for allowed fixed \(\alpha>0,c>0\). This last relative truncation is *conditional on the size of the actual action*; unlike (1)-(2), one cannot infer a lower bound on \(J\) from a pressure upper estimate. None of these high-order statements evaluates the unweighted order-one pair statistic or proves pinned spectral BGS.

**Dependency and scope.** TRACE632, its C1 on all sufficiently large odd physical dimensions; TRACE2183, only its global one-clock estimate; WB 954aa399 and its explicitly bounded extension fa87bbcf, including uniform \(A_m/m\). The different pressure \(P\) of TRACE632 is not the orbit multiplicity exponent of WB. No new external analytic theorem is invoked.
