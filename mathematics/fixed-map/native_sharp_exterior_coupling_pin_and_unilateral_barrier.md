# The exact price of a blind physical coupling interval

**Physical claim.** Let \(U=e^{iN10^{-80}A_N}M_N\) be the actual native map, \(S(h)=e^{ihA_N/N}U\), and let \(V(h)=\sum_m w(m/N)|N^{-1}\operatorname{Tr}S(h)^m|^2\) be the complete, unchanged canonical observable. Fix **any** scaled exclusion radius \(R>0\), and choose \(B\ge (7/4)\sup_N(\lambda_{\max}(A_N)-\lambda_{\min}(A_N))\), finite since the ordinary symbol has fixed finite Weyl support. Then:

* There exist two **fixed** absolutely continuous, nonnegative probability laws on \(\{|h|\ge R\}\) and fixed masses \(m_+-m_-=1\), \(m_\pm>0\), such that \(V(0)=m_+P_+V-m_-P_-V\) **exactly at each native dimension**. For every \(\eta>0\) the laws can be chosen with \(m_++m_-<\cosh(BR)+\eta\).
* For every \(s>0,\eta>0\), two such positive laws depending on \(N\) may be supported **entirely** in \(R\le |h|\le C_{B,R,s,\eta}\log N\), have \(m_+-m_-=1\), total amplification \(\le\cosh(BR)+\eta\), and reproduce \(V(0)\) with absolute error \(O(N^{-s})\) for all sufficiently large \(N\). Both masses stay bounded away from zero. The literal strength displacement is \(h/N^2\): there are no observations in \(|\Delta\tau|<R/N^2\). In particular if the two displayed remote positive means tend to \(8/3\), then so does the literal pin, with no count UI or rate assumption. No such benchmark convergence is proved here.
* \(\cosh(BR)\) is the exact universal total-variation price for reproducing the entire frequency interval \([-B,B]\) from outside the hole; absolutely continuous laws have this infimum but do not attain it. It is an ambient minimax bound, **not** a lower bound for estimators using additional native information. With a one-sided hole, even uniformly bounded amplification for approximate band reproduction is impossible. No assertion forbids unilateral estimates specific to the actual curve.

The companion positive physical windows reconstruct the pin without requiring an atom there, but do not exclude an arbitrary prescribed central neighborhood. We use both physical shores of that neighborhood. No change of eigenbasis, mark, or independent clocks is introduced.

## Exact optimal exterior sample measure

Use the Fourier convention \(\widehat\mu(\omega)=\int e^{i\omega h}\,d\mu(h)\). For \(B,R>0\) put \(u=BR\), \(x_j=\sqrt{R^2+(j\pi/B)^2}\), and let \(E_x=(\delta_x+\delta_{-x})/2\). Define the real signed finite measure
\[
 \mu_{B,R}=a_0 E_R+\sum_{j\ge1}a_j E_{x_j},\qquad
 a_0=\frac{\sinh u}{u},\qquad
 a_j=\frac{2(-1)^j u\sinh u}{u^2+\pi^2j^2}.                       \tag{1}
\]
Then \(\widehat\mu_{B,R}=1\) on \([-B,B]\) and \(\|\mu_{B,R}\|_{\rm TV}=\cosh(BR)\).

Here are details avoiding a critical-Nyquist interpolation assumption. On \([-B,B]\) the even function \(\cosh(Rt)\) has an absolutely convergent cosine series
\[
 \cosh(Rt)=a_0+\sum_{j\ge1} a_j\cos(j\pi t/B).
\]
The coefficients follow by integration; uniform convergence includes the endpoints. At \(t=0\) the sum of coefficients equals one, and at \(t=B\) the alternating values give the sum of their absolute values \(\cosh u\).

For \(v\ge0\), write \(K_v^{\pm}(z)=\cos(v\sqrt{z^2\mp R^2})\), defined by its entire power series. It is the Fourier transform in \(z\) of a real symmetric finite signed measure supported on \([-v,v]\); for the **minus within the radical** (superscript \(+\)) this measure is positive. Indeed the scalar ODE with initial data \((1,0)\) gives
\[
 K_v^{\pm}(z)=\cos(vz)\ \pm R^2\int_0^v \frac{\sin((v-t)z)}{z}K_t^{\pm}(z)\,dt .              \tag{2}
\]
The first term represents \(E_v\), and \(\sin(sz)/z\) represents half Lebesgue measure on \([-s,s]\), of mass \(s\). The \(j\)th Picard term is supported on \([-v,v]\) and has total variation at most \((Rv)^{2j}/(2j)!\) by induction and time integration; for plus the terms are positive. Thus the representation converges in variation, with compact support and entire transform, and agrees with (2) by uniqueness. This step works equally at \(v=0\).

For \(v=|\omega|\le B\) use the signed representation for \(K_v^-(z)=\cos(v\sqrt{z^2+R^2})\). Integrate the cosine series against this symmetric compact measure. Its transform at \(iR\) equals one, and at \(j\pi/B\) equals \(\cos(\omega x_j)\). This proves the claimed reproducer simultaneously at every frequency, including both endpoints. All terms are absolutely admissible; no spectral gap or coefficient-norm bound on an input polynomial was used.

Conversely \(F_*(h)=\cos(B\sqrt{h^2-R^2})/\cosh(BR)\) is, by the positive version of (2), a Fourier transform of a **probability measure** on \([-B,B]\). In fact the measure has total mass one since \(F_*(0)=1\). On \(|h|\ge R\) its modulus is at most \(1/\cosh(BR)\), with equality only at \(\pm x_j\). For any finite signed (even complex) measure \(\nu\) carried by this exterior and with \(\sup_{|\omega|\le B}|\widehat\nu(\omega)-1|\le\epsilon<1\), Fubini with that probability gives
\[
           \|\nu\|_{\rm TV}\ge(1-\epsilon)\cosh(BR).                   \tag{3}
\]
This is a finite-measure, stable lower bound, even though a uniform finite-exponential approximation to \(F_*\) on the whole real axis is not assumed. Equality in the exact problem forces the variation to be supported on the countable set of extrema, so no absolutely continuous measure attains the exact optimum when \(R>0\). In particular forbidding a growing hole has an exponential universal noise cost. Only the complete-band statement has this lower bound.

## Two positive remote laws, outer truncation, and physical normalization

Average (1) at radii \(R'\) uniformly in \([R,R+d]\), \(d>0\). Each map \(R'\mapsto\pm\sqrt{R'^2+(j\pi/B)^2}\) is strictly monotone with nonzero derivative there, so the resulting measure \(\nu\) is absolutely continuous, including for \(j=0\). The series of variation bounds is integrable. Its Fourier multiplier is still identically one on the band, its mass is one, and
\[
  \cosh(BR)\le\|\nu\|_{\rm TV}\le\cosh(B(R+d)).
\]
Its positive and negative Jordan parts both have nonzero mass because the lower bound is strictly greater than one. Normalize each part to get two probability laws. Taking \(d\) small gives the first assertion. This measures a real observable with positive laws, but the reconstruction is signed.

For compact observation, select constants \(d,r>0\) small enough that \(\cosh((B+r)(R+d))<\cosh(BR)+\eta/2\), and apply the preceding construction with band \(B+r\). Multiply that measure by \(g_l(h)=\operatorname{sinc}^{l}(rh/l)\), for a positive even integer \(l\). This takes values in \([0,1]\), tends pointwise to one as \(l\to\infty\), and is the characteristic function of a probability supported on \([-r,r]\) (the sum of \(l\) independent uniform variables on \([-r/l,r/l]\)). Thus the new multiplier is still exactly one on \([-B,B]\) and its variation does not increase. In particular its signed mass is exactly one. Outside \(|h|\le H=2l/r\), \(g_l\le2^{-l}\). Discard that tail and divide the signed measure by its new signed mass, which equals \(1+O(2^{-l})\) and is positive for large \(l\). The resulting absolutely continuous measure has a multiplier within \(O(2^{-l})\) of one throughout the band, total mass one and amplification at most \(\cosh(BR)+\eta\). By (3) both Jordan masses are bounded below independently of large \(l\).

The last multiplier estimate alone would not control the sum of absolute word coefficients. Instead use the untruncated tapered measure, which reproduces each finite exponential polynomial in the band **exactly**, and bound the discarded integral and normalization by \(C2^{-l}\sup_{h\in\mathbb R}|V(h)|\). For real \(h\) every one-step operator is unitary, so \(\sup |V(h)|\le\sum_m w(m/N)=O(N)\). In the actual generator eigenbasis the finite two-word frequencies of \(V(h)\) are \((m/N)D\), where \(D\) is the difference of two length-\(m\) average generator eigenvalues; hence \(|(m/N)D|\le (7/4)\Delta_A\le B\). Taking \(l\) the next even integer above \((s+2)\log_2N\) gives the advertised absolute error, independent of microscopic counts, resonance or simplicity. The construction also works for the smaller band \(B>(7/4)d_c\) from the physical pressure cutoff companion: apply exact reconstruction to its filtered polynomial \(F\), which is globally \(O(N)\) and differs from \(V\) by \(O(N^{-c})\) on the entire truncated observation interval and at zero. In that case the error is \(O(N^{-s}+N^{-c})\), not an arbitrary power unless the cutoff estimate supplies it. We do not use that smaller band for the fixed untruncated identity about \(V\).

## No uniformly stable unilateral substitute

There is no sequence of finite signed or complex measures supported on \([R,\infty)\), of bounded total variation, whose Fourier transforms converge to one even just in the distributional sense on any fixed nonempty open frequency interval. Otherwise a vague-* subsequence in the dual of \(C_0(\mathbb R)\) tends to a finite measure with the same support. Pairing against a smooth compact frequency test passes to the limit because its inverse transform is in \(C_0\). The limiting transform, continuous on the real axis, is therefore one on the interval. Its extension to the upper half-plane is analytic and bounded, continuous to that boundary segment. Subtract one and apply Schwarz reflection across the zero segment, then the identity theorem. The transform is one on the whole line, so uniqueness forces the measure to be \(\delta_0\), contradicting its support. The lower half-line case follows by reflection. Escape of mass to infinity is allowed in this argument; tightness beyond the variation bound was not assumed.

**Attribution and boundary.** Extrapolation constants of Chebyshev/Remez type are classical; for the sharp periodic version compare [Tikhonov and Yuditskii, *Sharp Remez inequality*](https://arxiv.org/abs/1809.09726), where the periodic Chebyshev scale is consistent with the hyperbolic cost under band rescaling. No priority claim is made for the classical extremal function or Fourier-series mechanism, and no theorem from that reference is needed for (1)–(3). The point here is an explicit two-law construction excluding an arbitrarily prescribed central **physical** interval, its exact full-band price, arbitrary-power absolute error for compact coupling observations on this literal finite model, and the contrast with one-sided windows. Neither true mean, native Sine convergence, nor the signed canonical remainder is evaluated.
