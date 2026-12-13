# Real displaced saddles, polynomial inverse transport, and the full Schwartz local law

12 December 2026. Working proof for independent review. Continue T = **bgs_20261212_raw_pointwise_quantum_parametrix.md**, B, L, F, R and W as cited there. A4 refers to **bgs_20261212_actual_phase_encounter_array.md** §2. The notation for kernels is W; use \(\mathcal S\) for the edge generating function and \(U=U_N\). All results concern the unmodified zero-character physical coefficients and original map at \(m\asymp N\), with odd \(N\to\infty\).

## X1. The extension

For **every Schwartz K**, without any Fourier support restriction, the following holds uniformly in z and in the specified clocks:
\[
 \boxed{\displaystyle
 B_{K,m}(z)=
       \sum_{n\in\mathbb Z^2} b_n\,e(-n\cdot z)\widehat K(n/\sqrt N)
                  \exp[-i\pi D_z(n/\sqrt N)] +O_K(N^{-\eta}),}               \tag{X1}
\]
where \(b_n=\operatorname{Tr}(U^m W_n)/N\) for all integer n, \(D_z\) is T's real stable–unstable quadratic, and \(\eta>0\) is fixed. In particular
\[
     \sup_{m,z}|B_{K,m}(z)|\le C_K,\qquad
      \sup_z D^{-1}\sum_{m\in I}|B_{K,m}(z)|^2
                             \le C_K(1/\log N+1/D)                         \tag{X2}
\]
for every interval I of D consecutive clocks in the band. The constants are bounded by finitely many fixed Schwartz seminorms (squared for the second estimate).

If \(\widehat K(\xi)e^{\pi|\xi|^2/2}\) is Schwartz, (X1) equals T's coherent convolution (T1), by (T4) or its Fourier series. This includes genuine Gaussians \(\widehat K(\xi)=e^{-a|\xi|^2}\) for **every** \(a>\pi/2\), also with fixed polynomial factors. For narrower Gaussians including \(0<a\le\pi/2\), use the Weyl formula (X1), not inversion of the coherent heat factor as an integrable window. The same extension to **all Schwartz K** holds for (L1), (F1), and the marked two-clock (F4), with their stated errors and restrictions.

The new ingredients are an exact real re-centering after inserting a Weyl mode, and localization of the resulting oscillatory coefficient in a positive-order Fourier algebra. In particular this does not extend by an unsupported density argument from compact Fourier support to general test functions. Nothing here asserts a hard-ball law or a small pointwise value for each nonnegative window.

## X2. A real saddle for the inserted trace

Write \(s=\sqrt h=(2\pi N)^{-1/2}\), \(\nu=sn\), and \(t=(t_q,t_p)=2\pi s\nu\), so at integer modes \(t=n/N\). Use the full bare torus algebra \(\mathcal A\) or restriction to \(Z_m=\operatorname{Fix}(L^m)\). At a base \(X\in Z_m\) put \(x_j=HL^j X\), \(E_j=(Q_j,q_j)\) from a lifted edge \(x_j\mapsto F x_j\); write \(G_j(v)=\mathcal S(E_j+v)-\mathcal S(E_j)-D\mathcal S(E_j)v\). Use date indices modulo m and \(\mathbf1_j=1_{j=0}\). The residual phase for an insertion at zero, after dividing by \(e(n\cdot HX)\), is exactly \(\exp(i\mathcal B_t(u)/s^2)\) with
\[
 \mathcal B_t(u)=
       \sum_{j=0}^{m-1}G_j(u_{j+1},u_j-\mathbf1_j t_p)
                           +t_q(u_0-t_p/2).                               \tag{X3}
\]
Here u denotes the real physical displacements before contour deformation. Indeed (R7) shifts the corresponding input q by \(-t_p\), and \(-\mathcal S_q=p\) supplies \(p t_p\) in the displaced linear term. The undisplaced linear terms cancel with the winding term in GC (1.5)–(1.6). The surviving \(q_0t_q+p_0t_p\) is precisely the removed carrier. Deck lifts cause no new term by GC (1.2)–(1.4).

For all sufficiently small fixed \(|t|\), (X3) has a real stationary point \(u_j=d_j(t,X)\), analytic in t in a fixed complex neighborhood of zero, with
\[
              \|d_j\|_{\mathcal A}\le C |t|\,2^{-|j|_m},                 \tag{X4}
\]
where \(|j|_m=\min(j,m-j)\). We give details also for the stronger Fourier control of the stationary value. Put \(a_*=1/100\), and let \(\mathcal A_{a_*}\) be A4's algebra with coefficient weight \((1+|k|_1)^{a_*}\). Though a plain \(\mathcal A_{a_*}\) estimate for every date j could grow exponentially with \(|j|_m\), the growth is absorbed by the decay of the displacements.

Use a local frame at each date: write \(d_j(t,X)=d_j^\circ(t,L^j X)\) and solve the cyclic system for \(d_j^\circ\) as functions on the whole torus, using \(L^{\pm1}\) between adjacent frames **also across the seam**. This agrees with the required system upon restriction to \(Z_m\); it is not an assertion that \(L^m\) acts identically on the whole torus. Each such pullback has norm at most \(7^{a_*}\) in \(\mathcal A_{a_*}\). Use the maximum of \(2^{|j|_m}\|d_j^\circ\|_{\mathcal A_{a_*}}\). The bare part of \(\partial_{u_j}\mathcal B_t\) in the displacements is
\[
          -\tfrac32 d_j+\tfrac14(d_{j-1}+d_{j+1}).
\]
After solving for \(d_j\) the two neighbors thus have total Lipschitz constant \(\le(2/3)7^{a_*}<.69\). All linear terms in t are supported at dates zero and one. For the perturbation, the edge Hessian minus its bare value evaluated at \(E_j+v\) has norm \(<10^{-30}\) in local frame for \(\|v_i\|_{\mathcal A_{a_*}}\le10^{-6}\). For example first take v constant with \(|v_i|\le10^{-4}\). W §2 and the generating strip give sup norm \(<10^{10}t_*\) on the physical base strip of width \(10^{-6}\). Four shifts at width \(5\cdot10^{-7}\), followed by substitution of H, cost
\[
 \sum_{k\in\mathbb Z^2}(1+|k|_1)^{a_*}
      e^{-2\pi(5\cdot10^{-7}-\|H-\mathrm{id}\|_{\mathcal A_{a_*}})|k|_1}
                         <10^{22}
\]
by A4 (the conjugacy correction is \(<10^{-21}\) already at its larger exponent). Cauchy in v and the algebra series for variable v cost a factor less than 2. Periodicity follows from the affine deck identity. These bounds apply with the neighboring frame shifts as well. The resulting contraction constant is \(<.7\) on a sufficiently small fixed ball; analytic iteration proves (X4) in the indicated local weighted norm, and conjugation gives reality for real t.

Define \(S_m(t,X)=\mathcal B_t(d)\). Then
\[
 \|S_m(t,\cdot)\|_{\mathcal A_{a_*}}\le C |t|^2,\qquad
 \mathcal P_m(\nu,X):=S_m(2\pi s\nu,X)/s^2
        =P_m^{\mathrm{real}}(\nu,X)+O_{\mathcal A_{a_*}}(s|\nu|^3).          \tag{X5}
\]
These statements mean that there is an extension to the full bare torus with the stated bound, real on real arguments. Indeed each summand is evaluated first in its own frame, with cost \(O(|t|^2 4^{-|j|_m})\) by (X4) and the integral Hessian identity. To put it in the zero frame compose with \(L^{j'}\) for a shortest signed representative \(j'\); this costs at most \(7^{a_*|j|_m}\), and agrees on \(Z_m\). The convergent sum gives the first assertion. Cauchy in t gives the expansion with homogeneous real quadratic \(P_m^{\mathrm{real}}\), including the corresponding differentiated bounds.

## X3. Uniform ratio after the shift

For all real \(|t|\) sufficiently small, including each integer displacement as above, we have the exact identity
\[
        C_{s,m}(\nu,X)=
              e^{i\mathcal P_m(\nu,X)}\,R_{s,m}(t,X),\qquad
        \|R_{s,m}(t)-1\|_{\mathcal A}\le C |t|.                            \tag{X6}
\]
Here \(C_{s,m}\) is the removed-carrier ratio of B4, for integer n. The right side provides a smooth real-parameter continuation, also on bounded \(\nu\) sets with noninteger \(\nu/s\). The factor R is holomorphic at least on a fixed t-polydisc in the finite-group algebra \(\mathcal A_m\); its bound holds there too.

To see this, for real t re-center the entire cyclic Fresnel integral at d. The new edges have bases \(E_j+(d_{j+1},d_j-\mathbf1_j t_p)\), including the displaced arguments of the exact amplitudes. On subtracting the new constant and linear Taylor terms all linear terms cancel by stationarity, including that of \(t_q u_0\); what remains is the sum of the centered generating functions of the displaced edges. GC §3 applies directly with these **real** bases: the bare Hessian is unchanged, the G bounds hold on the same strip, and all displacements are bounded. Gaussian regularizers translated by a fixed real amount at fixed N,m give the same limit; indeed their moduli on the saturated contours are bounded by \(e^{C_{N,m}\varepsilon}\) after dropping the negative real squares, so the deformed integral has the same dominated limit as the regulator \(\varepsilon\downarrow0\). This makes (X6) an equality, with R the quotient of transverse traces for the new and old centered kernels. The same argument works for the real shifted sector integral at arbitrary real t, without needing a trace formula for noninteger modes.

The local kernels at constant complex edge perturbations v of size at most \(10^{-4}\) are uniformly bounded in trace norm on the physical base strip of W §2, by exactly its centered Hessian and tail estimates: in that proof one simply adds v to the edge base, still within width .001. The linear term subtracted is the derivative at this new edge. Thus substitution of H, Cauchy in v and then insertion of (X4) give a change in each kernel of at most \(C |t|2^{-|j|_m}\) in trace-class Wiener norm, holomorphically in small t. Divide kernels by the **original** leading scalars \(\gamma_j\) of W4. Any unmodified consecutive product of positive length has bounded trace norm in this algebra: it is the endpoint rank-one operator plus a product costing \(.22^{\rm length}\). An empty gap costs 1 in operator norm. Expand the cyclic numerator in the modified edges. Every nonempty set of modifications can use trace norm on one of them, and the remaining product is bounded by the product of their norms times a fixed constant per gap. The total change of trace is at most
\[
              \exp\left(C\sum_j |t|2^{-|j|_m}\right)-1=O(|t|).
\]
The old normalized trace is \(1+O_{\mathcal A_m}(.22^m)\) by W4. This proves (X6) including the analytic statement for the quotient R. No expansion in a complex Planck parameter is used.

The quadratic in (X5) satisfies
\[
       iP_m^{\mathrm{real}}(\nu,X)
          =P_2(\nu,X)+O_{\mathcal A_m}(.22^{m-1}|\nu|^2)
          =2\pi^2 iD_{HX}(\nu)+O_{\mathcal A_m}(.22^{m-1}|\nu|^2).         \tag{X7}
\]
Indeed for each fixed \(m\) and bounded real \(\nu\) one can let the real contour scale s tend to zero in the removed-carrier integral **at that fixed m**, with \(X\in Z_m\). The B8 limit is the exact Gaussian insertion at zero scale, and on the re-centered side (X5)–(X6) give \(\exp(iP_m^{\mathrm{real}})\). Equivalently one can complete the square in the cyclic real quadratic in (X3) and shift the Gaussian contour by its real critical point. The homogeneous quadratic of this ratio is thus \(iP_m^{\mathrm{real}}\). By (B9) at zero scale, Cauchy on a fixed polydisc gives (X7) for the quadratic coefficients **uniformly** in m. Use (T3) in the last equality. This identification does not estimate an m-fold integral error by its volume.

## X4. The cost of a real chirp is polynomial

On a fixed small neighborhood \(|t|\le c\), define \(C(\nu)=\exp(i\mathcal P_m(\nu))R_{s,m}(2\pi s\nu)\) by (X6), using only real \(\nu\). For any fixed number of real derivatives we have, with \(p<\infty\) allowed to depend on that number,
\[
 \begin{split}
  \|\partial_\nu^\alpha C^{\pm1}(\nu)\|_{\mathcal A_m}
      &\le C_\alpha(1+|\nu|)^p,\\
  \|\partial_\nu^\alpha[C^{-1}(\nu)-e^{-2\pi^2 i D_{HX}(\nu)}]\|_{\mathcal A_m}
      &\le C_\alpha(s+.22^{m-1})(1+|\nu|)^p .                              \tag{X8}
 \end{split}
\]
To justify this, for every real function u in \(\mathcal A_{a_*}\), the proof of A4 gives
\[
        \|e^{iu}\|_{\mathcal A}
             \le C(1+\|u\|_{\mathcal A_{a_*}})^{1/a_*}.
\]
Indeed truncate at \(R=(1+\|u\|_{\mathcal A_{a_*}})^{1/a_*}\); the tail costs a bounded exponential, and on the strip of width \(1/R\) the imaginary part of the real truncation is bounded by \(C R^{-a_*}\|u\|_{\mathcal A_{a_*}}\). Parseval on the four shifted tori and Cauchy–Schwarz cost \(O(R)\) for the exponential of the truncation. Apply this first to (X5) on the full torus and restrict to \(Z_m\). All required derivatives of the phase are bounded by \(C_\alpha(1+|\nu|)^2\) there by analyticity in t on the larger disc, hence differentiating the real exponential still costs only a polynomial. For the difference from the quadratic use the integral along the real segment between the phases; that segment has the same bounds, and every derivative of the Taylor remainder is \(\le C_\alpha s(1+|\nu|)^3\). Replacing the quadratic via (X7) then costs \(O_\alpha(.22^{m-1}(1+|\nu|)^p)\) by the algebra exponential of just this difference, since \(|\nu|\le C/s,\ m\asymp N\). Finally \(R^{-1}=1+O_{\mathcal A_m}(|t|)\) on a small fixed t-disc by (X6); derivatives of positive order in \(\nu\) gain at least s. This proves (X8).

To localize the chirp on a **single physical date**, define \(r_{u,J}\) and \(r_{s,J}\) by J steps of the respective recurrences in T §T2 starting at the bare constant slopes on \(F^{-J}z\) and \(F^J z\). Let \(D_{z,J}\) use these slopes. For every fixed k they are real on real bases, uniformly bounded and separated as in T, with \(C^k\)-norms \(\le C_k e^{C_k J}\). Indeed their updates are smooth compositions with \(F^{\pm1}\) and the fixed Schur fractions away from zero denominators; by the chain rule the top derivative satisfies a linear recurrence with bounded coefficients and lower-order products, so induction suffices. In addition,
\[
       \|(r_{\cdot,J}-r_\cdot)\circ H\|_{\mathcal A_{a_*}}\le C\,2^{-J}.
\]
In the pulled-back Schur recurrences the first step applies \(L\) or \(L^{-1}\), costing at most \(7^{a_*}\), and each Hessian perturbation has norm \(<10^{-30}\) by X2. On the ball of radius .01 about the appropriate constant the denominators have inverse norm \(<1/1.4\) by a Neumann series. The iteration preserves the ball and is a contraction with constant \(<.05\) in this algebra. Uniqueness in sup norm identifies the limits with the actual invariant slopes. Applying the real exponential estimate just proved, including on the segment between the two real quadratic forms, gives
\[
 \left\|\partial_\xi^\alpha
      \left[e^{-i\pi D_{HX}(\xi)}-e^{-i\pi D_{HX,J}(\xi)}\right]\right\|_{\mathcal A}
           \le C_\alpha 2^{-J}(1+|\xi|)^p.                                \tag{X9}
\]
This step avoids an absolute independent-date expansion at large \(\xi\), where an exponential in \(|\xi|^2\) could lose the tail.

## X5. Unit packets, all aliases, and the insertion of the physical harmonics

Use multipliers f supported in a square of fixed side length about \(w\in\mathbb Z^2\), and let \(T_{\theta,z}(f)\) be as in (T4). Its trace norm is bounded by \(C\|f\|_{C^4}\) **independently of w**. In fact take \(n_0\) nearest \(\sqrt N w\), write \(n=n_0+k\), and put \(f_0(\xi)=f(n_0/\sqrt N+\xi)\). The Weyl law gives
\[
 T_{\theta,z}(f)=e(-n_0\cdot z)\,
       T_{\theta,z+J_0n_0/(2N)}(f_0) W_{n_0},
       \qquad J_0(u,v)=(-v,u).                                            \tag{X10}
\]
Here \([n_0,k]=-(J_0 n_0)\cdot k\) and \(W_{n_0+k}=e([n_0,k]/(2N))W_kW_{n_0}\). Thus (T4) applies on a fixed central packet without paying a heat cost for its translate. With a smooth \(\mathcal A_m\)-valued function \(f(\xi,X)\) supported in one such square, we similarly have
\[
 \left|\frac1N\sum_n e(-n\cdot z)
               \sum_{X\in Z_m}\beta^n(X) f(n/\sqrt N,X)\right|
             \le C\max_{|\alpha|\le6}\sup_\xi
                                \|\partial^\alpha_\xi f\|_{\mathcal A_m}. \tag{X11}
\]
Expand over characters as in (T5), applying (X10) with the same mode-independent scalar from R6. For each derivative through order four, the supremum of a compactly supported scalar coefficient is bounded by the integral of the absolute value of its mixed first derivative in both coordinates, by two applications of the fundamental theorem of calculus. Summing these integrals places the absolute character sum inside the integral, which costs at most a fixed area times the displayed Wiener bound. This proves (X11), with no complex extension of the packet in \(\xi\).

We now prove (X1) first for \(\widehat K=\eta_w\) supported in a unit packet about w with \(|w|\le N^{1/8}\), writing \(\xi=n/\sqrt N\). All subsequent errors for this packet carry the common factor \(C(1+|w|)^p\|\eta_w\|_{C^8}\) for a fixed finite p, increasing p if necessary. For \(J=\lfloor\gamma\log N\rfloor\) with \(\gamma>0\) small and fixed, (X8)–(X11) allow us to replace \(C^{-1}(\xi/\sqrt{2\pi},X)\) in
\[
 B_{K,m}(z)=
  \frac1N\sum_n e(-n\cdot z)\eta_w(\xi)
                     \sum_X\beta^n(X) C^{-1}(\xi/\sqrt{2\pi},X)
\]
by \(\exp(-i\pi D_{HX,J}(\xi))\) at cost \(O(s+2^{-J})\). Define the physical Fourier coefficients \(f_l\) by
\[
          \eta_w(\xi)e^{-i\pi D_{y,J}(\xi)}
                 =\sum_{l\in\mathbb Z^2} f_l(\xi)e(l\cdot y).
\]
Reality of the slopes on real y and the smooth bounds of X4 imply
\[
        \|f_l\|_{C^7}\le C e^{C J}(1+|l|)^{-16}
                        (1+|w|)^p\|\eta_w\|_{C^8}.                         \tag{X12}
\]
Use sixteen spatial derivatives and at most seven parameter derivatives; all differentiated exponentials are products of derivatives of the real phase times a unit-modulus factor. Truncate at \(|l|\le N^{1/4}\). The tail in the sum is \(O(e^{C J}N^{-2})\) by (X11) and \(\|e(l\cdot HX)\|_{\mathcal A}\le C(1+|l|)^2\) from A4.

For each retained l replace \(\beta^n(X)e(l\cdot HX)\) by \(\beta^{n+l}(X)\). The difference is **exactly** \(\beta^n(X)\) times
\[
       e(l\cdot HX)\left[1-C(\nu+s l,X) C^{-1}(\nu,X)\right] ,
                              \qquad \nu=\xi/\sqrt{2\pi}.
\]
All parameter derivatives through order six of this weight cost at most
\(C s |l|(1+|l|)^2(1+|w|)^p\) in \(\mathcal A_m\), using A4, (X8) and the fundamental theorem along a segment of length \(s|l|\le C N^{-1/4}\). These segments lie inside the admissible real region for all large N. By (X11)–(X12), the total replacement costs \(O(s e^{CJ})\).

The unweighted sums of the replaced coefficients are now \(N b_{n+l}\) by R6, with the original common trace phase. Re-index by \(n+l\) in the infinite integer sum. This gives for each l
\[
          e(l\cdot z)\sum_n b_n e(-n\cdot z) f_l((n-l)/\sqrt N).
\]
By (X10) the shift of the scalar multiplier can be removed at cost at most \(C |l|N^{-1/2}\|f_l\|_{C^5}\), since the support increases by at most one. Restore the omitted l's here at cost \(O(e^{CJ}N^{-2})\) by (X10) and (X12). Summing the physical Fourier expansion at z gives the desired main term with \(D_{z,J}\). Replace this by \(D_z\) using (X9) evaluated at \(X=H^{-1}z\) and (X10), at cost \(O(2^{-J})\). Choose \(\gamma\) sufficiently small that \(e^{CJ}N^{-1/2}\le N^{-1/4}\). This proves (X1) with a fixed power error times the common polynomial packet factor.

## X6. Summation, clock averages and the inverse readout

Take a smooth unit-scale partition of unity of bounded overlap in frequency, with bounded derivatives. For Schwartz \(\widehat K\) the packet factors sum. The contribution to the left-hand field of all packets with \(|w|>N^{1/8}\) is smaller than any fixed inverse power of N: each packet has \(O(N)\) frequencies and \(|a_n|\le C(1+|n|)^2\) by A4 and R6, where \(a_n=N^{-1}\sum_x\beta_m(x)e(n\cdot x)\). On the right of (X1) even \(|b_n|\le1\) suffices. This proves (X1), uniformly for any family with bounded Schwartz seminorms.

In the main term of (X1) apply (X10) on each packet to \(f(\xi)=\eta_w(\xi)e^{-i\pi D_z(\xi)}\). Its \(C^4\) cost is at most \(C(1+|w|)^4\|\eta_w\|_{C^4}\). This proves the uniform bound in (X2). For the clock estimate, by (T4) each packet is a weighted integral of matrix elements
\[
           \langle W_{n_0}^*\varphi_y,U^m\varphi_y\rangle,
        \qquad y=z+J_0n_0/(2N)+v/\sqrt N ,
\]
up to a scalar of modulus one; the integral of the absolute weights costs the very same \(C^4\) bound. The vectors and weights are independent of m. Apply (T8) at each y and the triangle inequality for the normalized \(\ell^2\) norm in m, then sum the packets. This proves the second part of (X2).

In particular there is a two-way readout with **no cutoff**. For each z let \(K^{(z)}\) have transform
\[
             \widehat K^{(z)}(\xi)=
                  \exp[-\pi|\xi|^2/2+i\pi D_z(\xi)] .
\]
This family has uniformly bounded Schwartz seminorms regardless of regularity in z. By (X1) and the exact Fourier identity (L5) for the coherent field,
\[
                B_{K^{(z)},m}(z)=A_m(z)+O(N^{-\eta})                        \tag{X13}
\]
uniformly. The multiplier compensates the slope chirp, rather than inverting the heat on a general nondecaying input.

## X7. Extension of the area and paired laws

To prove (F1), subtract the Fourier series of \(\widehat K(0)A_m\) from (X1). The resulting multiplier
\[
      h(\xi,z)=\widehat K(\xi)e^{-i\pi D_z(\xi)}
                           -\widehat K(0)e^{-\pi|\xi|^2/2}
\]
vanishes at \(\xi=0\) and has uniform Schwartz bounds in \(\xi\). In a smooth dyadic annular decomposition \(|\xi|\asymp r\), rescale to the unit annulus. The \(C^4\) norm in the **frequency argument only**, uniformly in z, is \(\le C_K\min(r,r^{-4})\). Expand each such rescaled multiplier in a Fourier series on a fixed larger square in the frequency argument after multiplying by the annular cutoff. The sum of sup norms in z of its coefficients is bounded by the same quantity up to a fixed factor, by four integrations by parts. Each term multiplies a trigonometric sum of \(b_n e(-n\cdot z)\), over the indicated annulus \(|n|\asymp r\sqrt N\), by a bounded function of z and gives the b's additional phases of modulus one. Restrict to the indicated annulus before applying the periodic series, so no periodic copies are introduced. By Parseval and (B1) its \(L^2\) cost before multiplication is \(O(1/\sqrt{\log N})\) through \(|n|\le N^{3/4}\). Annuli meeting the lowest nonzero frequency use the bounded group of annuli beginning at 1. The sum of the rescaled bounds is finite. The omitted high-frequency tail costs any inverse power by the Schwartz bounds and \(|b_n|\le1\). This proves (F1), with constants bounded by fixed Schwartz seminorms. In particular for a compact unit packet about w the constants grow at most polynomially in \(|w|\) times fixed derivatives of its multiplier.

For (L1) apply the compact-support assertion on a fixed large ball using a smooth Fourier cutoff equal to one near zero. Decompose the remaining multiplier into unit packets, each supported away from zero. For such a packet choose a smooth translated cutoff equal to 1 on the packet and zero near zero, of bounded support size and bounded derivatives; take the first ball large enough to permit this. Applying the extended (F1) to this cutoff, which has zero value at zero, and using Parseval gives
\[
           \sum_{n/\sqrt N\,\text{in packet}} |a_n|^2
                        \le C(1+|w|)^p/\log N .
\]
Multiply by the packet supremum and sum. This bounds the full remaining paired sum by \(O_K(1/\log N)\) uniformly in the spatial shift d. An imprimitive shore costs \(O(N^{-1/2})\) in \(\ell^2\) on each packet by the same entrywise estimate as in L §L4. The common-primitive-orbit estimate there already uses only Schwartz decay in space. This proves (L1) with its restrictions.

Finally decompose \(\widehat K\) into the same packets for (F4). For each packet take the auxiliary window J there with transform supported in a slightly larger unit square about w and equal to one on the packet. Its value at zero need not be one unless the packet contributes there; in all cases \(\widehat K_{\rm packet}(0)\overline{\widehat J(0)}=\widehat K_{\rm packet}(0)\). Apply the proof of (F4) with (F1) as extended above. The small mark frequencies translate supports by at most one, with the same polynomial packet cost. For large mark frequencies the bound on the absolute Fourier summand from (F4) now costs at most \(C(1+|w|)^4(1+|l|+|r|)^6\) after summing over n, times the packet supremum, since \(|n|\le C\sqrt N(1+|w|)\) and there are \(O(N)\) terms. The imprimitive cost again uses the uniform count \(O(N)\) per packet, and for the common-orbit estimate use the whole window K directly. All costs thus sum by the Schwartz bounds. This extends (F4), including its improved error for zero integral. None of these arguments permits an uncontrolled sharp Fourier or spatial cutoff.
