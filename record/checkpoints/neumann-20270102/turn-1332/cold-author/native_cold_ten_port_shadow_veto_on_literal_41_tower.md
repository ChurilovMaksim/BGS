# A bounded cold shadow survives every ten-port perturbation at the literal thirty-third level

For the unmodified zero-characteristic \(U_N=\exp(iN10^{-80}A_N)M_N\) at \(N=41^{33}\), and **every** true unitary multiplier \(W\) with \(\operatorname{rank}(W-I)\le10\), the actual common-origin unfolded spectrum of \(WU_N\) has a bounded local observable separated from Sine₂ by **more than \(0.10\)** in expectation in its natural count units. The same quantitative veto holds at each literal \(11\le n\le32\), \(N=41^n\). The test, the rank ceiling and the physical strength are identical at all these dimensions, including \(W=I\); arbitrary mixtures/adaptive port choices made before selecting the observing origin are allowed. The test only sees the unmarked positions, not eigenvectors, force types, a preassigned eigenangle phase, a twist ensemble, or a separately randomized origin for each tooth. The observable is bounded by 24, so after normalization this yields TV distance \(>0.10/24\) for the observation. This is a finite physical stability result, not an infinite fixed-strength counterexample or a ten-port obstruction to calibrating one scalar \(V_N\). Indeed three ports calibrate that scalar at the earlier levels. This strengthens the rank-three finite bounded-count obstruction of TRACE-1884 by using the previously proved *actual old* native phase blocks and scanning one common phase. The scan has finite but fairly long spatial support, unlike the short single-window test there.

## 1. Actual old phase blocks and their two matching errors

Use unfolded turns on the circumference-\(N\) circle, \(D=41/5,\ T=5N/41,\ P=41D=1681/5\). Among the true bare teeth \(t_\circ+Dj\) the *old* ones have \(j\equiv0\bmod41\), i.e. form exactly one \(P\)-grid, with density \(c=1/P=5/1681\). Their bare multiplicity \(d_j=8\sum_{a=0}^{n-1}{\bf1}_{41^a\mid j}+{\bf1}_{j=0}\) is at least 16. For \(n\ge3\), exactly \(1/41\) of these teeth have multiplicity at least 24, so selecting \(h_j=\min(d_j,24)\) separate labels gives mean \(16+8/41\) per old tooth. Select no labels on the five deepest exceptional old teeth at \(n=33\); this loses at most \(120/(cN)\) in the mean, not a fraction \(5/41\).

The native input at \(n=33\) is the common-seam proof native_n33_independent_geometric_sign.md, Part I, “Common-seam transport” and “Additional good cells R”, together with the actual dominant block in physical_native_41_n33_common_diagonal_certificate.md §C. At each retained old tooth the dominant diagonal model has \(d_j-4\) exact zero shifts and two separate old/primitive off-diagonal pairs of amplitude \(w_0=.45\sqrt{D\kappa}\), \(\kappa<.056467\); their eigenvalue shifts are \(\pm w_0\), two of each. Thus in *unfolded* units even the four moving labels are within
\[
 b_0=(D/(2\pi))w_0 < 2/5
\]
of that tooth. We do not pretend all the old labels were zero or use the fifth singular primitive class as an old class. Use the existing within-block ordered Hermitian matching to the regular onsite spectrum, giving absolute additional displacements \(a_i\), and the same already selected seam's matching from onsite to the true, fully fixed \(U_N\), additional distances \(\beta_i\). The old teeth are a subset of R in the geometric-sign source: its compressed norm/cellwise ordered estimate, prior to restriction to zero tags for its own subsequent cosine proof, gives
\[
 N^{-1}\sum_{i\text{ selected}} a_i^2 < .000898,\qquad
 N^{-1}\sum_{i\text{ selected}}\beta_i < .01614 .
 \tag{1}
\]
The second is the global native budget, charged once in full. The first is not a bound for unconditioned displacement from *bare*, and the two legs are not independently chosen. Both charges are in unfolded units. At \(11\le n\le32\) use the same old grid, take bare displacement zero upfront, \(a_i=0\), and use the actual first-moment transport \(\sum\beta_i/N<.001\) from TRACE-997 and the stronger earlier-level transport (the full circles have unfolded \(W_1\le D(.0000965)<.001\) at 32 and \(<.000039\) through 31). Hence (1) with these loose upper bounds holds there also. No teeth need removal there. The lower index 11 is only a conservative choice ensuring the test length is tiny relative to the genuine circumference; no assertion here is needed about windows wrapping a tiny early circle.

## 2. One bounded observation with an unknown common phase

Use the tent with a flat top
\[
  f(x)=\bigl(1-(|x|-21/40)_+/(5/2)\bigr)_+.
\]
It has plateau radius \(21/40=2/5+1/8\), Lipschitz constant \(2/5\), and integral \(71/20=3.55\). Let \(K=4096\) and for a locally finite point measure \(\xi\) on the real line put
\[
 T(\xi)=\max_{s\in[0,P]}
       K^{-1}\sum_{j=1}^K
       \min\!\left(24,\ \int f(x-jP-s)\,d\xi(x)\right).
 \tag{2}
\]
It is bounded, nonnegative, and continuous in the vague topology: the translates form a compact family in sup norm on one compact support, and on any vaguely convergent sequence the masses on a slightly enlarged compact are bounded. The common phase \(s\) is *not* fit separately at every site. Positions are centered just once by an independent uniform origin \(X\) on the physical circle; extend its point set periodically before applying (2). The spatial span is under \(1.38\cdot10^6\) mean spacings, fixed at every size and far smaller than \(41^{11}\).

For each actual chosen label associated to a retained old tooth \(t\), a real lift of its distance from the tooth costs at most \(2/5+a_i+\beta_i\). By the plateau, Lipschitz bound, and elementary \(4\epsilon(x-\epsilon)_+\le x^2\) with \(\epsilon=1/8\),
\[
 f(x_i-t)\ \ge\ 1-\frac{a_i^2/(4\epsilon)+\beta_i}{5/2}
 \tag{3}
\]
using the nearest physical lift. Other lifts/labels only augment this lower bound. Multiplication by a rank-\(r\) unitary changes the number of points in **each single oriented interval** by at most \(r\), including arbitrary genuine adaptive eigenrays, by successive rank-one circular interlacing. Writing the tent as the positive uniform mixture of its superlevel intervals implies the corresponding weighted sum at one site can decrease by at most \(r\). The argument is for one site at a time; it does not charge only one rank unit over the entire disconnected grid. After capping at 24 the lower bound \(h_j-r-\sum_{\rm selected}(a_i^2/(4\epsilon)+\beta_i)/(5/2)\) persists since \(h_j\le24\). Bad deepest cells are harmless, with \(h_j=0\) and no inferred input. For the translated true spectrum, choose the single scan phase aligning all \(K\) old sites with the genuine lattice; it depends measurably on the one common origin. For each fixed \(j\) the index of its aligned tooth is uniform over the circular old grid (write the origin as an old-grid uniform index and independent remainder). Averaging (3) and using (1) gives at \(r\le10\)
\[
 \mathbb E T(\xi_{WU_N}^X) \ \ge\ 16+8/41-120/(cN)-10
       -\frac{.000898/(4\epsilon)+.01614}{(5/2)c} > 3.78 .
 \tag{4}
\]
This covers the fully finite genuine spectrum; no assumption on the unknown distribution of the displacements or on translation invariance by \(P\) of the native eigenpoints is used.

## 3. A rigorous Sine₂ bound for the maximized statistic

Take scan grid \(s_\ell=\ell P/34000,\ 0\le\ell\le34000\), including both endpoints. A nearest gridpoint moves each site by \(<1/200\). Do **not** wrap a fitted offset between \(0\) and \(P\) without adjusting the finite endpoints. For the Sine₂ upper replace each \(f\) by the tent \(f_+\) with its plateau widened by \(1/200\), and drop the cap. Every scan value is bounded by a grid sum \(Y_\ell\) divided by \(K\). For any grid,
\[
 Y_\ell=\int h_\ell\,d\xi,\qquad h_\ell(x)=\sum_{j=1}^K f_+(x-jP-s_\ell),
 \qquad 0\le h_\ell\le1,\quad \int h_\ell=K(3.55+.01)=3.56K .
\]
Distinct sites have disjoint support, so \(h_\ell\le1\) pointwise. For the Sine projection DPP the moment generating functional at this positive compactly supported weight obeys \(\mathbb E\exp(tY_\ell)\le\exp\int(e^{t h_\ell}-1)\): the factorial expansion for the generating functional has nonnegative integrands, and its correlation determinants are at most one by the diagonal-one Gram bound. This uses the genuine Sine₂ reference; no independently resampled Sine observations are assigned to different scan phases.

With \(A=5/2\) and widened top radius \(\alpha=21/40+1/200\) we have \(\int f_+^2=2\alpha+2A/3=1.06+5/3<2.727\). For \(0\le h\le1,\ 0<t<1\), the exponential series gives \(e^{th}-1\le th+(th)^2/[2(1-t/3)]\) by successive factorials starting at order two. Jensen's inequality for the logarithm and the finite union of exponentials, with \(t=1/25\), therefore give
\[
  \mathbb E_{\rm Sine_2} T
   \le 3.56+\frac{.04(2.727)}{2(1-.04/3)}
                   +\frac{\log(34001)}{4096\cdot.04}<3.68.
 \tag{5}
\]
For an explicit rational guard use \(\log(34001)<10.44\), since the positive exponential Taylor sum through order 25 at 10.44 exceeds 34001. Keeping the genuine squared-tent integral instead of replacing \(h^2\) by \(h\) matters for this numerical margin. Thus (4) and (5) prove the claimed \(>0.10\) with no asymptotic replacement of the actual finite packet or of its capped, fitted readout. The factor \(1/24\) in the variation lower bound follows from layer cake for bounded nonnegative observables.

**Boundary.** The actual nonuniversality signal in this test is a common old-grid mass pattern stable under ten arbitrary ports. It is not a proof of the unperturbed canonical post-Heisenberg value at \(n\ge34\), not a minimum rank for scalar calibration, and not a veto on the actual cold limit at fixed nonzero \(\tau\). Projection determinantal facts are used solely for the Sine₂ reference.
