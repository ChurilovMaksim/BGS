# Actual bare-action low-mode compression and exponential instability between integer Chern levels

**Registry:** BGS-TRACE-1894. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Current TRACE-1894; actual fixed model, no comparison rephasing.** Same \(\tau=10^{-80}\), \(N=41^n\), positive compact band \(m\asymp N\), structural labels \(G_m\), actual W6 phases and dimension-independent winding-corrected action \(S_m(x)\in\mathbb R/\mathbb Z\). Let \(P=P_L(-\phi/2)>0\) be the actual half-pressure, \(Z=\sum_{x\ {\rm primitive}}|\beta_{N,m}(x)|\asymp e^{Pm}\), \(\nu^p=|\beta|/Z\) on true primitive roots, and
\[
 A_{N,m}\text{ as in TRACE625 (W6)},\quad
 \delta_N(x)=\Im A_{N,m}(x),\quad
 \beta_{N,m}(x)=c_{N,m}|\beta_{N,m}(x)|e(NS_m(x))e^{i\delta_N(x)}.
\]
Write \(e(t)=e^{2\pi i t}\), \(\mathcal R=\{[x]\ne[y],\,M_m(x,y)<\lceil C_D\log(2m)\rceil\}\) for the actual dense distinct-primitive residual of TRACE1888, where \(M_m\) permits every independent rerooting. Choose sufficiently large fixed \(C_D\).

We study the **unscaled** common action, not the action reduced after multiplication by the physical dimension. Define the complex relative-action measure on the circle
\[
 \rho_V(dt)=\sum_{x,y\ {\rm primitive}}\nu^p(x)\nu^p(y)
         V(x,y)e^{i(\delta_N(y)-\delta_N(x))}
                   \delta_{S_m(y)-S_m(x)}(dt)
\]
for a mask \(0\le V\le1\), and \(\rho=\rho_1\) for the unrestricted primitive product. Its Fourier convention is \(\widehat\rho(k)=\int e(-kt)d\rho(t)\). For \(V\) the indicator of distinctness, or of \(\mathcal R\), define the **bare-relative-action fractional interpolation**, using the half-open lift \(t\in[0,1)\),
\[
             F_V(z)=Z^2\int_{[0,1)} e(zt)\,d\rho_V(t),\qquad z\in\mathbb C.    \tag{1}
\]
This is an entire scalar function of a charge variable with the **actual base-\(N\) monodromy coefficients frozen**. Its value at \(z=N\) is the corresponding actual physical signed sector subtotal. At nonintegers the scalar lift is a declared choice; it is **not** a trace of a quantization of noninteger dimension. No holomorphic continuation of the real-\(h\) Gaussian contour is assumed.

## Results

1. **Fixed low-mode compression of the bare action.** There is an integer \(K_0\ge1\) fixed independently of \(N,m\), and \(c>0\), such that for every \(|k|\ge K_0\)
\[
 \left|\mathbb E_{\nu^p} \chi(x)e(k S_m(x))e^{i\delta_N(x)}\right|
   +\left|\mathbb E_{\nu^p} \chi(x)e(k S_m(x))\right|
                   \le C |k|\,e^{-cm}\qquad(\chi\in\widehat G_m).          \tag{2}
\]
The sharper bound is \(C|k|\exp[-Pm+C m/|k|]\). This uses the exact native **auxiliary dimension \(|k|\)**, not merely dimension \(|k|N\). The estimate does not assert smallness of the finitely many low bare-action modes. Define
\[
 T(t)=\sum_{|k|<K_0}\widehat\rho(k)e(kt).
\]
Then \(\rho\) has exponentially small arc discrepancy from the (possibly complex) fixed-degree measure \(T(t)dt\); similarly for the positive principal relative-action measure (omit both \(\delta_N\)'s) and for the one-root bare-action measure with their own low polynomials. The unrestricted coefficients satisfy
\[
 \widehat\rho(k)=\left|\mathbb E_{\nu^p} e(-kS_m(x))e^{i\delta_N(x)}\right|^2
                      \ge0,\qquad
                     1-o(1)\le T(0)\le 2K_0-1.                          \tag{3}
\]
The complex polynomial need not be a positive density. The lower bound is for its value at the chosen seam, not at every angle.

2. **Raw fractional-charge behavior on the actual dense residual.** Uniformly for \(z=N+u\), \(|u|\le1\), including complex \(u\), for the two masks \(V=1_{[x]\ne[y]}\) and \(V=1_{\mathcal R}\),
\[
 \frac{F_V(N+u)-F_V(N)}{Z^2}
    =\frac{T(0)}{2\pi i N}\,[e(u)-1]
        +O\!\left(\frac{|u|}{N^2}\right).                                 \tag{4}
\]
The bound holds at arbitrarily small \(|u|\) because it is a difference estimate with a controlled derivative; there is no exponentially small absolute error divided by \(u\). In particular
\[
                 F'_V(N)=\frac{Z^2}{N}\left[T(0)+O(N^{-1})\right].          \tag{5}
\]
For unrestricted distinct-primitive pairs, \(F_V(k)=O(N^2)\) at all positive integers \(k\asymp N\), by exact auxiliary integer-dimension bounds and the same-orbit subtraction. Consequently at any fixed real \(u\in(0,1)\),
\[
            F_V(N+u)
              =\frac{Z^2T(0)}{2\pi i N}(e(u)-1)+O(Z^2/N^2),               \tag{6}
\]
an exponentially large raw value **between adjacent arithmetic levels**. For the dense \(\mathcal R\), (6) also holds, since the base integer value satisfies
\[
 |F_{\mathcal R}(N)|/Z^2\le C N^C e^{-c m}+O(N^{-A})
\]
for any prescribed fixed \(A\) if its long-shadow threshold constant \(C_D=C_D(A)\) is sufficiently large. This is only a relatively small bound, not a polynomial bound on the raw dense integer sum. Formula (4) explains the instability on an exponentially tiny scale: for the unrestricted distinct pairs \(|u|\gg N^3/Z^2\), \(|u|=o(1)\), the fractional change dominates the polynomial bound at the integer.

3. **A precise limitation of complex charge interpolation.** For either mask, any holomorphic extension agreeing with (1) on an open real charge interval must agree identically where defined. By Cauchy's derivative estimate (5), a uniform raw bound \(B_N\) on a complex disk about \(N\) of radius \(\eta_N\) forces
\[
                    \eta_N\le C B_N N/Z^2 .                              \tag{7}
\]
In particular a raw \(O(N^{2-\epsilon})\) disk, if available at all, must have radius \(O(N^{3-\epsilon}e^{-2Pm})\). One cannot interpolate the exact auxiliary integer-level unitary bounds into a raw bounded analytic neighborhood of fixed or algebraically shrinking radius for this actual fractional-action interpolation. The cancellation mechanism is precise: fixed low Fourier modes of the bare action contribute **exactly zero** at physical integer dimensions \(k\ge K_0\), but produce the enormous fractional boundary term above. The unresolved physical pin is precisely the high bare-action mode of the exponentially small normalized remainder. This is an obstruction/identification, not a new bound on that pin, and not a claim that every smooth, artificially chosen interpolation between integer data has the same behavior.

## 1. Exact auxiliary transport at fixed large *bare* harmonics

The spatial Wiener estimate TRACE625 §3–4, (W3)–(W6), constructs the exact real-Planck normalized scalar and complement for every sufficiently small positive real \(h\) (fixed holomorphic **base** strip, not a complex Planck strip). Its (W5) is a real-\(h\) \(O(h)\) bound independent of period. Thus choosing a sufficiently large fixed \(K_{\min}\) that \(h_K=(2\pi K)^{-1}\) is in this range, for every integer \(K\ge K_{\min}\) and all periods \(m\) its factorization is
\[
 b_{K,m}(x)=c_{K,m}\lambda^{-m/2} e(KS_m(x))e^{A_{K,m}(x)},\qquad
 \|A_{K,m}-S_m^{\rm sum}a_0\|_{\mathcal A}\le C(m/K+.22^m),              \tag{8}
\]
with \(a_0\) the same real zero-Planck per-step reference and all \(c_{K,m}\) unit scalars. Here \(S_m^{\rm sum}\) denotes a Birkhoff sum, distinct from the critical action. This universal-in-period bound follows by the sum of the per-step (W5) errors and the exponentially small complement-log (W4), not by extrapolating the long-period \(K\ge N\) specialization of TRACE1227. The exact integer-plane all-character cap, from physical_primitive_diagonal_phase_modulus_joint_20261208.md §1 (2), is \(\sup_\chi|\sum_x b_{K,m}(x)\chi(x)|\le K\) at **every** integer \(K\), including even \(K\) where no identification with the original odd finite midpoint model is needed. It follows from a true \(K\)-dimensional invariant character fiber, not an asymptotic real-\(K\) interpolation.

Compare the bare \(k\)-harmonic at the physical base amplitudes with (8) at auxiliary \(K=|k|\), using conjugation for negative \(k\). The multiplying exponent for the principal version is \(\Re A_{N,m}-A_{K,m}\) or its conjugate variant; for the full frozen subprincipal version it is \(A_{N,m}-A_{K,m}\) or \(A_{N,m}-\overline{A_{K,m}}\). The common real \(S_m^{\rm sum}a_0\) cancels. Their Wiener log norms are at most \(C(m/N+m/K+.22^m)\). The algebra-exponential and character cap therefore bound each raw all-root transform by \(C K\exp(C m/K)\) since \(m/N\) is bounded. Delete imprimitive roots by the uniform \(O(1)\) total absolute repeat mass, absorb this in the bound (which is at least constant), then divide by \(Z\asymp e^{Pm}\). This proves the claimed sharper bound and (2) on taking \(K_0\) sufficiently large that \(C/K_0<P/4\). It is crucial here that the same principal action is valid at **arbitrary integer auxiliary dimensions**; the usual phase theorem applied only at multiples \(kN\) does not by itself prove compression of the bare action distribution.

The pressure variance of the actual first phase jet from TRACE802/1227 gives
\[
 \delta_N=h_N S_m^{\rm sum} b+O(N^{-1}),\qquad
 \|\delta_N-h_Nm\bar b\|_{L^2(\nu^p)}=O(N^{-1/2})
\]
uniformly on the compact band. Hence \(|\mathbb E_{\nu^p}e^{i\delta_N}|=1-o(1)\). Independence of the two positively sampled roots (not their geometric phases) and the relative Fourier sign give the exact nonnegative squares in (3).

## 2. A low-degree polynomial approximation for signed relative action laws

For the positive relative-action probability \(\sigma\) (same \(\nu^p\) but omit \(e^{i(\delta_y-\delta_x)}\)), its high bare-mode coefficients are bounded by \(C k^2 e^{-c m}\) for \(|k|\ge K_0\), by (2). For the complex \(\rho_V\) we have genuine positive domination \(|\rho_V|\le\sigma\). If \(V\) depends only on the rooted displacement \(y-x\), its exact full finite Wiener norm \(A_V\) yields by character expansion and (8) the sharper two-shore bound
\[
 |\widehat\rho_V(k)|\le C A_V k^2\exp[-2Pm+C m/|k|],
                         \quad |k|\ge K_0.                              \tag{9}
\]
Deleting same-geometric pairs from that measure costs an additional \(C m e^{-2Pm}\) at every harmonic, as their total positive pair mass in the normalized primitive law is so bounded by cyclic equality and diagonal pressure. For the unmasked or merely distinct-primitive law (9) is immediately sufficient. For the mask \(V_{\rm fixed}\) that a single rooted displacement has no threshold-\(\lceil C_D\log(2m)\rceil\) zero run, the exact Boolean maximal-length/full-group Wiener proof in TRACE1881 gives \(A_V\le C(m+1)e^{C' m/C_D}\). Increase \(C_D\) so its rate is less than \(P/4\). Thus each of these complex measures (after removing same-geometric pairs where specified) has exponentially small high bare-mode cap \(Ck^2e^{-c' m}\). For a single-root positive bare-action measure the \(k^2\) can be replaced by \(k\).

Upgrade these harmonic bounds to arc discrepancy without assuming positivity of the complex measure or polynomial. Let \(P_V(t)=\sum_{|k|<K_0}\widehat\rho_V(k)e(kt)\). Choose \(J=\lfloor e^{\eta m}\rfloor\) with sufficiently small fixed \(\eta>0\) so \(J^4 e^{-c' m}\to0\) exponentially. Convolve with the normalized squared Fejér (Jackson) kernel \(\mathcal J_J\), degree \(<2J\), tail \(C J(1+J\|t\|)^{-4}\), first absolute moment \(O(J^{-1})\). These elementary properties follow from the finite sine quotient for the Fejér kernel and squared normalization; this is also the precise smoothing used in TRACE802. Its Fourier multipliers at fixed \(k\) differ from one by \(O(|k|/J)\). The positive Fejér kernel of degree \(J-1\) integrated against \(\sigma\) is uniformly bounded because the low modes are finitely many bounded numbers and the high-mode sum costs \(O(J^3e^{-c'm})\). Positivity and its height \(\gg J\) on a collar of size \(c/J\) give \(\sigma(I)\le C/J\) on each arc of length \(1/J\), hence \(\sigma(I')\le C(|I'|+1/J)\) on any arc. For any interval \(I\) the absolute smoothing error against the signed law is at most
\[
 \int \mathcal J_J(s)\,\sigma(I\mathbin{\Delta}(I+s))\,ds
                 \le C\int\mathcal J_J(s)(\|s\|+J^{-1})\,ds
                 \le C/J .
\]
This uses domination by the positive parent measure and applies also when an endpoint has atoms. The sup norm of the smoothed density minus \(P_V\) is at most \(C(J^{-1}+J^3e^{-c'm})\) by its finite Fourier expansion and (9). Thus
\[
 \sup_{I\ {\rm arc}}|\rho_V(I)-\int_I P_V(t)\,dt|\le C e^{-c_2 m}.        \tag{10}
\]
In particular this proves fixed-degree compression in Result 1, with no assumption that the low coefficients are small.

## 3. Dense residual and full analytic interpolation

The positive maximal-shadow bound from TRACE1888 (its Gibbs estimate and \(m^2\) union bound) gives \(O(m^2 e^{-2P L_m})=O(N^{-A})\) positive probability of *any* threshold-length blank, allowing independent rerootings; increasing fixed \(C_D\) makes \(A\) as large as prescribed. Thus the fixed-alignment dense measure differs from the unrestricted one in total variation by \(O(N^{-A}+m e^{-2Pm})\); its same-geometric exclusion costs the indicated exponentially small probability. Its fixed polynomial differs from \(T\) in sup norm and every fixed derivative by \(O(N^{-A})\). The actual all-alignments dense measure \(\rho_{\mathcal R}\) differs from this fixed mask's measure by \(O(N^{-A})\) in total variation. **We do not claim a full Wiener norm for that all-alignments mask.** This positive comparison is used only for fractional-charge main terms and derivatives, of order \(1/N\) in normalized units, not to infer a polynomial raw bound from a relative deletion.

Let \(G_V(z)=F_V(z)/Z^2\). For the distinct mask and the fixed dense mask, integrate the degree-\((K_0-1)\) polynomial approximation (10) against \(e(zt)\) on the half-open \([0,1)\) lift. Ordinary Stieltjes integration by parts shows that arc discrepancy \(D\) controls its integral and the integral of its \(z\)-derivative by \(C(1+|z|)e^{2\pi|\Im z|}D\): both test functions \(e(zt)\) and \(2\pi it\,e(zt)\) have this bound on variation plus endpoint values. Total mass is included in the zero Fourier coefficient, and the half-open convention is maintained. For \(z=N+u,\ |u|\le1\), the error is exponentially small. The all-alignments comparison just made adds \(O(N^{-A})\) to both integral and \(z\)-derivative, since the test functions are uniformly bounded on the same complex region. Thus for either specified final mask, \(G_V\) and its derivative are within \(O(N^{-A}+N e^{-c_2m})\) of the transform of **the same** polynomial \(T\).

For \(|z|\ge N-1>K_0\) that transform has the exact elementary evaluation
\[
       B(z):=\int_0^1 e(zt)T(t)\,dt
           =\frac{e(z)-1}{2\pi i}
                          \sum_{|k|<K_0}\frac{\widehat\rho(k)}{z+k}.
\]
It vanishes at every sufficiently large integer. On \(z=N+u,\ |u|\le1\), its denominator sum is \(T(0)/N+O(N^{-2})\) and the differentiated sum is \(O(N^{-2})\), since the degree is fixed and coefficients bounded. In particular \(B'(N)=T(0)/N+O(N^{-2})\). Subtracting the actual values at \(N\) and integrating the derivative approximation gives an error \(O(|u|N^{-A}+|u|N e^{-c_2m})\) even at arbitrarily tiny complex \(u\). Taking \(A>2\) proves (4)–(5). This does **not** discard an unnormalized small relative error multiplied by an unknown exponentially large value without tracking it: the stated normalized \(O(N^{-2})\) remainder is exactly raw \(O(Z^2/N^2)\).

For unrestricted distinct-primitive \(V\) at integers \(k\asymp N\), the sharper raw (8) bounds the signed product by \(C k^2\exp(Cm/k)=O(N^2)\); subtract the same-orbit term \(O(m)\). In particular \(F_V(N)\) has this cap, and (4) gives (6) since \(Z\) grows exponentially. For the dense residual at the base integer \(N\), (9) for the fixed mask gives \(O(N^C e^{-cm})\) in normalized units; changing to all rerootings costs \(O(N^{-A})\), by the previously specified positive comparison. This yields (6) there too, but not a polynomial raw integer estimate. Differentiated bounds in (5) with \(T(0)\ge1-o(1)\) prove (7) by Cauchy. The all-rerooting correction is never used to claim a polynomial raw result.

### Optional real-\(h\) interpretation (not a complex-\(h\) claim)

The same fractional spike statement also holds if the local monodromy log \(A_{N,m}\) is replaced by its actual real-\(h\) value \(A_{M,m}\), \(M=N+u\) real, \(u\) in a compact subinterval of \((0,1)\), and \(Z,\nu^p,\delta_N\) are the corresponding real-\(h\) absolute weights, normalization, and imaginary log. The real-\(h\) contour/graph W3–W5 define these local real parameters, and the pointwise geometric real-h modulus and first phase jet are precisely the per-step expansions used in TRACE1227 §1 (summing \(O(h^2)\) real-modulus errors and the transverse correction); no integrality enters those local expansions. Their comparability and pressure concentration are uniform for real \(M\asymp N\). All the auxiliary comparisons in (8) still use **integer** auxiliary dimension \(|k|\); the frozen real-h reference \(A_{M,m}\) has the same Wiener bound. The proof of (10)–(6) is unchanged with these parameters, and the low-mode seam coefficient is again bounded below. At integer \(M\) the relative-action expression with its local log is the corresponding actual plane coefficient product. At noninteger \(M\) it is a specified scalar action-lift interpolation of those monodromies, not a prequantum trace on the torus. This optional statement is a real-parameter value estimate only; it does not differentiate the family of local contours in a complex \(M\) domain.

## Interpretation and boundaries

The exact integer-plane fiber construction of the project uses an honest commuting lattice representation whose generators have Weyl commutator \(e(\pm K)\) at level \(K\), hence require integer \(K\). At noninteger \(M\) scalar rephasings cannot repair the nontrivial commutator \(e(\pm M)\), so a continuous real Chern interpolation has no such family of true \(M\)-dimensional invariant character fibers or its unitary norm cap. More basically, the periodic action is defined only modulo one; its relative lift must be chosen away from integer charge. Changing that lift changes (1) between integers, not at them. Thus the exponential growth is a rigorous result for the specified natural \([0,1)\) lift, and a limitation of treating that interpolation as though it inherited the integer fiber estimates. It is not a claim that all artificial interpolating entire functions agreeing on the integers grow in the same way, nor that one may infer a physical noninteger quantization from (1).

The genuine fractional-change effect, fixed-degree bare-action compression, and cancellation of its low polynomial at integer levels use the actual shared action and exact auxiliary operator relation, not the independently rephased libraries. They identify a precise mechanism and an obstruction to analytic charge interpolation past the exponential radius (7). No low-mode approximation proved here has the precision to determine the high-mode residual at \(k=N\) after multiplication by \(Z^2\). In particular neither an \(O(N^{1-\epsilon})\) physical trace estimate nor the pinned \(8/3\) follows. The raw integer dense residual remains open.
