# The Gaussian Pell crossover excludes weak Sine₂ and delays void onset

Let \(E=1+\sqrt2\), \(N=u_r=(E^r-E^{-r})/2\) for odd \(r\), and \(a_r=\tau_N N\sqrt r\). **Weak Sine₂ on an odd-Pell sequence requires \(|a_r|\to\infty\)**. The earlier Gaussian crossover gave a pair-transform obstruction; the proof below uses bounded local statistics instead. Moreover, for the [uniform one-spacing onset](pell_onset_lower_scale_20261129.md),
\[
 \liminf_{\tau\to0,\ \tau\ne0}
 |\tau|\sqrt{\log(1/|\tau|)}\,N_{0.05}(\tau)
 \ \ge\ \frac{(11/5)\sqrt{\log E}}{E^2}.
\]
This raises the previous lower constant by a factor of 8.8. The estimate is asymptotic in small \(\tau\), not a finite numerical certificate at a prescribed \(\tau\), and does not establish existence of onset or the law at a fixed nonzero coupling.

## A bounded statistic from the normalized return

Use the return part of [BGS-FM-002](fixed_model_pell_crossover.md): if \(a_r\to a\) then the spectral probability measure of \(\rho^{-1}U_N^r\) converges to the wrapped Gaussian \(\mu_x\) with \(x=\sigma^2a^2/2\), \(\sigma^2=1650797/4000000\), and Fourier coefficients \(e^{-m^2x}\). In particular the absolute normalized trace at time \(r\) has limit \(e^{-x}>0\). Since \(r=o(N)\), the [linear-time trace necessity for weak Sine₂](weak_sine2_linear_trace_necessary_20261129.md) already gives the first conclusion, by extracting a convergent subsequence from any bounded sequence of the \(a_r\).

One can write an explicit bounded witness. If \(|a_r|\le B\) then \(d=e^{-\sigma^2 B^2/2}>0\) is a uniform asymptotic lower bound for the absolute normalized return trace, by compactness. At a uniform origin the count \(C_L\) in a fixed unfolded length \(L\) has mean \(L\), and the magnitude of its Fourier coefficient at time \(r\) equals \(L|\operatorname{Tr}U^r|/N\) times \(|\operatorname{sinc}(\pi rL/N)|\). Bounding this coefficient by the mean absolute centered count and using exact intensity gives
\[
 \liminf_r \mathbb E(1-C_L/L)_+\ge d/2 .
\]
For Sine₂, the same expectation is at most \(\sqrt{2+\log L}/(2L)\) when \(L\ge1\): in the projection-kernel variance formula split the integral at 1 and \(L\), with \(|K(x)|\le\min(1,1/(\pi|x|))\). At \(L\ge32/d^2\), the Sine₂ expectation is at most \(d/8\) by \(2+\log L\le L+1\le2L\). The bounded test uses a fixed interval for each \(B\), not a window growing with \(r\).

## Using the full return law at one spacing

Write \(\rho=e^{2\pi i\gamma}\) and let \(u\) be a uniform unfolded origin mod \(N\). Then \(\Phi=ru/N-\gamma\bmod 1\) is uniform mod 1. The positive probability measure
\[
 I\longmapsto \mathbb E[(C_L/L)\mathbf1_{\{\Phi\in I\}}]
\]
is the empirical spectral probability measure of \(\rho^{-1}U_N^r\) convolved with the uniform shift \(-rV/N\bmod1\), for \(V\) uniform on \([0,L]\). Indeed each level contributes on its arc of origins of length \(L\); conditionally on hitting that level, \(u\) is the level minus a uniform \(V\). The contribution of every level has mass \(1/N\), including multiplicities. The shift vanishes as \(r/N\to0\) at fixed \(L\), so this measure tends to \(\mu_x\) along \(a_r\to a\).

The centered quantity \(C_L/L-1\) has mean zero, hence its positive and negative parts have equal expectations. For every \(I\) with boundary \(\mu_x\)-null,
\[
 \liminf_r\mathbb E(1-C_L/L)_+
 \ge |\mu_x(I)-|I|| .
\]
At \(L=1\) the left side is the limiting lower void probability. Take \(I=(-1/4,1/4)\) on the phase circle. The endpoints have zero mass for all \(x\), including \(x=0\), where the mass is entirely at zero. For \(x>0\), Fourier integration gives
\[
 \mu_x(I)-\tfrac12
 =\frac2\pi\sum_{j\ge0}
       \frac{(-1)^j e^{-(2j+1)^2x}}{2j+1}
 \ge\frac2\pi\big(e^{-x}-e^{-9x}/3\big).
\]
At \(x=0\) the difference is \(1/2\) without a Fourier expansion. On \([0,3/4]\) the function inside parentheses has its minimum at an endpoint, since its derivative changes sign only from positive to negative. Both endpoint lower bounds after multiplication by \(2/\pi\) exceed \(0.29\): use \(e^{-3/4}>0.47\) and \(e^{-27/4}<0.005\). On \([3/4,1]\) it is at least \(e^{-1}-e^{-27/4}/3\); after the factor \(2/\pi\) this exceeds \(0.228\), using \(e^{-1}>0.36\) and \(\pi<22/7\). The exponential estimates follow from the alternating Maclaurin sum through degree five for the first two negative exponents \(3/4\) and 1, and the positive partial sum through degree five for \(e^{27/4}>200\).

When \(|a_r|\le11/5\), every limiting \(x=\sigma^2a^2/2\) is strictly below 1. Compactness of the multiplier interval now implies \(\liminf \Pr(C_1=0)\ge0.228\), uniformly in that range. The [Sine₂ upper bound](fejer_all_odd_void_20261129.md#reference-comparison-in-017018-017211) is \(0.17211\), leaving more than \(0.05\). Thus, for every sufficiently small nonzero \(\tau\), choose the last odd \(r\) satisfying \(|\tau|u_r\sqrt r\le11/5\). This \(r\) tends to infinity, and the void bound applies eventually. The next odd index fails the size condition, so
\[
 u_r > \frac{(11/5)u_r/u_{r+2}}{|\tau|\sqrt{r+2}} .
\]
As \(r\sim\log(1/|\tau|)/\log E\) and \(u_r/u_{r+2}\to E^{-2}\), failure at size \(u_r\) gives the stated onset lower bound. No quantitative convergence rate for the wrapped Gaussian is assumed.
