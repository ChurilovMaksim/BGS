# Arc discrepancy alone controls circular Dyson relaxation: the native full Sine law at every vanishing heat time above \(1/\log N\)

Work in odd dimension, with genuine normalized full unitary Brownian motion \(\mathbb E B_t=e^{-t/2}I\), and a deterministic unitary \(A_N\), arbitrary multiplicities. Use radians and normalized empirical probability \(\mu_N=N^{-1}\sum\delta_{\alpha_j}\) of its starting eigenangles. Put \(D_N=\sup_I|\mu_N(I)-|I|/(2\pi)|\), supremum over circular arcs (half-open, equivalently using limits from either side). For \(0<t=t_N\le1\), if
\[
                        D_N/t_N\longrightarrow0,\qquad Nt_N\longrightarrow\infty,             \tag{1}
\]
the spectrum of \(B_{t_N}A_N\), unfolded by \(N/(2\pi)\), tends to Sine\(_2\) **uniformly in the deterministic observation angle**. For distinct starts the local correlation kernel in the earlier FLOW014 gauge has, on each fixed compact square of unfolded offsets, uniform error
\[
                           O_R\!\left(D_N/t_N+(Nt_N)^{-1/2}\right).                            \tag{2}
\]
For all starts the corresponding compact Laplace functionals, all fixed compact bounded continuous factorial tests and all fixed bounded-window count moments have the same order of error, with constants allowed to depend on the observable. For finite collections of intervals the analogous mixed moments follow. The assertion includes uniform integrability of each fixed count power. No particular pointwise kernel gauge is claimed at confluent nodes.

The **actual unmodified** \(U_N=e^{iN10^{-80}A_N^{\rm kick}}M_N,\ N=41^n\), satisfies \(D_N=O(1/\log N)\) by its pressure prefix TRACE632 §5 (squared Fejér proof in that source). Therefore at **every** \(t_N\to0\) with \(t_N\log N\to\infty\), the actual full positive-noise spectrum has this uniform-angle local Sine law, all fixed count moments, and error (2) with \(D_N=O(1/\log N)\). In particular \(\theta_N=Nt_N\to\infty\) in microscopic units. This strengthens the known full local result at \(t_N\asymp(\log\log N)/\log N\) of FLOW014 and TRACE2487 by removing the extra logarithm for this scope. It is not a Sine theorem at fixed microscopic age, not for unheated \(t_N=0\), and not the original BGS conjecture. The independent/common-origin centered traceless version follows for rotation-invariant observables only, as in FLOW014 by splitting off the independent scalar rotation.

## 1. Uniform complex Herglotz strip from a real arc discrepancy

For \(y>0\), write \(F(\theta+iy)=\int(1+r e^{i(\theta-\alpha)})/(1-r e^{i(\theta-\alpha)})\,d\mu_N(\alpha)\), \(r=e^{-y}\), with reflection \(F(\bar z)=-\overline{F(z)}\) to the lower strip. Replacing the measure by normalized uniform gives one in the upper half. For any \(2\pi\)-periodic differentiable complex test \(g\), integration by parts on a period cut not at an atom gives
\[
 |\int g\,d(\mu_N-d\alpha/(2\pi))|\le D_N\int_0^{2\pi}|g'(\alpha)|\,d\alpha .
\]
The cumulative signed mass on any cut-to-point arc is bounded by \(D_N\); the periodic boundary term vanishes by total mass zero. For the complex Herglotz kernel the derivative modulus is \(2r/|1-r e^{iv}|^2\), with integral exactly \(4\pi r/(1-r^2)=2\pi/\sinh y\). Consequently
\[
                     |F(\theta+iy)-1|\le2\pi D_N/\sinh y,\quad
          \sup_{|y|\ge t/8}|F(\theta+iy)-\operatorname{sgn}y|
                      \le E:=16\pi D_N/t .                                                     \tag{3}
\]
The bound is for the full complex transform, not just its nonnegative real part; no uncontrolled Hilbert transform of an interval count is inserted.

## 2. Compare the vertical potential at two heights, not with an absolute uniform template

Use the actual real log potential \(q(\theta,y)=N^{-1}\sum\log|2\sin((\theta+iy-\alpha_j)/2)|\), allowed to be \(-\infty\) at real zeros. It is even in \(y\) and for \(y>0\), \(\partial_y q=\Re F(\theta+iy)/2>0\). Put \(a(\theta,y)=-y^2/(2t)+q(\theta,y)\), \(g=t/8\). Assume \(E\le1/64\), eventually true under (1). For \(g\le y\le t/4\), integrate (3) from \(y\) to \(t/2\):
\[
 a(\theta,y)-a(\theta,t/2)\le-\frac{(y-t/2)^2}{2t}
                    +\frac E2(t/2-y)\le -t/32+Et/4\le-t/64.
\]
For \(0\le y\le g\), monotonicity \(q(\theta,y)\le q(\theta,g)\) instead gives
\[
 a(\theta,y)-a(\theta,t/2)\le t/8-\tfrac12(1-E)(t/2-g)
                       =-t/16+3Et/16\le-t/64.                                                 \tag{4}
\]
This handles every central point and its reflection, including real nodes. The earlier more restrictive small absolute-potential error \(v_N=o(t_N)\) is **not** asserted: the common additive potential cancels in this vertical comparison. This is what removes the logarithmic penalty. We do not claim that the numerical quantities (U2)–(U3) of FLOW014 automatically satisfy their original sufficient hypotheses.

For precise reuse, in FLOW014 use its exact arbitrary-start finite determinantal heat kernel and residue/winding identities (U8)–(U12) unchanged. The only other quantitative inputs to its saddle and winding bounds are the complex strip control and the central vertical loss. In (U13), Cauchy's radius \(t/16\) at \(|y|\ge t/4\) lies inside (3), giving the same \(|F'|\le16E/t\). The contraction discs at \(\theta\pm it/2\), implicit derivative, and real-action slope (U14)–(U15) therefore have the identical errors with (3)'s \(E\). Their horizontal lower Gaussian and outer vertical upper Gaussian follow pointwise from the same real second derivative with its two signs, (U16)–(U17). On the vertical line through the actual stationary real part \(s_\theta\), (4) holds at \(s_\theta\); the constant real horizontal Gaussian term \((s_\theta-\theta)^2/(2t)\) cancels. Its stationary vertical value is at least the reference at \(t/2\), so (U18) is recovered with the exact same \(t/64\) loss. No smallness of an individual Vandermonde gap, absolute height of the potential, or bound on its additive angular constant occurs in (U19)–(U22): the local difference of stationary real actions costs \(O_R(E)/N\) by (U15), the two-dimensional crossing pole is absolutely integrable with its established \(O(\sqrt{t/N})\) Gaussian bound, and the remaining nonzero windings are exponentially small. Thus the already derived normalized kernel and Fredholm bounds (U23)–(U24) hold with error (2), when the starts are distinct. This is a new sufficient hypothesis for that proved finite-contour argument, not a new Brownian kernel or an unverified external universality assertion.

For clarity, a fixed \(s\)-point integrand error on a compact square is bounded by \(s^{s/2+1}M_R^{s-1}\) times (2) by column telescoping and Hadamard, and the Fredholm expansion sums these errors with \((2R)^s/s!\). For moment statements at a fixed window use the finite Stirling expansion of its ordinary powers in factorial moments; for UI use the next larger moment uniformly. This requires neither global-in-space second count UI nor any assumption about the initial counts. For repeated starts move each eigenangle by at most \(\gamma\) to a distinct list; opening or shrinking the test arc by \(\gamma\) at either endpoint gives discrepancy at most \(D_N+C\gamma\). Use (3)–(4) for that approximation at fixed \(N,t\), and then let \(\gamma\downarrow0\) with the same Brownian sample. All continuous compact spectral tests pass by bounded convergence at fixed \(N\); for interval moments the positive-time common independent scalar Brownian component makes hitting any fixed endpoint a null event. Constants are uniform in the observation angle. Hence one does not infer a confluent kernel by inverting a degenerating finite matrix. For the canonical pair functional at a uniform root the same local Sine and higher-count bounds imply its limit \(8/3\), e.g. by the prior summable inverse-square pulse truncation; no microscopic-limit theorem is deduced backwards in time.

## 3. Sharpness of the little-oh scale for universal *uniform-intensity* conclusions

Take \(J\mid N\), with \(J\to\infty,\ J/N\to0\) and \(N\) odd, and \(A_N\) equal to \(N/J\) repeated copies of a regular \(J\)-gon. Its discrepancy is exactly \(1/J\) (using the angular arc convention above); \(p_m=0\) for \(1\le m<J,\ p_J=N\). At \(t=C/J\), any fixed \(C>0\), the exact conditional first-trace identity (TRACE2488, or first-moment Blaschke formula) yields
\[
 \big|P_t p_J(A_N)\big|/N=e^{-C/2}\,\frac{\sinh(CJ/(2N))}
                {J\sinh(C/(2N))}\ \longrightarrow\ e^{-C/2}.
\]
Indeed the \(z^J\)-coefficient of \(e^{-a}D(e^{a/N}z)/D(e^{-a/N}z)\) is
\(-e^{-a}(2/J)\sinh(aJ/N)p_J\) exactly, since lower logarithmic coefficients vanish; use \(a=tJ/2\) and divide its modulus by \(2\sinh(a/N)\). At a smooth compact unfolded test \(f\) with integral one, let \(G_N(\theta)\) be the true expected sum of its translates around observation angle \(\theta\) (use the natural periodization). The modulus of the frequency-\(J\) Fourier coefficient of \(G_N\) is \(|\widehat f(J/N)|\, |P_t p_J|/N\), by a change of variables, and therefore does not vanish. Uniform-angle convergence of the local first-intensity tests to their Sine value one is impossible. Here \(Nt\to\infty\) and \(D_N/t_N=1/C\) can be arbitrarily small but fixed. This is an all-start information sharpness example, not a native counterexample and not a claim about weak Laplace convergence in isolation without first moments.

**Inputs and credit.** Direct project dependencies: FLOW014 (finite contour and determinant formulas, source SHA 148d2daf...), FM017 (potential identities and saddle conventions), TRACE632 (actual pressure and discrepancy), TRACE2488 (first-mean sharpness witness), TRACE2487 for the scope of the previous slower native heat result. The finite arbitrary-start kernel is the Kieburg–Li–Zhang–Forrester kernel already admitted by FLOW014; no new kernel or external universality contract is imported. No original/noiseless statistic is modified.
