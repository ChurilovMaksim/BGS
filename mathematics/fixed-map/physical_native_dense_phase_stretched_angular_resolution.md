# Stretched-exponential conditional angular resolution for the quantum encounter array

**BGS-TRACE-638**. Independently reviewed analytic source.

12 December 2026. **Independent working proof for audit**, after [physical_native_dense_phase_all_polynomial_harmonics.md](physical_native_dense_phase_all_polynomial_harmonics.md) (G), [physical_native_dense_phase_sharp_information_exponent.md](physical_native_dense_phase_sharp_information_exponent.md) (F), and **bgs_20261212_dense_phase_certified_amplification.md** (E). We use the notation and hypotheses of F; \(g=2G_*-1=1-2d\in(0,1)\). These are geometric sector arguments, not eigenangles.

## 1. Statement

For any fixed \(0<\beta<1/2\) and any \(\epsilon>0\), for all sufficiently large \(m\),
\[
 \sup_{1\le |k|\le \exp(m^\beta)}
     \mathbb E_y B_k(y)
 \le \exp[-m^{g-\beta-\epsilon}],
 \qquad
 B_k(y)=\sum_Z\left|\sum_{x:\mathcal E(x,y)=Z}w(x)\zeta(x)^k\right|.
 \tag{H1}
\]
This is an upper bound; no matching frequency-dependent lower is asserted. For \(K_m\) with \(\log(2+K_m)=m^{o(1)}\), it combines with the reconstruction lower bound (F5) to give the **same sharp logarithmic exponent \(g\)** as (F2), uniformly for all \(1\le |k|\le K_m\). Similarly the typical-target result holds for the whole latter range simultaneously by a union bound.

In particular for **any** \(0<\gamma<g/2\), the conditional law of \(\zeta(x)\) given \((\mathcal E,y)\) has discrepancy from Haar on every arc at most \(\exp[-m^\gamma]\) except on a set of records of probability at most \(\exp[-m^\gamma]\). The same holds for the joint law of \((\zeta(x),\zeta(y))\) given the matrix, with axis-parallel rectangles in the two circles. These statements persist on restriction to distinct primitive orbits. This is not a total variation estimate on the angles, or an unnormalized small bound on any trace.

The proof is quantitative. In (G2) the threshold may depend arbitrarily on the desired Hölder exponent. Here we instead truncate at order \(R\asymp m^\beta\) and obtain a physical \(C^2\) representative of the subprincipal angle's periodic sums to error \(O(m\cdot .172^R)\), of \(C^2\) norm \(O(h R^3)\). The accumulated variation of its homoclinic difference at the needed angular scale is then \(O(R^4/N^2)=o(1)\). The observation cells grow to order \(R\), but the tilted source window in F, and therefore its probability cost, are unchanged.

## 2. A summable perturbation version of the Gaussian projective estimate

Use G §§2–3. Along any real physical segment \(x_j=F^j x\), put \(V_j=K_0(x_j)/\gamma_0(x_j)\). Every contiguous product \(V_{[a,b)}=V_{b-1}\cdots V_a\) satisfies
\[
  \|V_{[a,b)}\|\le C,\qquad
  \|\wedge^2 V_{[a,b)}\|\le C\exp[-\Phi_{[a,b)}(x)] .
 \tag{H2}
\]
Indeed G (G3)–(G5) express the product as a uniformly bounded rank-one operator plus a remainder of the stated exponential norm. The induced operator on the second Hilbert exterior power can be viewed as the restriction of the tensor square to the antisymmetric subspace; the tensor square of the rank-one term vanishes there. The lower bound \(|e_0^*V_{[a,b)}(e_0+w)|\ge c>0\) holds throughout the graph ball by the same argument as (G5), uniformly also for short products.

Now perturb the individual operators to \(\widetilde V_j\), with \(\delta_j=\|\widetilde V_j-V_j\|\) and \(\sum_j\delta_j\le c_0\) sufficiently small. The product difference has norm at most
\[
      C\left(\prod_j(1+C\delta_j)-1\right)
\]
by expanding in the perturbed factors and using the first bound of (H2) on every intervening product. The logarithm of the product on the right is \(O(\sum_j\delta_j)\), so the lower bound on the scalar denominator persists, decreasing \(c\). On exterior squares the single-step changes are \(O(\delta_j)\), and a perturbed step loses at most \(e^{\sup\phi}\le6\) in the second estimate of (H2). The same expansion proves that estimate with an enlarged constant, **without** an \(e^{\epsilon n}\) loss. The one-step graph ball still holds. For any resulting product \(P\) the derivative of \(w\mapsto P(e_0+w)/(e_0^*P(e_0+w))\) is bounded by \(C\|\wedge^2P\|\): its quotient-rule numerator in a unit direction \(v\) is the contraction of \(Pv\wedge P(e_0+w)\) by the unit functional \(e_0^*\). This proves the perturbed projective derivative bound \(C e^{-\Phi_{[a,b)}}\) on every segment. Scaling each kernel by its unperturbed real \(\gamma_0\) does not affect the projective transform.

For \(n+1\) slots as in G §3 take independent complex-base radii
\[
 r_i=c_2\, 2^{-\min(i,n-i)},\qquad 0\le i\le n ,
\]
and complex interpolation radius \(|z|\le c_2/(n+1)\) for
\(\mathcal K(z,X)=K_0(X)+zK^{[1]}(X)+z^2 R_s(X)\).
Here \(s=\sqrt h\) remains fixed and real, with the fields of W (W3). By the strip bounds and \(\sum_{i=0}^n r_i\le4c_2\), the sum of operator perturbations after the bounded \(\gamma_0\) division is at most \(C c_2\). Choose \(c_2\) small once. On these polydisks, the log-scalar history increments \(\Delta_n\) of G §3 obey
\[
 |\Delta_n(z;X)|\le C e^{-T},\qquad
 T=S_n\phi(x),\qquad X_i\text{ near }F^i x.
\]
Use the preceding projective bound over the common \(n-1\) slots, absorbing the bounded omitted edge. As in G, the linear coefficient in \(z\) vanishes by parity. If \(s(n+1)\le c_2/2\), Cauchy in \(z\) yields
\[
 |\Delta_n(s;X)-\Delta_n(0;X)|\le C h(n+1)^2 e^{-T}.
 \tag{H3}
\]
At real slots the zero-parameter term is real. Hence \(d_{n,h}=\operatorname{Im}\Delta_n(s;\cdot)\) has this upper bound, and every first or second slot partial derivative has the same bound multiplied by \(C/r_i\) or \(C/(r_i r_j)\), respectively, by Cauchy in the indicated independent slots. This is the reason for assigning larger radii at the two ends of the history.

## 3. A smooth midpoint and the truncated \(C^2\) bound

For \(0\le j\le n\), instead of the partial sums of \(\widehat\phi\) in G §4 use the smooth functions in the physical eigenbasis
\[
        U_0=0,\qquad
 U_j=\log\left(\pi_2 DF(X_{j-1})\cdots DF(X_0)e_2\right),
\]
where \(e_2=(0,1)\) is the unstable coordinate and \(\pi_2\) projects to it (unrelated to Hermite vectors). All arguments in this paragraph are real. By cone invariance \(U_j-U_{j-1}\in[\log5,\log6]\). At a true segment,
\[
                 |U_j-S_j\phi(X_0)|\le C
 \tag{H4}
\]
uniformly: the propagated unstable slope starting at zero and the invariant unstable slope differ by a geometrically decreasing amount, and the logarithmic dominant-coordinate expansions are uniformly Lipschitz in the slope, as in III (17). Each individual first and second slot partial of \(U_j\) is bounded by a fixed constant. Indeed differentiate the product in the indicated one or two matrices at the true orbit. Each uninterrupted factor has norm \(O(e^{\Phi_{\rm segment}})\) by I §1 and the derivatives of \(DF\) are bounded. The numerator is \(O(e^{S_j\phi})\) and the denominator is comparable by (H4), which proves the assertion including the logarithm's second derivative.

Use the same smooth partition
\[
 a_{n,j}=\psi(U_j-U_n/2)-\psi(U_{j-1}-U_n/2),
 \qquad 1\le j\le n
\]
as in G §4, with fixed transition range \([-1/2,1/2]\). The weights and their individual slot partials through order two are uniformly bounded. On a weight's support, including its derivatives, the true sums of \(\phi\) on either side of slot \(j\) differ from \(T/2\) by at most a constant by (H4). At any **fixed** physical \(y\) only a bounded number of centers \(j\) can be on the support of the shifted terms
\[
 A_{n,j,h}(y)
       =(a_{n,j}d_{n,h})(F^{-j}y,\ldots,F^{n-j}y).
\]
In fact the corresponding signed imbalance
\(S_j^-\phi(y)-S_{n-j}^+\phi(y)\)
lies in a bounded interval and increases by at least \(2\log5\) per unit increase of \(j\).

At an active center the first and second derivatives of the \(i\)-th shifted slot \(X_i=F^{i-j}y\) have norms bounded respectively by
\[
 C e^{T/2}5^{-\min(i,n-i)},\qquad
 C e^T5^{-2\min(i,n-i)} .
\]
This follows from the segment-specific bounds in G §4 and the expansion cost of the missing initial or terminal portion: when \(i\le j\) one subtracts \(S_i\phi(X_0)\ge i\log5\) from the backward half; for \(i\ge j\) subtract at least \((n-i)\log5\) from the forward half. In particular
\[
 \sum_i\|D X_i\|/r_i\le C e^{T/2},\qquad
 \sum_i\|D^2 X_i\|/r_i\le C e^T .
\]
Combine (H3), the slot derivative estimates there, and the product and chain rules. The value, gradient and Hessian of \(A_{n,j,h}\) are bounded by \(C h(n+1)^2\) times \(e^{-T}\), \(e^{-T/2}\), and \(1\), respectively. The double derivative sum uses the **square** of the first displayed sum, so there is no growing factor from counting slots.

Set
\[
 b_{h,R}=d_{0,h}+\sum_{1\le n\le R}\sum_{j=1}^n A_{n,j,h}.
\]
Only a bounded number of terms in \(j\) are active at each \(y\). Thus for \(\sqrt h(R+1)\le c_2/2\),
\[
 \|b_{h,R}\|_{C^1}\le Ch,\qquad
 \|b_{h,R}\|_{C^2}\le Ch(R+1)^3,\qquad
 |S_m b_{h,R}(x)-S_m\theta_h(x)|\le C m\, .172^R\quad(F^m x=x).
 \tag{H5}
\]
The last bound uses the exact shifted periodic identity for the first \(R\) histories and the uniform sup contraction in GC §5 for the omitted histories as in (G7). No derivative of the omitted tail is needed.

## 4. Freezing the subprincipal phase at stretched-exponential resolution

Take \(R=\lceil 100m^\beta\rceil\), so \(\sqrt{h_N}(R+1)\to0\) for the actual \(h_N=(2\pi N)^{-1}\). Put
\[
 \Theta_{h,R}(x)=\sum_{|j|\le R}
        [b_{h,R}(F^j\Psi_d x)-b_{h,R}(F^j x)] .
\]
By G (G9) and the chain rule,
\[
                 \|D\Theta_{h,R}\|_\infty\le C h(R+1)^4.
 \tag{H6}
\]
Indeed each derivative term costs at most \(C\|b_{h,R}\|_{C^2}\), since \(d(F^j\Psi_d x,F^j x)\|DF^j(x)\|\) and the difference of the two relevant derivatives are bounded. For the two actual roots in F (F6), the difference of their periodic \(\theta_h\)-sums therefore equals \(\Theta_{h,R}(x)\) up to
\[
                 O(m\, .172^R + h5^{-R} + C e^{-c m}).
\]
Use (H5) twice, the common-word decay of the periodic substitution outside \([-R,R]\) and its exponentially close approximation by the bilateral translate inside, exactly as for G (G11). Thus (G11) with \(\Theta_{h,R}\) has a uniform \(o(1)\) relative error for all the harmonics in (H1). Importantly this substitution is made **only within the proof of the local pair loss**, not as a global additive error in (H1). In the global sum the exact real scalar and its argument, with just the exponentially small transverse correction, are still used in E (E4).

The extra angle on a packing ball of radius \(C/(|k|N)\) from F (F15) now has variation at most
\[
                 C\frac{(R+1)^4}{N^2}=o(1).
\]
This proves the same fixed-fraction nonalignment by the leading submersion as in G §6. The approximation errors here need only be \(o(1)\), not smaller than the final stretched-exponential mean.

## 5. Observation amplification with longer cells

Keep the tilt interval \(T\), its tests (F11), and all strict fixed slacks of F. The following are the only length changes needed. In E §§3–6 take
\[
 r=\lceil10^5 R\rceil,\qquad B=\lceil2000 R\rceil,\qquad
 M=\lfloor m/r\rfloor\asymp m^{1-\beta}.
\]
As before, the cell lengths \(r,r+1\) suffice because \(r<M\) eventually. The full free word now extends far beyond the tilted interval but occupies only a fixed small fraction of a cell. In the regular-target condition (F14) **sum only over \(|j|\le100\log m\)**; for all other dates use the separate far-row shell condition from the last paragraphs of F §5. This keeps the regular-target word radius at \(\lceil10^6\log m\rceil\), with no new cost in power exponents.

For clarity, we list the changes to the estimates; no extension of a logarithmic-block probability approximation to dependent intervals without a check is required.

* In (E4) the transverse errors are still exponentially small because \(\log |k|=o(m)\). In (E5), \(1+|k|N\le \exp(R/50)\) eventually and the larger \(r\) still gives \(\|T_{i,s}\|_\infty\le e^{-.05sr}\) for \(s\ge1\). The conditional \(q_i\) comparison with the half Gibbs law on each compatible \(B\)-word uses only lengths smaller than the period, a common fixed complement, uniform distortion, and bounded bridges. Thus (E6)'s **first** comparison, needed in F, and the \(\rho\)-comparison on compatible middle words there hold unchanged, without losing a constant per internal date or raising the tilted cost.
* For the central test at \(|j|\le100\log m\) the cylinder representatives are more accurate than previously. The transfer of (F15) after the two bounded end bridges costs \(O(5^{-900R})\) in the central position, so it remains negligible after both the \(kN\) factor and the angular bound (H6). The outside-cell variation of the exact complex log factors in the pair comparison costs at most \(C(1+|k|N)m5^{-r/6}=o(1)\). Pairing and the local positive-angle loss are otherwise the same as in F §6.
* For \(|j|>100\log m\), within a cell, (F13) still gives \(o(m^{-12})\) separation, since the noncoincident words are central, \(r=o(m)\), and the same unequal-endpoint argument applies. The stationary mass of a halo failing the far-row bound is at most \(C m^{.001} r m\,\log m\,(m^{-12})^{d_- -1}\le m^{-8}\) by the same uniform shell estimate, since \(r=O(m^{1/2})\). The conditional failure events concern a single cell and halo, not an unrelated word elsewhere. The disjoint-halo argument of E §4 now gives exceptional probability at most \(C\exp[-c M\log m]\), not necessarily \(\exp[-c m]\).
* The support radii partition and (E10) hold with the same \(O(e^{-c m})\) exception: an uncertified row pays a shell width \(C5^{-sr/5}\), whose stationary probability bound absorbs both the polynomial count of row choices and the lists of disjoint witnesses. The measure used for that bound is stationary on an interval, even for an interval filling the whole period. The estimate for disjoint word events uses positive Gibbs products and distortion, independent of the enlarged lengths.
* For every regular target, the same \(q_iW\)-mass of nonaligned paired words survives, since (F11) and the tilt window do not depend on these longer word lengths. At each good exterior cell (E9) therefore has saving \(c m^{-2d-\eta/2}\) with any sufficiently small fixed \(\eta>0\), as in F §6. The product estimate (E11) gives the bound
\[
 C e^{-c M m^{-2d-\eta/2}}+ C e^{-c M\log m} + C e^{-c m}.
\]
The irregular-target estimate in F §5, now for fewer tests, is at most \(C\exp[-m^{g-\eta/2}]\). These bounds imply (H1), taking \(0<\eta<\epsilon\) and reducing it if necessary.

Finally choose \(\gamma<\beta<g/2\) and \(\epsilon>0\) with \(g-\beta-\epsilon>\beta\). Apply (H1) by duality as in XIII §4 and absorb the other harmonic in the target test when needed. The sum of the mean absolute conditional Fourier coefficients over the nonzero frequency square up to \(\exp(m^\beta)\) is at most
\[
       C\exp[2m^\beta-m^{g-\beta-\epsilon}].
\]
By Markov, except on probability \(o(e^{-m^\gamma})\), the actual sum is at most \(e^{-2m^\beta}\). The squared Fejér argument of XIII §4 with cutoff \(\lfloor \exp(m^\beta)/3\rfloor\) gives the stated arc and rectangle bounds, since \(O(e^{-m^\beta})\le e^{-m^\gamma}\) eventually. Reapply the same argument under the primitive distinct-orbit restriction, paying the exponentially small positive discarded mass per harmonic, or use the corresponding conditional laws directly. No uniformity at \(\beta=1/2\) is asserted.
