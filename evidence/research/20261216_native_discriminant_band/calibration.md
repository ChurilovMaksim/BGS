# Radial defect and CUE calibration

In the notation of the [whole-band criterion](../../../mathematics/fixed-map/physical_native_discriminant_band_criterion.md), put
\[
 F_N(s)=N^{-2}\sum_{m\ge1}e^{-sm/N}|\operatorname{Tr}U^m|^2.
\]
At each positive cutoff \(a\), integrating the exponentially weighted sum from \(a\) to \(+\infty\), and subtracting the clock, gives
\(N^{-1}\sum_{m\ge1}e^{-am/N}(|p_m|^2-|p_m^{\rm clock}|^2)/m\).
The diagonal contributions cancel. For a finite simple spectrum the remaining pair logarithms tend, as \(a\downarrow0\), to the exact logarithmic discriminant difference, so
\[
 \frac{D_N}{N}=\int_0^\infty \left[F_N(s)-\frac1{e^s-1}\right]\,ds.
\]
The integrand is nonnegative by the established sharp Abel clock floor (TRACE-007 with the corresponding exponent). This is a separate access route, not a way to deduce the deficit from a single clock band.

With angular probabilities reweighted by \(\prod_{j<k}|\lambda_j-\lambda_k|^\beta\), the circular Dyson normalization is
\(Z_N(\beta)=\Gamma(1+N\beta/2)/\Gamma(1+\beta/2)^N\).
At \(\beta=2\), differentiation once and twice gives
\[
 \mathbb E_{\rm CUE}D_N=N(\log N-H_N+1)=(1-\gamma)N-\tfrac12+O(N^{-1}),
 \qquad
 \operatorname{Var}_{\rm CUE}D_N=N^2\psi_1(N+1)-N\psi_1(2)
   =(2-\pi^2/6)N-\tfrac12+O(N^{-1}).
\]
Here \(H_N\) is the harmonic sum and \(\psi_1\) is the trigamma function. The first identity also follows by substituting the exact CUE power expectation \(\min(m,N)\) in the radial formula. Thus an \(O(N)\) physical bound is on the natural comparator scale, but sublinear deficit would be anomalous rigidity. This comparator is not an assumption about the pinned operator. See [Dyson's original article and note added in proof](https://doi.org/10.1063/1.1703773) for the circular normalization.
