# Universal leading connected cumulants of the quadratic discounted field

**BGS-TRACE-405 (scoped).**

Let \(T\) be any ergodic toral automorphism as in the [connected-filter theorem](toral_connected_filter_cumulants.md). For a real centered **finite** trigonometric polynomial \(X\) under Haar, set \(X_j=X\circ T^j\), \(L_\rho=\sum_{j\ge0}\rho^jX_j\), \(0<\rho<1\). Put \(c(h)=\mathbb E[X_0X_h]\) and \(\sigma_X^2=\sum_h c(h)\). This sum is finite: the native Fourier support is finite and a nonzero label cannot be periodic. Indeed \(\sigma_X^2\ge0\), by the limit of \(m^{-1}\operatorname{Var}(\sum_{j<m}X_j)\). For \(r\ge2\) let \(S_r(\rho)\) be the sum over all \(r-1\) lags of the joint cumulant of \(r\) copies of \(L_\rho^2\) (or its centered version), with one time fixed to zero. Then
\[
  \boxed{\quad\lim_{\rho\uparrow1}(1-\rho)^{2r-1} S_r(\rho)
      =(r-1)!\binom{2r-2}{r-1}\left(\frac{\sigma_X^2}{2}\right)^r.\quad} \tag{1}
\]
If \(\sigma_X^2=0\) the displayed leading coefficient vanishes, not a claim of a pole of that order. In particular for **every** ergodic toral automorphism and single cosine \(X=\cos(2\pi v\cdot x)\), \(v\ne0\), \(\sigma_X^2=1/2\) and this equals \((2r-2)!/[(r-1)!\,4^r]\).

**Proof.** With \(2r\) raw occurrences, only partitions into \(r\) pairs can contribute at order \(2r-1\); every diagram with a larger block is \(O((1-\rho)^{-(2r-2)})\) by the connected-filter theorem. Connected pairings for quadratic groups form one cycle. For \(r\ge3\) the number is \(2^r(r-1)!/2\): choose an undirected cycle on labeled groups and assign its two incidences to the two labeled slots at each vertex. For \(r=2\) the two matchings form a doubled edge, giving the same count \(2^{r-1}(r-1)!\).

The exact filtered covariance is
\[
 C_\rho(k)=\frac{\sum_h c(h)\rho^{|k-h|}}{1-\rho^2}.
\]
It follows by summing two half-line geometric filters and stationarity. Write \(\epsilon=1-\rho\). As \(\epsilon k\to t\), \(\epsilon C_\rho(k)\to(\sigma_X^2/2)e^{-|t|}\). Uniformly near \(\rho=1\), \(\epsilon|C_\rho(k)|\le C_X e^{-\epsilon|k|}\) since \(c\) is finitely supported. Each cyclic product therefore gives the same rescaled lag Riemann sum tending to
\[
 \left(\frac{\sigma_X^2}{2}\right)^r
 \int_{\mathbb R^{r-1}}\prod_{i=1}^r e^{-|t_{i+1}-t_i|}\,dt_2\cdots dt_r
 = \left(\frac{\sigma_X^2}{2}\right)^r (e^{-|\cdot|})^{*r}(0),
 \qquad t_{r+1}=t_1=0 .
\]
Dominated convergence on the grid cells holds because the cycle length is at least \(\sum_{j\ge2}|t_j|/(r-1)\); replacing by neighboring mesh points costs a uniform factor. With angular Fourier variable \(\xi\), the transform of \(e^{-|t|}\) is \(2/(1+\xi^2)\). Fourier inversion at zero and the elementary beta integral give \((e^{-|\cdot|})^{*r}(0)=\binom{2r-2}{r-1}/2^{r-1}\). Multiplication by the number of cycles proves (1).

For \(r=1\), if uncentered, \((1-\rho)\mathbb E L_\rho^2\to\sigma_X^2/2\). Write \(c_r\) for these leading coefficients, including \(r=1\). The coefficient identity therefore has the Catalan form
\[
      \sum_{r\ge1}c_r z^r/r! = \frac{1-\sqrt{1-2\sigma_X^2 z}}2 .
\]
For centered quadratic observables omit the linear coefficient. This is a **coefficientwise identity only**: fixed-\(r\) limits do not prove convergence of a rescaled full pressure, logarithmic moment generating function or partition function on any open complex neighborhood. These universal constants describe a classical toral discount limit, not the physical fixed-coupling quantum spectrum.
