# Exact projected Fourier Gram and an abstract two-sided-unitary flat-rank-one countermodel to pairwise relative cancellation

**Scope.** This is an exact information boundary for the proposed entropy-normalized physical Gram strategy. The countermodel is deliberately NOT the literal BGS dynamics, not an actual hyperbolic root fiber or tree potential, and does not satisfy every geometric UNI hypothesis. It satisfies physical two-sided unitary trace normalization, full root-shift orthogonality, rank-one uniformly flat marked directions, scalar amplitude flatness and even exponential all-distinct-center relative cancellation (with exact separated scalar block products). These properties alone therefore do not imply small signed Half. The genuine BGS paired gap or extra structured center-synthesis estimate remains essential.

## 1. Exact normalized Gram for root Fourier multipliers

Use the marked boundary Gram source de07bd8b… notation: full finite root group Z, subgroup H of center shifts, dual annihilator Θ⁻, physical vector \(\ell_\theta=\operatorname{vec}(\mathscr L_\theta)/N\) with norm1 for every full compatible twist θ, normalized Fourier coefficients \(\ell_x\). Let M_χ multiply root coordinate x by the character indexed by dual χ. Let P_H be the orthogonal average of center translations. Then exact Parseval gives
\[
 G(\chi,\psi)
 :=|H|\langle P_H M_\chi\ell,P_H M_\psi\ell\rangle
 =\mathbb E_{\xi\in\Theta^-}\langle\ell_{\xi-\chi},\ell_{\xi-\psi}\rangle
 =\frac1{N^2}\mathbb E_{\xi\in\Theta^-}
 \operatorname{Tr}_{HS}(\mathscr L_{\xi-\chi}^*\mathscr L_{\xi-\psi}).
\tag{1}
\]
Signs depend only on the fixed Fourier convention. This Gram is PSD diagonal1. Therefore the exact entropy-normalized operator norm of the multiplier map on a frequency set Λ is determined by \(\|G|_\Lambda\|_{op}\):
\[
 |H|\|P_H(M_f\ell)\|^2
   =\sum_{\chi,\psi\in\Lambda}\overline{\widehat f(\chi)}\widehat f(\psi)
       G(\chi,\psi),
\]
with indices possibly reversed by inner-product convention. Thus going from row-character absolute coefficient control to Fourier ℓ² control is precisely a restricted Gram bound, not a consequence of unit pointwise physical norms.

For the ENTIRE frequency set, rank G≤|Θ^-| N⁴ (the physical vector space dimension is N⁴), trace G=|Z|. Hence
\[
 \|G\|_{op}\ge |H|/N^4,
\tag{2}
\]
exponential on Heisenberg clocks. There can be no dimension-free universal ℓ² multiplier inequality even for the actual unit vectors. A restricted localized frequency set might still admit one, but that is a new physical twist-map Gram estimate.

Within a single anti-twist coset χ0+Θ⁻, (1) is circulant. Its eigenvalues are exactly
\[
 |\Theta^-|\,\left\|\widehat{(\ell_{\xi-\chi_0})}_{\Theta^-}(w)\right\|^2,
 \quad w\in\widehat{\Theta^-},
\tag{3}
\]
using probability-normalized Fourier transform on the subgroup. Proof: expand the correlation depending on ψ−χ and apply finite vector-valued autocorrelation Parseval. Thus a polynomial Bessel bound on this whole coset is equivalent to a uniform physical-vector open-fiber Fourier coefficient bound at pressure-normalized scale. It is not already known from the scalar sorted root Gram near-orthogonality. The exact character ℓ¹ pressure transfer avoids (2), but cannot be replaced by ℓ² without additional restricted estimates.

## 2. A flat marked countermodel with genuinely two-sided physical unitary maps

Fix odd N. Put D=N². Choose large odd primes M_0,M_1>N+3, which may grow exponentially in N. More generally one may use a product of finitely or increasingly many distinct such primes per tape; the construction factors coordinate by coordinate. For clarity write one prime each. Define finite root center/anti groups of equal size
\[
 H=(\mathbb Z/N)^2\times\mathbb Z/M_0\times\mathbb Z/M_1,
 \quad W=\mathbb Z/M_0\times\mathbb Z/M_1\times(\mathbb Z/N)^2,
 \quad d=|H|=|W|=N^2M_0M_1.
\]
The full abstract root group is Z=H×W; use the standard paired dual coordinates (α_0,α_1,γ_0,γ_1;ω_0,ω_1,s_0,s_1) on the compatible twist group. Its anti subgroup Θ^- is precisely α_0=α_1=γ_0=γ_1=0. This is an abstract direct product root group, not the actual toral S fixed-point quotient.

For each tape t=0,1 fix b_t≠0 in the prime field (e.g.1), and choose N distinct a_i^{(t)} with 4 a_i^{(t)} b_t−1≠0. Define unit phases
\[
 f_i^{(t)}(\gamma,\omega,s)=
 e_{M_t}(a_i^{(t)}\gamma^2+\gamma\omega+b_t\omega^2)\,e_N(s^2).
\tag{4}
\]
Let B0(θ) be diagonal in the computational basis with eigenvalues \(e_N(i\alpha_0)f_i^{(0)}(\gamma_0,\omega_0,s_0)\). Let B1(θ) be diagonal in the discrete Fourier basis with eigenvalues \(e_N(j\alpha_1)f_j^{(1)}(\gamma_1,\omega_1,s_1)\). Both are genuine physical N-dimensional unitaries. Define exactly the two-sided map
\[
 \mathscr L_\theta(Y)=B_0(\theta)Y B_1(\theta)
\]
on normalized matrix HS, expressed in the usual orthonormal ordinary Weyl basis W_n. Its fixed eigenbasis consists of
\(P_{ij}=\sqrt N|i\rangle\langle f_j|\),
where f_j now denotes the normalized physical discrete Fourier vector (distinct from the phase function (4)). Each has squared HS norm1, and its coordinate vector p_{ij} in the Weyl basis has EVERY entry modulus 1/N:
\[
 |\operatorname{tr}_N(W_n^*P_{ij})|
 =N^{-1/2}|\langle f_j,W_n^*i\rangle|=1/N.
\tag{5}
\]
This follows because a raw/ordinary Weyl operator sends a computational vector to one computational vector times a scalar, and Fourier basis is flat. Thus \(\mathscr L_\theta=\sum_{ij}\lambda_{ij}(\theta)|p_{ij}\rangle\langle p_{ij}|\) for the product of the two eigenphases. These are actual two-sided unitaries, not arbitrary U(N²) matrices.

Fourier transform of the two-variable quadratic phase (4) has modulus 1/M_t on every (c,w) by nondegeneracy of its Hessian mod M_t: complete the square with
\[
 A_i=\begin{pmatrix}a_i&1/2\\1/2&b_t\end{pmatrix},
 \quad\det A_i=a_i b_t-1/4\ne0,
\]
giving
\[
 \widehat f_i^{(t)}(c,w,s')=\gamma_i M_t^{-1}
 e_{M_t}\left(-\tfrac14(c,w)A_i^{-1}(c,w)^T\right)\widehat g_N(s'),
 \quad |\gamma_i|=1,\quad |\widehat g_N|=N^{-1/2}.
\tag{6}
\]
The last modulus is the elementary odd-N quadratic Fourier sum (complete square; squared Gauss sum orthogonality since 2 invertible; composite odd allowed).

It follows that the normalized physical Fourier vector coefficient at root x=(i,j,c_0,c_1;w_0,w_1,s'_0,s'_1) is exactly
\[
 \ell_x=\frac1N\widehat f_i^{(0)}\widehat f_j^{(1)}
       \operatorname{vec}(|p_{ij}\rangle\langle p_{ij}|),
 \tag{7}
\]
a rank-one coefficient matrix direction with every physical mark-coordinate modulus 1/N² in that unit direction, and scalar norm |\ell_x|=1/d=|Z|^-1/2. Thus ∑||ℓ_x||²=1 and full root translates exactly orthogonal by the same norm-one Fourier calculation as in the actual marked Gram. The scalar c(x)=N² ℓ_x(0,0) has modulus identically 1/d, because the diagonal projector entry at the identity Weyl coordinate is 1/N² by (5); its squared mass is exactly1. The physical scalar trace function \(T(\theta)=N^2\ell_\theta(0,0)=\operatorname{Tr}(B_0B_1)\) satisfies |T|≤N for every full twist, just as native trace.

But at Θ^- every α_t=γ_t=0, so all f_i^{(t)} independent of i. B0 and B1 are scalar unitaries, hence \(\mathscr L_\theta\) is scalar I and |T(θ)|=N identically on Θ^-:
\[
 E_H:=\mathbb E_{\Theta^-}|T(\theta)|^2=N^2.\tag{8}
\]
This is the maximum possible coherent anomaly, despite all the exact normalization properties.

## 3. Exponentially small pairwise center interference nevertheless

For a fixed distinct center pair z=(i,j,c_0,c_1), z'=(i',j',c_0',c_1'), consider the scalar pair c(z+w) overline(c(z'+w)) on anti W. Its positive mass is exactly d^-2 under uniform averaging. The Fourier quadratic phase in (6) has w² coefficient \(-a_i/(4a_i b_t-1)\), injective as function of a_i, and cw coefficient \(1/(4a_i b_t-1)\ne0\). Therefore on each tape:
* If i=i' but c differs, the phase difference is a nonconstant linear character of w and its mean is exactly zero.
* If i≠i', the phase difference has nonzero w² coefficient, for every c,c'. The elementary prime-field Gauss bound gives mean magnitude M_t^-1/2.
* If i=i' and c=c', the normalized ratio is1.

The auxiliary D/N chirp phase factors on s' cancel identically in pair product, and the two tapes' expectations factor. Consequently for EVERY distinct center pair,
\[
 \frac{|\mathbb E_{w\in W} c(z+w)\overline{c(z'+w)}|}
 {\mathbb E_{w\in W}|c(z+w)c(z'+w)|}
 \le \min(M_0,M_1)^{-1/2},
\tag{9}
\]
exponential if the primes are exponential. Nonetheless (8) holds. There is no exceptional set of colliding center pairs hidden in (9); the nonzero tiny signed terms do add coherently. The positive weight is exactly flat, stronger than small-pressure comparability.

One may let each tape use a product of independent prime factors and take the phase (4) product over them; choose each prime >N+3 and all a_i distinct at each coordinate. Then local translations in disjoint anti coordinates have EXACT multiplicative factorization of scalar phase increments, and true local weighted averages of pair products contract by 0 or the corresponding M_l^-1/2 when the local center labels differ (same-i different-c is linear exact cancellation, not a nonlinear mixed UNI rectangle). All weights constant. The same coherent anomaly (8) survives. This adds an exact abstract separated-block cancellation mechanism, though not the actual hyperbolically localized root translations and not uniform mixed UNI on same-i different-c linear cases.

**Conclusion.** Exact physical two-sided unitarity, complete translation orthogonality, flat rank-one marked Fourier directions, scalar mass normalization, and even exponential uniformly small OFFDIAGONAL scalar center-pair means (with abstract independent block factorization) are insufficient to infer the desired Half. Therefore the actual weighted scalar UNI proof cannot be combined with the marked Gram merely by summing those pairwise estimates. The missing information is an estimate on the actual structured center-synthesis form / restricted frequency Gram in (1), or the genuine four-leg paired holonomy mixing gap. The BGS root/phase geometry may rule this artificial model out; no counterexample to the literal fixed BGS problem is offered.
