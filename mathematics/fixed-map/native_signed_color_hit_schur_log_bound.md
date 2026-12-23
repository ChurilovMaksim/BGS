# Entire signed color hit sector through the Schur logarithm

**Claim:** `BGS-TRACE-1123`.

**Scope.** This statement concerns actual unmodified \(U_N=e^{iN\tau A_N}M_N\) (and algebraically any unitary), with \(N=41^n\) and the standard canonical nonnegative window \(\omega(s)=16(1-4|s-3/2|)_+^2\). It concerns aligned, equal or prescribed-relative **maximal isotropic basis colors**, not common Weyl-deck words in the physical far sieve. It does not bound the residual without color hits or settle any \(q_{jT}\) or \(V_N\).

## 1. Exact hard deletion, all roots, and analytic branch

On the \(N^2\)-dimensional Hilbert space of matrices with HS scalar product, let \(\mathcal V=\operatorname{Ad}(U_N)\), namely \(X\mapsto U_N XU_N^*\). In the maximal isotropic comb of rank-\(P\) colors \(P_\chi\) (\(P=N/41^{2\lfloor n/2\rfloor}\in\{1,41\}\)), let \(\Pi X=\sum_\chi P_\chi X P_\chi\) and \(Q=I-\Pi\). The rank of \(\Pi\) is \(r=\sum_\chi \mathrm{rank}(P_\chi)^2=P N\). For fixed relative matching \(\chi'\!=\sigma(\chi)\) with any permutation \(\sigma\), one may instead project onto \(\bigoplus_\chi P_\chi \mathcal B(\mathbb C^N)P_{\sigma(\chi)}\), with the same rank \(r\); the bound works for every orthogonal projection \(\Pi\).

Use ordinary (not normalized) trace on the indicated matrix Hilbert space. In any orthonormal vector basis refining the comb blocks, the trace of \((Q\mathcal V Q)^m\) restricted to \(\mathrm{ran}\,Q\) sums exactly the doubled pair trajectories whose two aligned labels never have the designated color match, including the cyclic seam. Therefore
\[
 d_m=\operatorname{Tr}_{HS} \mathcal V^m-\operatorname{Tr}_{Q}(Q\mathcal VQ)^m
\]
is the complete signed sum of trajectories with at least one such hit, each pair included exactly once. This follows by the diagonal factor \(Q\) at every cyclic intermediate slot, not by a positivity assumption or by summing single marks. As usual \(\operatorname{Tr}_{HS}\mathcal V^m=|\operatorname{Tr}U_N^m|^2\).

For \(|z|<1\), put \(G(z)=\Pi(I-z\mathcal V)^{-1}\Pi\) as an operator on \(\mathrm{ran}\,\Pi\). The \(Q\)-block \(I_Q-z Q\mathcal VQ\) is invertible by its norm contraction. The Schur complement and the upper block of the inverse give exactly
\[
 \det G(z)=\frac{\det_Q(I_Q-zQ\mathcal VQ)}{\det_{HS}(I-z\mathcal V)}.
\]
Let \(R(z)=(I-z\mathcal V)^{-1}\). Unitarity gives \(2\Re R-I=(1-|z|^2)R^*R\), hence \(\Re G>I_\Pi/2\). Use the principal matrix logarithm of this right-half-plane matrix and \(L(z)=\operatorname{Tr}_\Pi\log G(z)\). It is holomorphic with \(L(0)=0\), so the Schur identity implies
\[
 L(z)=\sum_{m\ge1}\frac{z^m}{m}d_m,\qquad
 |\Im L(z)|\le \frac{\pi r}{2}.
\]
The bound follows by summing principal arguments of the eigenvalues of \(G(z)\) with algebraic multiplicity, each in \((-\pi/2,\pi/2)\). It does not replace the analytic trace logarithm by a discontinuous single principal branch of the scalar determinant.

## 2. Canonical timed bound and exact constants

Write \(f(s)=s\omega(s)\), \(a_m=m\omega(m/N)=N f(m/N)\), and \(A_N(\theta)=\sum_{m\ge1}a_m e^{-im\theta}\). Fourier extraction of \(\Im L(\rho e^{i\theta})\) for \(0<\rho<1\) gives
\[
 \sum_m \rho^m\omega(m/N)\,d_m
 =2i\int_{-\pi}^{\pi}\Im L(\rho e^{i\theta}) A_N(\theta)\,\frac{d\theta}{2\pi}.
\]
There are only finitely many summands for fixed N, so one may take \(\rho\uparrow1\) on the left and retain the same right upper bound, with no boundary claim. This computes the true original clock weight.

For an elementary \(L^1\) bound, the continuous piecewise \(C^2\) function \(f\) has \(\mathrm{TV}(f')<\infty\), and \(\sum_m|\Delta^2 a_m|\le \mathrm{TV}(f')\) by integrating \(|f'(x)-f'(x-1/N)|\). Thus \(|A_N(\theta)|\le\min(CN^2,C'|1-e^{i\theta}|^{-2})\), whence \(\|A_N\|_{L^1(d\theta/2\pi)}=O(N)\). The sharper concrete bound below is also elementary.

Set \(h(u)=16(1-4|u|)_+^2\), \(a=1/4\). Its real Fourier transform, in the convention \(\widehat h(\xi)=\int h(u)e^{-i\xi u}\,du\), is
\[
 \widehat h(\xi)=\frac{64}{a\xi^2}\left(1-\frac{\sin(a\xi)}{a\xi}\right).
\]
It is nonnegative, equals \(8/3\) at zero, and is decreasing for positive \(\xi\). The sign follows by writing its positive argument dependence as \((t-\sin t)/t^3\); the numerator of its derivative is \(-2t-t\cos t+3\sin t\le0\). Indeed for \(0\le t\le3<\pi\) the opposite expression has derivative \(2\sin(t/2)(2\sin(t/2)-t\cos(t/2))\ge0\), and for \(t\ge3\) use \(t(2+\cos t)\ge3\ge3\sin t\). Fourier inversion at zero gives \(\int \widehat h=2\pi h(0)=32\pi\), and monotonicity gives \(\int|\widehat h'|=2\widehat h(0)=16/3\). Thus \(f(s)=s h(s-3/2)\) has
\[
 \frac1{2\pi}\int_{\mathbb R}|\widehat f(\xi)|\,d\xi
 \le 24+\frac{8}{3\pi}.
\]
Since \(\widehat f(\xi)=O((1+|\xi|)^{-2})\), periodized Fourier inversion (or Poisson summation with absolutely convergent periodization) states \(A_N(\theta)=N^2\sum_{\ell\in\mathbb Z}\widehat f(N(\theta+2\pi\ell))\), up to a harmless reflection of Fourier convention. Integrate and use the triangle inequality to obtain
\[
 \|A_N\|_{L^1(d\theta/2\pi)}\le N\left(24+\frac{8}{3\pi}\right).
\]
Combining, for the complete signed hit contribution,
\[
 \boxed{\quad \left|\frac1{N^2}\sum_m\omega(m/N)d_m\right|
 \le \left(24\pi+\frac83\right)\frac rN .\quad}
\]
In particular this is \(O(1)\) for every n of the actual map, even though per-clock rank and telescoping would give the much larger \(O(N)\) across the entire window. The same result with \(C_\omega r/N\) holds for continuous compact piecewise \(C^2\) weights away from zero (and a finite signed linear combination of such windows).

## 3. Why the actual positive short-time first-mark input is not a small perturbation at this scale

For the unshifted equal-color projection, put \(D_m=\operatorname{Tr}_\Pi(\Pi\mathcal V^m\Pi)=\sum_\chi|\operatorname{Tr}(P_\chi U_N^m)|^2\ge0\). The coefficient of the *linear* term \(\operatorname{Tr}(G-I)\) in \(L=\operatorname{Tr}(G-I)+\operatorname{Tr}(\log G-(G-I))\) is \(D_m\), but the trace difference \(d_m\) carries the factor m. Therefore the all-start first-mark canonical term is \(N^{-2}\sum_m m\omega(m/N)D_m\), not \(N^{-2}\sum_m\omega(m/N)D_m\). The known positive triangular/Abel bound at maximal depth, \(N^{-2}\sum_m e^{-a m/N}D_m=O(1/\log N)\), does not control this m-weighted sum by \(o(1)\).

In fact Cauchy on the \(k=N/P\) equal colors gives \(D_m\ge |\operatorname{Tr}U_N^m|^2/k\); hence
\[
 \frac1{N^2}\sum_m m\omega(m/N)D_m
 \;\ge\; \frac54 P\,V_N,
 \qquad V_N=\sum_m \omega(m/N)|\operatorname{tr}_N U_N^m|^2 .
\]
Thus a claimed small linear term would already settle the *stronger, different* assertion \(V_N=o(1)\). A canonical limit of \(8/3\) is consistent only with a non-small linear term. One cannot infer an \(o(1)\) complete hit sector by treating the nonlinear logarithm as a small correction. The determinant bound above uses full signed resummation and needs neither cancellation inside \(D_m\) nor nonlinear coefficient control in absolute value.

One exact sufficient input for strengthening this bound: with any fixed radial scale \(0<c<\infty\), \(\rho_N=e^{-c/N}\), if \(r^{-1}\Im L(\rho_N e^{ix/N})\to0\) for a.e. fixed \(x\), then the complete timed hit contribution is \(o(1)\) when \(r=O(N)\). Indeed the compensated weights \(a_m\rho_N^{-m}\) obey the elementary bound from §2 with \(f(s)=s\omega(s)e^{cs}\), which makes the rescaled angular integrand dominated by \(C(1+x^2)^{-1}\), uniformly. This condition is a microscopic matrix phase statement; log-window block flatness and short \(D_m\) alone give no control of it at present.


## 4. All-orders signed soft deletion is harmless up to rates \(o(\log N/N)\)

This uses the actual unshifted maximal colors and the audited [positive short echo bound](native_same_color_poisson_square_suppression.md). It is not a hard deletion theorem or a modified-to-literal inference. For \(0\le\varepsilon\le1\) set \(\mathcal V_\varepsilon=(I-\varepsilon\Pi)\mathcal V\), a contraction, and \(d_m(\varepsilon)=\operatorname{Tr}\mathcal V^m-\operatorname{Tr}\mathcal V_\varepsilon^m\). Thus every aligned matched visit is attenuated by \(1-\varepsilon\) in the exact coherent trace, with all crossings retained. When \(\varepsilon=1\) the trace equals the hard-compression trace (the other block has zero rows). The finite-rank determinant identity is
\[
 \frac{\det(I-z\mathcal V_\varepsilon)}{\det(I-z\mathcal V)}
       =\det_\Pi[I+\varepsilon(G(z)-I)].
\]
To see this multiply on the right by \((I-z\mathcal V)^{-1}\), which gives \(I+\varepsilon\Pi[(I-z\mathcal V)^{-1}-I]\); its \(Q\)-quotient is identity and its upper diagonal block is the displayed matrix. Rewrite \(L_\varepsilon(z)=\operatorname{Tr}_\Pi\log[I+\varepsilon(G-I)]=\sum_{m\ge1}d_m(\varepsilon)z^m/m\). The segment \(I+t\varepsilon(G-I)\), \(0\le t\le1\), has real part at least \(I/2\), so its inverse norm is at most 2. Integrating the log derivative (or the principal scalar logarithm through holomorphic functional calculus) yields \(|L_\varepsilon|\le2\varepsilon\|G-I\|_1\) with ordinary trace norm. The argument bound also remains \(|\Im L_\varepsilon|\le\pi r/2\).

Let \(\mu(d\lambda)=\operatorname{Tr}(\Pi E_{\mathcal V}(d\lambda)\Pi)\), a positive scalar measure of total mass r. The audited estimate \(D_j=1+O(rN^{-\gamma})\), \(1\le |j|<H\) and \(H\asymp\log N\), is its short Fourier control. Use a degree-\(H-1\) Fejér positive kernel, at least \(cH\) on an arc of radius \(c'/H\), centered at any angular point. Its \(\mu\) integral is at most \(r+CH(1+rN^{-\gamma})=O(r)\) using \(r\ge N\). Cover arbitrary arcs by such intervals. This proves uniformly \(\mu(I)\le C r(|I|+H^{-1})\).

Fix \(c>0\), \(\rho_N=e^{-c/N}\). Compression of the spectral measure gives
\[
 \|G(\rho_N e^{i\theta})-I\|_1
 \le r+\int|1-\rho_N e^{i(\theta+\lambda)}|^{-1}\,d\mu(\lambda)
 \le C_c r\big(N/H+\log(2H)\big)
\]
uniformly in \(\theta\). The first inequality integrates the trace norm of a scalar times a positive matrix-valued measure. The central arc of radius \(1/H\) costs \(C N\) times its mass \(O(r/H)\); on each successive dyadic shell radius \(s\ge1/H\), the integrand is \(O(1/s)\) and mass \(O(rs)\), for a total of \(O(r\log(2H))\). Fourier extraction at \(\rho_N\) uses the compensated weights \(a_m\rho_N^{-m}\), whose circle \(L^1\) norm is \(O_c(N)\) by the same elementary second-difference argument on \(f(s)e^{cs}\). Consequently the complete actual timed difference obeys
\[
 \left|N^{-2}\sum_m\omega(m/N)d_m(\varepsilon)\right|
 \le C_c(r/N)\min\{1,\ \varepsilon(N/H+\log(2H))\}.
\]
In particular it is \(o(1)\) uniformly when \(\varepsilon=o(H/N)\) at maximal isotropic depth, including \(O(1/\log N)\) for \(\varepsilon=O(1/N)\). This controls the full nonlinear soft attenuation, not just its derivative or diagonal trajectories. For \(\varepsilon=1\) it gives only the uniform hard \(O(1)\) conclusion, and for either rate it does not estimate the all-unmatched native complement or the true unmarked Pell trace.

This proof works for arbitrary \(\Pi\) of rank \(O(N)\) satisfying the same positive compressed trace spectral window bound, but no such short estimate was assumed here for arbitrary relative color permutations; the native short input used in this section is the unshifted equal-color one.



For a fixed relative permutation of the colors, the short compressed trace of the corresponding projection is the shifted color-trace inner product, of absolute value at most \(D_j\) by Cauchy. Its compressed spectral measure is still positive, because the relative matching defines an orthogonal projection (not necessarily a positive quantum channel). Thus the same arc bound and soft Schur estimate hold uniformly for any one fixed permutation per dimension. Time-changing relative matchings are not covered by this determinant identity; compare the signed insertion estimates in [TRACE-1122](native_signed_and_monitored_color_collision_diagrams.md).

## 5. Sharp order barrier from a perfectly short-flat finite-field comparison (not the native map)

The hard \(O(1)\) order cannot be improved to \(o(1)\) from the exact short *equal-color compression* conclusions of Sections 1 and 4 and even perfect block flatness alone. This is an explicit algebraic comparison without spectral rounding. It does not preserve the literal analytic kick or the full native mixed-Weyl inequalities for unmarked microscopic data.

Use the even n subsequence \(N=41^n\); actual maximal comb colors then have rank one. Identify their orthonormal basis with the computational vectors on the finite field \(F=\mathbb F_N\); this is only an identification of the existing color coordinates, not of the native \(\mathbb Z/N\) Weyl calculus. Let \(E=\mathbb F_{N^2}\) and use its two-dimensional \(F\)-vector space as a symplectic plane (choose an \(F\)-basis and standard determinant form). Multiplication by \(\lambda\in E^*\) has \(F\)-determinant \(\lambda^{N+1}\) (product of its Frobenius conjugates). The norm-one group is cyclic of order \(N+1\) by cyclicity of \(E^*\). Choose \(\lambda\) generating its index-two subgroup of order \(\ell=(N+1)/2\), which is odd since \(N\equiv1\bmod 4\). Let \(S_*\) denote multiplication by \(\lambda\). If a power preserves any fixed one-dimensional \(F\)-line, then \(\lambda^jv=av\) for some nonzero \(v\in E\) and \(a\in F^*\), hence \(\lambda^j=a\in F^*\); norm one forces \(a=\pm1\), and \(-1\) is excluded by odd order. Thus nonidentity powers preserve no \(F\)-line.

For clarity the associated exact unitary exists without a classification theorem. Define field Weyls using the nontrivial additive character \(\chi(x)=e^{2\pi i\operatorname{Tr}_{F/\mathbb F_{41}}(x)/41}\), the shifts in \(F\) and multiplication by \(\chi(bx)\), and the half-Weyl multiplier formed using \(2^{-1}\in F\). Coordinate shears are implemented by multiplication by \(\chi(c x^2/2)\) (or its Fourier conjugate), determinant-one diagonal scalings by permutation \(x\mapsto a x\), and the standard symplectic quarter turn by the normalized field Fourier matrix \(N^{-1/2}\chi(xy)\) with the matching orientation. Each implements exact Weyl covariance by direct substitution, not just covariance of its support. Elimination of the off-diagonal entry in a \(2\times2\) symplectic matrix yields the usual shear–Fourier–scaling–shear factorization whenever it does not preserve the modulation line: equivalently, any matrix with nonzero upper-right entry can be written as a product of two lower shears, one scaling and one quarter turn. Hence its implementer is flat \(N^{-1/2}\) on every computational matrix entry. Any implementers of a given linear action differ only by a scalar, since operators commuting with every shift and modulation are scalar (first commute with all diagonal characters, then all shifts). It follows that for an implementer \(U_*\) of \(S_*\), every power \(U_*^j\) with \(0<|j|<\ell\) is exactly flat, and its doubled action is the exact permutation of field Weyl labels \(v\mapsto S_*^jv\).

The equal-color projection \(\Pi\) is exactly the projection onto the span of Weyls on the modulation line \(L\) of this field plane. Thus for every \(0<|j|<\ell\), \(\Pi\operatorname{Ad}(U_*)^j\Pi\) is the rank-one projector onto the identity: the two lines \(L,S_*^jL\) intersect only at zero. In particular \(D_j=1\) exactly, and all short equal-color compressed echo estimates hold with vanishing error. If desired leave the actual bare metaplectic \(M_N\) as right factor and set \(K_*=U_*M_N^*\). The same one-step block flatness still holds for \(K_*\) because \(M_N\) exactly permutes actual colors. This factorization makes no claim that \(K_*=e^{iN\tau A_N}\).

Every nonzero field Weyl orbit has length \(\ell\), since a nontrivial multiplier in a field fixes no nonzero vector. Each such orbit meets \(L\) in at most one nonzero vector by the no-line-return property. Exactly \(N-1\) orbits are therefore touched by \(\Pi\). The identity orbit is also touched. Deleting a vertex from a cyclic permutation makes that cycle an open nilpotent path, whose positive power traces are all zero. As a result the hard signed difference for this comparison is exactly
\[
 d_m^{*}=1+(N-1)\ell\,\mathbf 1_{\ell\mid m}
       =1+\tfrac12(N^2-1)\,\mathbf 1_{\ell\mid m}.
\]
For large N the literal canonical window contains just \(m=3\ell\) among multiples of \(\ell\), with \(m/N\to3/2\). The background 1 contributes \(O(1/N)\). Hence the timed hard correction in this comparison tends to \(8\), whereas its full short compression is exactly the identity projection on all nonzero clocks below \(\ell\). This exhibits non-vanishing genuinely high-order hard suppression under strictly stronger short equal-color inputs than those used in §4. It does not assert anything about the degree or sign of the physical native hard contribution, nor does it test the stronger native analytic multicolor hypotheses that were not used in §4.


The same comparison actually gives the exact soft profile. A touched length-\(\ell\) cycle is multiplied by \(1-\varepsilon\) once per revolution, and the touched identity loop is multiplied at every step. Thus
\[
 d_m^{*}(\varepsilon)=1-(1-\varepsilon)^m+
 (N-1)\ell\, [1-(1-\varepsilon)^{m/\ell}]\mathbf1_{\ell\mid m}.
\]
For every fixed \(0\le\varepsilon\le1\) its timed limit is \(8[1-(1-\varepsilon)^3]\). In particular all \(\varepsilon_N\to0\) soft comparisons tend to zero in this example, while the hard endpoint stays at 8. This is an exact finite cyclic transport distinction, not a perturbation or a loss of coherence.
