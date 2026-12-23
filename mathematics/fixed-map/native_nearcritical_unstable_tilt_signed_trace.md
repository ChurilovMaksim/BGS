# Actual near-critical unstable tilt: signed trace bound and the remaining unitary threshold

**Claim:** BGS-TRACE-1135.

Keep the original odd \(N\), zero character, literal \(\tau\), TRACE-765's conditioned compact corrected transfer \(\mathcal E_0\), and its exact action and feedback. Let \(\delta\) be complex, \(|\delta|\le1/8\), \(\Re\delta\ge0\). Define the twisted actual orbit sum
\[
 p_{N,\delta}(m)=\sum_{F^m x=x} a_{m,x}\Lambda_{m,x}^{-\delta}
               a^{\mathrm{pq}}_{m,x}(N)\exp(B_{m,x}/N).
\]
Here \(a_{m,x}=|\det(I-DF^m)|^{-1/2}\). Thus the effective unstable exponent is \(s=1/2+\delta\). Signed damping is toward \(s>1/2\); \(s<1/2\) is the amplified direction, not a way to invoke a contractive band.

Replace TRACE-765's bare scalar \(\sqrt\lambda\) by \(\lambda^{1/2-\delta}\) (real logarithm of \(\lambda\)), and its continuous scalar rate \(a+b/N\) by \((1-2\delta)a+b/N\). Keep the whole vertical map, feedback polynomial and connection lift unchanged. Let \(\mathcal E_\delta\) be this actual real packet transfer and \(\widehat{\mathcal E}_\delta=\lambda^\delta\mathcal E_\delta\), so the latter shares the original bare step. Uniform trace norm \(O(N)\) and the perturbation bound
\[
 \|\widehat{\mathcal E}_\delta-\mathcal E_0\|
       \le C_{\mathrm K}\tau|\delta|
\tag{A}
\]
follow from the same TRACE-765 §D weighted real estimate. The difference of kick generators is only the scalar \(-2\delta \sum_d g_d K_t^{-1}W_d K_t\otimes e^{\varepsilon S_d} a_d\), not the horizontal translation or vertical transport. Put a fixed intermediate packet-radius gap on this difference, as in the actual order-zero Duhamel comparison, and propagate on either side with the unchanged energy estimate allowing this bounded scalar multiplier. The bare gain supplies those gaps and the time integral supplies \(\tau\). All degree estimates, transfer graph regularization, and remaining trace-class radius inclusions are exactly the same as for \(\mathcal E_0\). One may take \(C_{\mathrm K}\le10^{45}\) by using the conservative \(10^{38}\) source cross-gap generator bound (the scalar difference alone is smaller), original bare gain \(10^6\), and one fixed factor for both tiny-time propagator norms; no derivatives of the central unitary are taken.

The fixed annular contours \(|z|=1/2,2\) of TRACE-765 are admissible uniformly for \(\widehat{\mathcal E}_\delta\) by (A). On them the resolvent norm is at most \(2\cdot10^{15}\) after this tiny perturbation of the bare comparison. Write \(\widehat\Pi_\delta\) for the corresponding rank-N Riesz projection. The vacuum embedding \(J\) and readout \(C\) of TRACE-765 continue to condition its band: \(C\widehat\Pi_0 J=I+O(N^{-2})\), and the perturb resolvent identity bounds both
\[
 C\widehat\Pi_\delta J-C\widehat\Pi_0 J,\qquad
 C\widehat{\mathcal E}_\delta\widehat\Pi_\delta J-
 C\widehat{\mathcal E}_0\widehat\Pi_0 J
\]
by \(C_{\mathrm C}\tau|\delta|\). Indeed their contour integrals insert one product of two resolvents and the difference (A), and the \(z\)-weighted integral handles the second quantity without multiplying by a rough bare operator norm. A conservative explicit coefficient is \(C_{\mathrm C}\le10^{78}\): sum contour factors at most \(2+1/2\) for the first, \(4+1/4\) for the second, square the above \(2\cdot10^{15}\), use \(C_{\mathrm K}\le10^{45}\), and use the sharper \(\|C\|\|J\|\le20\). With the normalized packet, the squared transforms of \(1,\delta_0\) are respectively \(2\sqrt\pi e^{-p^2}\) and \(\pi^{-1/2}e^{-q^2}\). The weighted dual norm product is bounded by \(AB/(\pi\sqrt2)\), where \(A=\int e^{-t^2+.2\langle t\rangle}dt\le e^{.22}\sqrt{2\pi}\) and \(B=\int e^{-.2\langle t\rangle}dt\le10\); even the looser radius convention gives a bound below 20. The vertical vacuum has norm one. The resulting coefficient is below \(3.4\cdot10^{77}\), in particular \(10^{78}\). Thus \(C_{\mathrm C}\tau\le .01\) at the literal coupling. Set
\[
 B_\delta=(C\widehat{\mathcal E}_\delta\widehat\Pi_\delta J)
                 (C\widehat\Pi_\delta J)^{-1}.
\]
It is the conditioned exact normalized outer band, and
\[
 \|B_\delta-U_N\|\le C N^{-2}+.05|\delta|
\tag{B}
\]
for sufficiently large N. To see the coefficient, extract the difference from \((C\widehat E_\delta\widehat\Pi_\delta J)-B_0(C\widehat\Pi_\delta J)\), and use \(\|B_0\|=1+O(N^{-2})\); the inverse is uniformly close to 1 in norm by the small \(|\delta|\) and above bound.

The exact graph trace has numerator \(\Lambda_m^{1/2-\delta}\) and the same base/vertical denominators and phases as before. Its difference from \(p_{N,\delta}\) is \(O(.54^m)\) uniformly for \(\Re\delta\ge0\): the relative determinant correction is \(O(.2^m)\), while \(|\Lambda^{-\delta}|\le1\) and the existing absolute geometric amplitude bound applies. Inner-band powers of the normalized transfer are \(O(2^{-m})\) by the fixed contour and one trace-norm factor; reinstating \(\lambda^{-\delta}\) does not increase their modulus. Consequently
\[
 |p_{N,\delta}(m)|\le C N
 \exp\big[-m(\Re\delta)\log\lambda+.05m|\delta|+Cm/N^2\big]
 +CN(.54)^m .
\tag{C}
\]
This covers complex tilt in any fixed cone \(|\delta|\le4\Re\delta\) inside the stated small disk. In particular it gives exponential damping at Heisenberg clocks for real \(\delta\gg1/N\), with no asymptotic lower bound on \(\delta\) relative to the small fixed coupling. The leading exponent slope \(\log\lambda\) arises from the exact bare scalar, not from an assumed constant unstable cocycle.

For fixed real \(\delta\in[0,1/8]\), one can also normalize the absolute orbit weights as a positive probability law proportional to \(a_m\Lambda_m^{-\delta}\). Because \(\#\operatorname{Fix}F^m\asymp\lambda^m\) and \(\Lambda_m\le\lambda_+^m\) with \(\lambda_+/\lambda=1+O(\tau)\), its positive normalizing mass is at least \(c\exp(m[\log\lambda-(1/2+\delta)\log\lambda_+])\). A fixed integer action harmonic at level \(\ell=jN\) has transfer scalar \(j b/N\) if keeping j times the physical feedback. For \(j\) fixed, its difference from the calibrated lift scalar \(b/\ell\) is a bounded scalar perturbation \(O(j/N)\) at the generator, hence contributes only \(O(\tau j m/N)\) in the growth exponent on \(m\asymp N\). For **even** \(\ell\), this relative near-critical conditioned band comparison is not used here (it would require extending the conditioned parity proof, beyond the even-level contractive norm bound). On the literal odd level (and any auxiliary odd j with the appropriate calibrated level lift), this gives exponential relative action Fourier decay even with joint small unstable tilt. This relative decay is weaker than an unnormalized small primitive trace: the positive half-density orbit mass itself is exponentially large.

The exact transfer at \(\delta=0\) still contains the original unitary spectrum. Undoing the tilt removes \(\Lambda_m^{-\delta}\), whose leading factor \(\lambda^{-\delta m}\) is exactly the source of the damping in (C). A comparison at \(\delta m=O(1)\), or at slow divergence with common scalar removed, cannot by itself turn this into \(o(N)\) for the unweighted primitive trace or a microscopic eigenangle cap. The pressure-zero and pressure-tilted bounds thus identify, rather than cross, the unitary half-density barrier.
