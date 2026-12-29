# CUE/Plancherel comparison: annealed normalization is not the native bulk target

For every unitary \(U\), \(x=e^{-a/N}\), write the complete Schur Cauchy partition law \(P_U(\lambda)=x^{|\lambda|}|s_\lambda(U)|^2/Z_U(x)\), with \(Z_U(x)=\exp(\sum_{m\ge1}x^m|\operatorname{Tr}U^m|^2/m)\). The actual pin is a single deterministic \(U_N\); the following CUE calculation diagnoses an attempted bulk comparison. It is not a new randomization of that pin.

Haar \(U(N)\) Schur orthogonality gives \(\mathbb E_{\rm Haar}|s_\lambda(U)|^2=1\) for \(\ell(\lambda)\le N\). It does **not** give Haar-averaged normalized partition law proportional to \(x^{|\lambda|}\). That latter simple law occurs under the tilted Haar measure with density \(Z_U(x)/\mathbb E_{\rm Haar}Z_U(x)\), because
\[
  \frac{\mathbb E_{\rm Haar}[Z_U(x)P_U(\lambda)]}{\mathbb E_{\rm Haar}Z_U(x)}
  =\frac{x^{|\lambda|}}{\sum_{\ell(\nu)\le N}x^{|\nu|}}.
\]
The column multiplicities \(C_j=\lambda_j-\lambda_{j+1}\), \(1\le j\le N\), with \(\lambda_{N+1}=0\), are then independent geometric variables with mean \(x^j/(1-x^j)\). Hence the tilted expected partition size is
\[
 N^{-2}\sum_{j=1}^N \frac{j}{e^{aj/N}-1}
 \longrightarrow \int_0^1\frac{t}{e^{at}-1}\,dt .
\]
But for ordinary Haar sampling of \(U\) followed by the normalized conditional \(P_U\), the exact trace form factor \(\mathbb E_{\rm Haar}|\operatorname{Tr}U^m|^2=\min(m,N)\) gives a different expected normalized size,
\[
 N^{-2}\sum_{m\ge1}e^{-am/N}\min(m,N)
 \longrightarrow \int_0^\infty e^{-at}\min(t,1)\,dt
 =\frac{1-e^{-a}}{a^2}.
\]
The first limit is strictly larger for every \(a>0\): \(t/(e^{at}-1)=e^{-at}t/(1-e^{-at})>e^{-at}/a\) for \(t>0\), and \(\int_0^1e^{-at}/a\,dt=(1-e^{-a})/a^2\). Thus even in CUE, ordinary character orthogonality is insufficient for a normalized bulk partition approximation: averaging the unnormalized weights changes the answer by an order-one amount on the size/\(N^2\) scale.

There is an exact character Fourier explanation, but not a native upper bound. In each fixed box count \(d\), write \(p_\rho=\prod_j p_{\rho_j}\), \(z_\rho=\prod_m m^{C_m(\rho)}C_m(\rho)!\), where \(p_m=\operatorname{Tr}U^m\) and \(\rho\vdash d\). The symmetric group Frobenius identity \(s_\lambda(U)=\sum_{\rho\vdash d}\chi^\lambda(\rho)p_\rho/z_\rho\) is the orthogonal class-character transform of the vector \(p_\rho/\sqrt{z_\rho}\). All transformed coordinates at length \(>N\) vanish exactly, but the weights of the remaining shapes include coherent cross terms over conjugacy classes. The exact compound Poisson law of the *total* degree follows by summing squared amplitudes over all shapes (orthogonality); it gives no independent Plancherel approximation for shape conditional on degree. No estimate controlling these coherent shape amplitudes uniformly in the native \(d\asymp N^2\) regime has been established. In particular known pressure-prefix exact comparisons with divergent versus bounded radial means have the same low model-space occupation law, so finite-rank support and prefix input alone cannot control bulk size.

Checkpoint only: this observation does not add a claimed native asymptotic or replace the registered occupation/concentration theorem.
