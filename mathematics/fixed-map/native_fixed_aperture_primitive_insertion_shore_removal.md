# Fixed-aperture primitive insertion: linearly large unsigned mass, vanishing actual signed band

**Claim:** BGS-TRACE-1139.

**Literal scope.** This strengthens [the audited odd-clock primitive insertion theorem](native_odd_primitive_one_step_repeat_insertion_sector.md), keeping its exact target \(\gamma\gamma p\), line-bundle phase, source-goodness test, geometric injectivity and genuinely distinct target primitive pairs. Replace only the vanishing aperture by
\[
 B=\{\delta_0/\lambda_p<|u|\le\delta_0,\ |s|\le\delta_0\}
\]
in the same normalized chart at the chosen actual fixed point p, with sufficiently small **fixed** \(\delta_0>0\). On the unchanged canonical band, the unsigned mass for these native pairs grows linearly in N, while their full signed contribution goes to zero; the strengthened estimate below also removes the complete selected shore, including all cross terms with its complement. This applies both to TRACE-765's corrected orbit coefficients and to the literal original W6 coefficients via a separate first-jet phase argument. It does not estimate other primitive pairs.

The prior insertion construction remains valid at fixed sufficiently small \(\delta_0\): all shadowing and goodness comparisons use a fixed cone threshold, so take \(C\delta_0\) smaller than that threshold and small enough for the local p chart and fixed-point isolation; all exact slide contradictions use the last-exit annulus, not \(\delta_0\to0\). The finite-to-isolated shadow comparisons decay as \(O(5^{-c d})\) for \(m=2d+1\), and the calibrated action remains
\[
 A_{m,Y(x)}=2A_{d,x}+A_p+\Delta_p(x)+O(m5^{-cd})\pmod1,\quad
 \Delta_p=\pm\int_{u/\lambda_p}^{u}\int_0^s q_p(v,r)\,dr\,dv .
\tag{1}
\]
Here \(q_p\) is the normalized product area density. TRACE-599 §2 proves that its fixed local chart has \(C^{1,1/2}\) regularity and its density \(C^{1/2}\) in local variables. Consequently \(\Delta_p\) is \(C^{1,1/2}\) as a physical base test on a fixed neighborhood of the aperture. Its first partials in the chart are integrals of the \(C^{1/2}\) density plus the \(u/\lambda_p\) endpoint term. All estimates retain the actual geometric map and exact periodic periods.

## 1. Exact local stable-weight defect at the insertion

The infinite isolated splice is \(F^j z\), with
\[
 x=\Psi_p(u,s),\quad z=\Psi_p(u/\lambda_p,s),\quad Fz=\Psi_p(u,s/\lambda_p).
\]
It tracks the original x orbit backward in its unstable leaf and forward with one date delay in its stable leaf. Write \(A_a(w)>0\) for the unstable-frame coefficient \(\partial_u\Psi_a(w)=A_a(w)e_w^u\) of the actual normalized chart centered at a, so \(A_a(a)=1\). In these charts the exact axis covariance of TRACE-772 §2(3), with its separated coordinates, implies
\[
 e^{\phi(w)}=\lambda_a \,\frac{A_{Fa}(Fw)}{A_a(w)}
\]
whenever the common local chart relation applies. This is obtained by differentiating the separated u-map, whose derivative is the constant \(\lambda_a\) by the area-axis normalization; the unstable multiplier convention may differ by an exact metric coboundary, harmless on the full periodic sums. Equivalently work directly in the oriented adapted frame of TRACE-599 §2.

Telescoping the ratio of unstable multipliers along the backward unstable tail centered on \(F^j x\), \(j<0\), gives \(A_x(z)\), since the ratio at its remote initial endpoint tends to 1. At the inserted step centered at p the multiplier relative to \(\lambda_p\) is \(A_p(Fz)/A_p(z)\). Telescoping the forward stable tail centered on \(F^{j-1}x\), \(j\ge1\), gives \(1/A_x(Fz)\). These statements are exact limits of finite products; no pointwise smooth unstable Lyapunov potential is approximated by a constant.

Write the local overlap \(\Psi_p(v,r)=\Psi_x(f(v),g(r))\); its product-coordinate changes are separated and positively oriented. Now \(A_p/A_x=f'(v)\), and along \(r=s\) the relation of densities gives \(q_p(v,s)=f'(v)g'(s)\), because \(g(s)=0\) and \(q_x(\,\cdot\,,0)=1\). Thus the total infinite relative multiplier is
\[
 A_x(z)\frac{A_p(Fz)}{A_p(z)}\frac1{A_x(Fz)}
 =\frac{f'(u)}{f'(u/\lambda_p)}
 =\frac{q_p(u,s)}{q_p(u/\lambda_p,s)}.
\tag{2}
\]
Comparison to the finite periodic shadow costs \(O(m5^{-cd})\) in the log by Hölder regularity of \(\phi\), exponential finite-to-isolated comparison near the insertion, and geometric tails away from it. Therefore the exact target half-density is, with relative exponential error and the \(O(N^{-1})\) implicit correction separately for W6,
\[
  \rho_d(x)G_p(x),\qquad
  G_p(x)=\lambda_p^{-1/2}
          \sqrt{\frac{q_p(u/\lambda_p,s)}{q_p(u,s)}}.
\tag{3}
\]
This is a fixed positive bounded \(C^{1/2}\) aperture test. In particular there is no \(O(\delta_0^\alpha)\) relative error to multiply by a linearly large absolute pair mass.

The corrected feedback still satisfies \(B_{m,Y}=2B_{d,x}+B_p+O(1)\), from the Hölder smoothed graph and geometric tracking tails, so its phase differs from the exact doubled source feedback, times a fixed common scalar, by \(O(N^{-1})\). This estimate now suffices at fixed aperture.

## 2. Analytic approximation preserving the fixed-aperture signed estimate

Make a smooth physical-base cutoff \(\chi_N\) by convolution from the hard aperture at width \(N^{-3/5}\), with support in the chart. The collar has area \(O(N^{-3/5})\), since the boundary consists of finitely many \(C^1\) chart sides. Its positive \(\rho_d\)-mass has the same bound up to exponentially small error by a polynomial-norm Hölder majorant and the actual weighted periodic equidistribution theorem; the inverse determinant and \(\rho_d\) differ relatively exponentially. The derivative norms of the cutoff are at most \(C N^{3/5}\) and \(C N^{6/5}\) through second order.

Extend \(G_p\) as a bounded \(C^{1/2}\) test and \(\Delta_p\) as a \(C^{1,1/2}\) function by fixed cutoffs outside that chart neighborhood. Put \(H=\chi_N e(N\Delta_p)\). For centered torus displacement h, its second difference obeys
\[
 |H(x+h)+H(x-h)-2H(x)|\le C (N|h|^{3/2}+N^2|h|^2).
\]
Indeed the phase's summed first increments are \(O(|h|^{3/2})\); the quadratic exponential remainder is \(O(N^2|h|^2)\). The cutoff second difference is \(O(N^{6/5}|h|^2)\), and cross first differences at most \(O(N^{8/5}|h|^2)\), both absorbed.

Convolve \(G_p H\) with the even positive Jackson kernel with coordinate frequencies \(O(K)\), \(K=\lfloor N^{7/5}\rfloor\), formed as the product of squared normalized Fejér kernels. Its moments through order two obey \(O(K^{-\gamma})\) in order \(\gamma\). Separating the Hölder amplitude difference from the even kernel acting on H gives uniform error
\[
 O(K^{-1/2}+N K^{-3/2}+N^2K^{-2})=O(N^{-7/10}).
\]
This uses \(G_p\)'s \(1/2\)-Hölder regularity and the second-difference gain on the rapid phase; a first-Lipschitz Jackson estimate alone would not suffice at fixed aperture. Each Fourier coefficient of the convolution is bounded and there are \(O(K^2)\) modes, so its marked packet op norm at auxiliary \(2N\) is at most \(\exp(O(K/\sqrt N))=\exp(O(N^{9/10}))\). Hence the actual damped trace \(O(N .6^d)\) still annihilates this exact finite Fourier insertion. The graph denominator comparison remains exponentially small, since the mark itself has bounded sup. This proves a pressure-zero signed sum bound \(O(N^{-3/5})\) at the hard aperture after including its collar, for either \(c=4\) (corrected feedback retained) or \(c=0\). The trace-level relative feedback error \(O(N^{-1})\) and (3) then give the claimed scalar signed estimate for corrected targets.

## 3. Literal W6 correction: retain first centered jet in a second marked trace

For exact W6 targets, TRACE-599 §4 gives \(\theta_h=hb_1+O(h^2)\), \(h=(2\pi N)^{-1}\), with real \(b_1\in C^{99/100}\). Its value on the inserted trajectory has total angle \(h(2 S_db_1(x)+b_1(p))+O(N^{-1})\) by the summable tracking errors, and the real W6 modulus error is \(O(N^{-1})\). Remove its common term \(h(2d\bar b_1+b_1(p))\), where \(\bar b_1=\int b_1\); put \(b_1^0=b_1-\bar b_1\). Instead of a high-probability phase replacement, expand
\[
 e^{2ih S_d b_1^0(x)}
    =1+2ih S_d b_1^0(x)+O\big(h^2|S_d b_1^0(x)|^2\big).
\]
The full \(\rho_d\)-weighted second moment of \(S_d b_1^0\) is \(O(d)\), by the same uniform real Hölder Gibbs pressure and periodic version used here: centered pressure has vanishing linear term and bounded quadratic coefficient; its finite-period exponential-moment upper bound gives Gaussian tails up to a fixed linear deviation and an exponential tail beyond, then integrate. This makes the displayed quadratic remainder \(O(1/N)\) under any bounded aperture amplitude.

In the linear term \(S_d b_1^0=\sum_{j=0}^{d-1} b_1^0(F^j x)\), approximate \(b_1^0\) uniformly by Jackson degree \(\lfloor N^{3/5}\rfloor\) with error \(O(N^{-297/500})\) by the \(99/100\)-Hölder norm. Use this genuine Fourier polynomial as a **second** marked insertion at arbitrary date j in the actual auxiliary \(2N\) pressure-zero transfer with scalar feedback \(c=0\) (if \(j=0\), multiply the two marks). The block power estimate and trace norm hold at every placement; the product of both mark norms is still \(\exp(O(N^{9/10}))\), beaten by \(.6^d\), and both have bounded sup for the graph correction. The total prefactor \(2hd=O(1)\), so the linear term costs only \(O(N^{-297/500})\) plus the prior aperture and mark-approximation errors. Thus the literal physical W6 scalar sum over the selected targets is \(O(N^{-11/20})\), conservatively (corrected at least as good), up to a clock-common unit phase. This does not equate the two subprincipal scalar jets.

## 4. Consequence for the same selected distinct targets with fixed aperture

Let \(G_B=\int_B G_p(x)\,dx>0\). By positive weighted period equidistribution and (3), the sum of absolute coefficients over the uniquely selected geometric target list tends to \(G_B\), uniformly at the chosen clocks. The same-target squared term is exponentially small, using \(\rho_d\le5^{-d}\) and bounded total weighted mass. After taking the exact \(m^2\) independent root rotations of every distinct pair, the signed canonical subtotal is bounded by
\[
 O\left(N\cdot N^{-11/10}\right)=O(N^{-1/10}).
\]
The unsigned subtotal on the same pair set, divided by N, converges instead to
\[
 \frac12 G_B^2\int s^2w(s)\,ds=\frac{361}{120}G_B^2>0,
\]
with odd-clock density \(1/2\). This is signed cancellation of a linearly large native distinct-primitive sector whose surviving action is \(\pm2NA_{d,x}\) on the shortened source and whose exact local weight is (3), not a pairing of primitive half densities assumed to be Gibbs-independent. The conclusions do not estimate the remaining target pairs or the full \(V_N\).


### 5. Stronger scalar estimate and all-shore deletion

This strengthens the fixed-aperture insertion theorem (same literal map, same exact image \(Y(x)\) of the rooted good \(d\)-orbit \(\gamma\gamma p\), same fixed aperture \(B\), same \(m=2d+1\) clocks). Its geometric-root uniqueness, exact calibrated action rectangle \(\Delta_p\), and local stability ratio \(G_p\) are unchanged. The new estimate is \(O(N^{-1})\) per signed source scalar, strong enough to delete **all interactions**, including cross pairs with the complement, of these selected primitive target shores with \(o(1)\) error in the actual canonical statistic.  It does not evaluate the complementary primitive sum.

### 1. Slightly stronger regularity of the same normalized charts

The TRACE-599 §2 projective-graph proof applies with \(\gamma=3/4\) rather than \(1/2\): its derivative Hölder recurrence is \(M_{n+1}\le C+(B^{1+\gamma}/25)M_n\), and \(B<5.829<6\), \(6^{7/4}<25\). All coefficient/source regularity in that proof follows from the same analytic \(F\) and its uniform \(C^1\) graph convergence. The stable graph follows from the inverse. The product charts and separately axis-normalized coordinates therefore have \(C^{1,3/4}\) regularity in their local variables, by the same \(C^{1,\gamma}\) flow charts, product inversion and integration of the axis density. At this step p is fixed; no assertion of that same exponent for joint parameter dependence on varying chart centers is needed. Consequently \(q_p\) and
\[
 G_p(x)=\lambda_p^{-1/2}\sqrt{q_p(u/\lambda_p,s)/q_p(u,s)}
\]
are \(C^{3/4}\) on a neighborhood of the fixed aperture. The exact action rectangle \(\Delta_p(x)=\pm\int_{u/\lambda_p}^u\int_0^s q_p(v,r)\,dr\,dv\) is \(C^{1,3/4}\) there (each first partial is a boundary integral of the \(C^{3/4}\) density with varying limits). Extend them with fixed cutoffs as bounded periodic tests of those regularities, equal to the exact functions on a neighborhood of B. The tracked amplitude and phase formulae from the fixed-aperture proof are unchanged.

### 2. Analytic approximation of the rapidly oscillating aperture, to smaller than \(1/N\)

Use positive even Jackson kernels on the physical torus, products of squared normalized Fejér kernels of coordinate degree \(O(K)\), whose centered moments of orders \(\gamma<3\) are \(O(K^{-\gamma})\). Use three cutoffs with separate purposes.

* **Hard aperture.** Approximate \(1_B\) by \(\chi_K=J_K*1_B\) at \(K=\lfloor N^{5/4}\rfloor\), maintaining \(0\le\chi_K\le1\). For the actual positive period-d inverse-unstable weights, the \(L^1\) error is \(O(K^{-1})+O(e^{-c d}N^C)\) (any fixed extra \(O(N^{-A})\) collar may be absorbed by choosing \(A>2\)). Indeed by positivity it is bounded by the \(J_K\)-average of the mass of \(B\triangle(B+h)\). This symmetric difference is in the \(|h|\)-collar of a finite union of \(C^1\) sides in a fixed chart, of area \(O(|h|)\) for small h (for large h use bounded mass). Use a positive Lipschitz collar majorant with extra thickness \(N^{-A}\) in the actual weighted periodic equidistribution estimate, uniformly in h, and integrate the first displacement moment. No pointwise uniform approximation to a hard edge is asserted.
* **Metric amplitude.** Approximate \(G_p\) by \(G_{K_2}=J_{K_2}*G_p\), \(K_2=\lfloor N^{29/20}\rfloor\). The uniform error is \(O(K_2^{-3/4})=O(N^{-87/80})\).
* **Action exponential.** First set \(\Delta_{K_0}=J_{K_0}*\Delta_p\) with \(K_0=\lfloor N^{13/10}\rfloor\). Evenness and \(C^{1,3/4}\) regularity give \(\|\Delta_{K_0}-\Delta_p\|_\infty=O(K_0^{-7/4})\), hence \(e(N\Delta)\) changes by \(O(N^{-51/40})\) on the real torus. Crucially, one need not convolve the rapid phase itself to first or second order. The real gradient of \(\Delta_{K_0}\) is uniformly bounded because it is a positive convolution of the fixed real gradient. For a trigonometric polynomial of coordinate degree \(D\), its complex strip norm of width y is at most \(e^{C D y}\) times its real sup norm (in one variable multiply by the corresponding Laurent monomial and use maximum modulus, inside or outside the unit circle, then iterate coordinates). Apply this to its derivatives. On a tube of width \(c/K_0\) the gradient is uniformly bounded, hence \(|\Im \Delta_{K_0}|\lesssim K_0^{-1}\) by vertical integration from its real values. The holomorphic \(e(N\Delta_{K_0})\) is therefore **uniformly bounded** on that tube, since \(N/K_0\to0\). Its Fourier truncation at \(K_1=\lfloor N^{27/20}\rfloor\) has error \(O(K_0^2(1+K_1/K_0)e^{-c'K_1/K_0})\) by Cauchy, smaller than every inverse power of N. The use of analytic extension is here only in the spatial coordinates, not in Planck level.

Multiplying these three polynomials gives a single finite Fourier marker \(f_N\) of degree \(O(N^{29/20})\), sup bounded, and its weighted \(L^1(\rho_d)\) error against \(1_B G_p e(N\Delta_p)\) is \(O(N^{-1-\epsilon})\) for some \(\epsilon>0\). The total \(\rho_d\) mass is bounded, so the two uniform errors retain their rates. In the actual auxiliary \(2N\) weighted packet transfer the marker has operator cost at most a polynomial times \(\exp(O(N^{19/20}))\), still subexponential in d; use the exact guiding Weyl and transverse real translation for each Fourier mode. Therefore the pressure-zero marked holonomy sum with \(f_N\), either \(c=4\) or \(c=0\) as appropriate, is exponentially small. The graph denominator comparison uses the marker's real sup bound, not that packet norm. Subtracting the good-source or aperture approximations preserves the stated small error.

### 3. Corrected and literal source scalars separately

For the corrected coefficient, the feedback defect at fixed aperture is \(B_{m,Y}-2B_{d,x}-B_p=O(1)\) by the existing tracked Hölder calculation; its phase error is \(O(1/N)\). Finite classical amplitude/phase comparison with the exact local defect is exponentially accurate. The preceding Fourier transfer therefore bounds the selected scalar sum by \(O(1/N)\).

For physical W6 expand the centered scalar phase exactly as in the previous fixed-aperture proof: \(e^{2ih S_db_1^0}=1+2ih S_db_1^0+O(h^2|S_db_1^0|^2)\), \(h=1/(2\pi N)\). Its weighted quadratic remainder is \(O(1/N)\) by the actual periodic Gibbs variance \(O(d)\). Improve the one-variable analytic approximation to \(b_1^0\in C^{99/100}\) using Jackson degree \(\lfloor N^{11/10}\rfloor\): uniform error \(O(N^{-1089/1000})\). This is a second marked insertion at each possible date, with product packet cost still subexponential and the same absolute graph estimates. The total prefactor \(2hd=O(1)\). The original \(O(mh^2)\) scalar and modulus errors are \(O(1/N)\), unaffected by the common phase. Thus the literal physical selected scalar \(\sum_x\beta_m(Y(x))\) is likewise \(O(1/N)\) uniformly over the odd Heisenberg clocks. No equality of the exact and corrected scalar jets is needed.

### 4. Full complex trace subtraction and canonical consequence

At an allowed odd m let \(q_m^{\mathrm{sel}}\) be the contribution to the normalized physical trace of **all** selected target roots, including the clock-common phase if needed; at even m set it to zero. Geometric injectivity and primitive root counting give \(|q_m^{\mathrm{sel}}|=(m/N)|\sum_x\beta_m(Y(x))|=O(1/N)\). Thus \(\sum_m w(m/N)|q_m^{\mathrm{sel}}|^2=O(N^{-1})\). Using the actual full positive energy bound \(V_N=O(N/\log N)\) and Cauchy, the complete canonical energy changes upon replacing \(q_m\) by \(q_m-q_m^{\mathrm{sel}}\) by at most
\[
 2\big(V_N \sum_m w(m/N)|q_m^{\mathrm{sel}}|^2\big)^{1/2}
    +\sum_mw(m/N)|q_m^{\mathrm{sel}}|^2
 =O((\log N)^{-1/2}).
\]
The exponentially small residual in the exact coherent/comb trace, if one identifies the remainder only with the unselected root sum, adds negligible error. Same argument holds for the full corrected trace with its native positive-energy comparison. Hence not only the different-orbit within-shore subtotal, but its entire interference with all other orbits, is rigorously negligible in the true canonical band. The positive unsigned within-shore subtotal still grows as \(\frac{361}{120}(\int_B G_p)^2 N\). This removes one concrete nonbalanced primitive shore; it gives no estimate on the complementary primitive half-density interference. No repository edits.
