# Coarea transport of finite-neighbor gaps between physical and return spectra

Registered scope: **BGS-TRACE-873**.

In this theorem the physical comparison is averaged over a uniform boundary phase \(\eta\) on the port subspace. This averaging cannot be replaced by the one fixed physical unitary at \(\eta=1\). The theorem transports the statistics, but neither establishes their value nor assumes microscopic universality.

Let \(U\) be the actual original unitary, let \(P\) be the diagonal union of the fixed rounded position port strips, and \(Q=I-P\), \(d=\mathrm{rank}\,P\), \(\mu=N/d\). Use
\[
  U_\eta=(\eta P+Q)U,\qquad
  \Phi(w)=wPUP+w^2PUQ(I-wQUQ)^{-1}QUP,\qquad |\eta|=|w|=1 .
\]
The maintained native return estimates make the hidden block resolvent well-defined on the circle. The block determinant identity gives
\[
 \det(I-wU_\eta)=\det(I-wQUQ)\det(I-\eta\Phi(w)).
\]
In particular a physical eigenphase with \(w=e^{i\theta}\) is a crossing of some unwrapped return eigenphase at the level given by \(\eta^{-1}\), with its full multiplicity.

## Delay and uniform physical port equidistribution

Put \(\Gamma(\theta)=-i\Phi(e^{i\theta})^*\partial_\theta\Phi(e^{i\theta})\). For any fixed \(p\in P\), let \(q=w(I-wQUQ)^{-1}QUPp\), so that
\[
         wU(p,q)=(\Phi(w)p,q).
\]
Differentiating in \(\theta\) at fixed \(p\) and testing with the same vector on each side gives
\(\langle p,\Gamma p\rangle=\|p\|^2+\|q\|^2\). Polarization yields the full Gram identity; in particular \(\Gamma\succeq I\). At a crossing choose orthonormal port eigenvectors diagonalizing the compression of \(\Gamma\) to the crossing eigenspace. The corresponding lifted physical vectors have diagonal Gram with entries \(v_j=\langle p_j,\Gamma p_j\rangle\); after normalization the physical port mass is exactly \(1/v_j\), also for a repeated eigenvalue. The degree of the scalar determinant \(\det\Phi\) is \(N\) by the block determinant identity and the absence of hidden-block unit-circle eigenvalues.

The fixed-time native Egorov estimate also proves uniform port equidistribution for \(\{U_\eta:|\eta|=1\}\): in any orthonormal eigenbasis,
\[
       \sup_{\eta}
       \frac1N\sum_{j=1}^N
          \left|\|P\psi_j^\eta\|^2-\frac dN\right|=o(1).
\]
Here is why the phase and the sharp ports do not add a dynamical hypothesis. Approximate the step port indicator by a fixed smooth real cutoff with small seam support. Both its difference from \(P\) and the difference between \(\eta P+Q\) and its smooth exponential have arbitrarily small normalized Hilbert--Schmidt norm, uniformly in the angle \(\eta\); the latter bound follows from the same seam support. At every fixed time use the telescoping comparison of the two unitaries. The smooth phase factor is a zeroth-order multiplier, with its commutator with smooth observables tending to zero uniformly in the compact phase parameter. Hence the smooth twisted unitary has the same fixed-time canonical map \(F\) as \(U\). The spectral variance of the centered port observable is bounded by the squared normalized HS norm of its finite Cesàro average under conjugation. First take \(N\to\infty\) for the fixed time and cutoff, then shrink the seam for that time, then take the time to infinity; ergodicity of the fixed volume-preserving Anosov map makes the classical variance tend to zero. The estimate applies to any choice of eigenbasis at degeneracies. Cauchy--Schwarz turns the variance statement into the displayed absolute-mean version.

Let \(\alpha_j(\theta)\) be continuous ordered return phase lifts with \(\alpha_{j+d}=\alpha_j+2\pi\). They are absolutely continuous, monotone with slopes \(v_j\ge1\) almost everywhere; at a repeated root the coincident ordered lifts may exchange local analytic branches, and the compressed delay eigenvalues supply the crossing multiplicities and slopes. Period shift is a relabeling \(\alpha_j(\theta+2\pi)=\alpha_{j+N}(\theta)\), by the exact determinant degree. Coarea in the level \(-\arg\eta\), counting all crossings, now gives the actual integrated \(L^1\) delay control
\[
  \frac1d\int_\theta\sum_{j=1}^d |v_j(\theta)-\mu|
     =\frac1d\int_\eta \sum_{i=1}^N
                |1-\mu\|P\psi_i^\eta\|^2| =o(1),
\]
with normalized Haar throughout. This identity directly uses the eigenvector lift and does not invert a small measured mass. No pointwise uniform velocity bound or Hardy--Littlewood maximal estimate is needed for the following fixed-neighbor comparison.

## Gap transport

Fix \(j_0\ge1\). At a crossing \(\alpha_j(\theta)=\varphi\), let \(\theta'\) be the \(j_0\)-th succeeding physical crossing at that same level in increasing \(\theta\), including multiplicity. It is the root of \(\alpha_{j-j_0}(\theta')=\varphi\): continuous ordered branches cannot overtake; cyclic wrap is taken care of by the lifted indices. Thus, with
\[
    X=\frac{N}{2\pi}(\theta'-\theta),\qquad
    Y=\frac d{2\pi}[\alpha_j(\theta)-\alpha_{j-j_0}(\theta)],
\]
one has \(Y=(d/2\pi)\int_\theta^{\theta'} v_{j-j_0}(s)\,ds\) exactly. Using decreasing rather than increasing physical angle merely reverses the cyclic adjacent gaps; after the full anchor sum the single \(j_0\)-step spacing distribution is unchanged.

For bounded compactly supported Lipschitz \(f\), its normalized \(\eta\)-averaged physical \(j_0\)-neighbor statistic equals
\((1/N)\int_\theta\sum_j v_j(\theta) f(X)\) by coarea. Replace \(v_j\) by \(\mu\) here at cost \(o(1)\), by the already obtained integrated delay bound and boundedness of \(f\). If at least one of \(X,Y\) is in the support of \(f\), then \(\theta'-\theta\le C_f/d\), because \(v_{j-j_0}\ge1\) and \(N/d\) is bounded. If neither is in the support, the difference vanishes. Hence the unweighted average of \(|f(X)-f(Y)|\) is bounded by
\[
 \frac{C_f}{d}\int_\theta\sum_j d
      \int_{|\tau-\theta|\le C_f/d}|v_{j-j_0}(\tau)-\mu|\,d\tau=o(1).
\]
This is just Fubini: periodic monodromy is a permutation on the lift bundle, so shifts of \(\theta\) in the integration and relabeling by \(j_0\) preserve the integral of the sum. The same proof applies to any fixed finite vector of successive spacings, using anchored neighbor distances and then differencing, with the cyclic orientation chosen consistently. Thus the phase-averaged physical and angle-averaged return statistics agree asymptotically for these tests. This remains an averaged transport statement: neither it nor its uniform port-mass input transfers finite data at the sole phase \(\eta=1\) to a microscopic law for either family.
