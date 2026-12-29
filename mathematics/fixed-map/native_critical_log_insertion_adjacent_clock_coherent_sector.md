# A coherent native adjacent-clock insertion sector at the critical logarithmic scale

Keep the original literal zero-character native map \(F=C_\tau L\), \(\tau=10^{-80}\), \(N=41^n\), full actual W6 primitive monodromies \(T_{\gamma,N}\), and unchanged canonical tent \(w\). Fix one actual hyperbolic fixed point \(p\) of \(F\), with positive unstable multiplier \(\lambda_p>5\), and let \(\omega_{N,p}\) be the unit phase of its exact W6 ground eigenvalue. No phase is reassigned. All phase comparisons below use the original fixed prequantum calibration.

There is a fixed integer \(b>0\), independent of \(N\), such that for
\[
  r=r_N=\left\lceil{\log N\over\log\lambda_p}\right\rceil+b
\]
the following selected true cross-clock sector exists. At each integer \(m\) with \(m,m+1\in I_N=[5N/4,7N/4]\cap\mathbb Z\), take \(d=m-r\) and a specified family of actual good rooted primitive period-\(d\) points \(x\) in a fixed small aperture at \(p\). Construct the exact primitive period-\(m\) shadow \(\gamma_r(x)\) of one copy of this source followed by \(r\) fixed-point dates, and the period-\(m+1\) shadow \(\gamma_{r+1}(x)\) with one more fixed-point date. For each of these two maps from the eligible rooted sources to geometric targets, the map is injective. In particular every ordered cross-clock geometric pair in this family is counted once. Write \(\beta_\gamma=\operatorname{Tr}T_{\gamma,N}\) and put
\[
 \mathcal K_N={1\over N^2}
   \sum_{\substack{m,m+1\in I_N}} w(m/N)\,m(m+1)
      \sum_{x\ {\rm eligible\ at}\ d}
          \beta_{\gamma_{r+1}(x)}\,\overline{\beta_{\gamma_r(x)}} .
 \tag{1}
\]
The factors \(m(m+1)\) include all root choices on the two actual geometric primitives.

**Theorem.** There are constants \(0<c<C<\infty\), independent of \(N\), such that eventually
\[
 c\ \le\ \operatorname{Re}\{\overline{\omega_{N,p}}\mathcal K_N\}
          \ \le\ |\mathcal K_N|\ \le\ C .
 \tag{2}
\]
More precisely the positive lower and upper scales are constant multiples of \(N\lambda_p^{-r}\), which stays in the fixed interval \([\lambda_p^{-b-1},\lambda_p^{-b}]\). This is an order-one coherent signed subtotal of the actual adjacent-clock trace product, not a modulus-only count of possible histories. It is not a bound for the whole adjacent-clock product, because all omitted pairs can cancel this sector. It is also not a same-clock pair plateau or evaluation of \(V_N\).

## 1. Eligible sources at the critical duration

Use the physical axis-normalized product chart \(\Psi_p(u,s)\) and area density \(q_p(u,s)>0\) of TRACE599/772 and `native_odd_primitive_one_step_repeat_insertion_sector.md`. On this chart the true map sends \((u,s)\) to \((\lambda_p u,\lambda_p^{-1}s)\) wherever both points stay in the chart. Fix a sufficiently small positive \(\delta_0\) and a fixed small cone width \(\zeta>0\), and set
\[
 B=\{\delta_0/\lambda_p<|u|\le\delta_0,\ |s|\le\zeta |u|\}.
\]
It has positive physical area, its piecewise smooth chart boundary has area zero, and it is a last-unstable aperture: if successive chart iterates stay in the chart, every positive iterate of a point in \(B\) has unstable label strictly larger in magnitude than its upper cutoff.

Let \(\rho_d(x)=\Lambda_{d,x}^{-1}\), the actual stability pressure-zero weight. The eligible set \(X_d\) consists of physical rooted fixed points of \(F^d\) in \(B\), with the standard goodness condition of TRACE599/768 (no two distinct cyclic offsets self-track within the fixed small cone tolerance for \(J=\lceil C_J\log N\rceil\) consecutive dates), and with **no** run of \(r\) consecutive dates in a fixed small product-chart box \(U\) about \(p\). Choose \(U\) after \(\delta_0\) so that it contains all reference-source points within twice the periodic shadowing error from the fixed point, and lies in the product chart well inside the local covariance and expansivity radius. This is possible by reducing \(\delta_0\); the periodic shadowing error is at most \(C_0\delta_0\) with a fixed constant. All subsequent local comparisons use small enough \(\delta_0,U\) that any two full matched source orbits within the resulting tolerance coincide by expansivity.

Uniformly for \(d=m-r\asymp N\), the actual positive stability-weighted periodic law has the aperture mass
\[
       \sum_{F^d x=x,\ x\in B}\rho_d(x)=|B|+o(1).
\]
This follows from the actual weighted periodic equidistribution theorem and fixed-boundary approximation; its weighted bad-self-track mass is \(O(N^{-20})\) by TRACE599/768, with \(C_J\) sufficiently large, and good sources are primitive.

The weight of a fixed run of \(r\) dates in \(U\) is at most \(C\lambda_p^{-r}+o(N^{-2})\). Indeed, start the run at zero. Exact local covariance forces its starting unstable label to obey \(|u_0|\le C_U\lambda_p^{-r+1}\) and stable label \(|s_0|\le C_U\). This fixed-chart thin rectangle has area \(O(\lambda_p^{-r})\). Majorize its indicator by a positive cutoff of the same area scale, constructed from fixed bumps dilated to width \(C_U\lambda_p^{-r+1}\); its fixed Hölder norm is polynomial in \(N\) since \(r=O(\log N)\). Actual stability-weighted periodic equidistribution for this single test gives the stated error, uniformly in \(d\asymp N\). By invariance of the periodic weighted law and a union bound, the total removed weight from the \(d\) possible run starts is \(O(d\lambda_p^{-r})+o(1)\). Now choose \(b\) sufficiently large that this bound is eventually less than \(|B|/4\). We obtain
\[
             c_B\le\sum_{x\in X_d}\rho_d(x)\le C_B
 \tag{3}
\]
uniformly on the entire band. The choice of \(b\) can be enlarged a fixed amount later, with these bounds still valid.

## 2. True primitive shadows and geometric injectivity

For \(x\in X_d\), take the cyclic reference consisting of the \(d\) consecutive dates \(x,Fx,\ldots,F^{d-1}x\), then \(r\) copies of the actual fixed point \(p\). There are exactly two small defects, \(x\to p\) and \(p\to x\); periodic shadowing produces a unique actual period-\(d+r\) orbit within \(C_0\delta_0\), with the usual two-ended exponential tracking decay away from the seam dates. This is the same fixed-map cyclic inverse and cone estimate used in TRACE594/599 and the one-step insertion theorem. For \(r+1\) the construction is identical. Both targets are primitive: any proper target period \(e\le(d+r+1)/2\) would make its first \(d-e\) dates self-track at shift \(e<d\), hence the source itself tracks two distinct cyclic offsets for \(d-e\gg J\), prohibited by goodness. This argument does not require the target period to be odd.

For a fixed inserted duration \(l=r\) or \(r+1\), suppose the same geometric target is represented by two roots with sources \(x,x'\), differing by a cyclic start shift \(v\). The two prescribed \(l\)-date fixed-point intervals must overlap. Otherwise the second sits completely in the first source track, which puts \(l\ge r\) consecutive source dates in \(U\), contrary to eligibility. Since \(l\ll d\), overlap yields a representative \(|v|<l\). Swap the two representations if necessary and consider \(0<v<l\).

At the \(d-v\) overlapping source dates, the two full source forecasts \(F^v x,x'\) track one another within twice the fixed shadowing error. The remaining \(v\) source dates of the second representation lie in the first fixed-point interval, whereas the corresponding wrapped first-source forecasts lie in the second fixed-point interval. Thus both forecasts there lie in \(U\), within the expansivity tolerance of one another. The forecasts match for a full period \(d\), so expansivity gives \(x'=F^v x\). Moreover the first \(v\) dates of \(x\) are in \(U\) (the second fixed-point interval covers them) and the endpoint \(F^v x=x'\) lies in \(B\). Exact chart covariance gives \(|u(x')|=\lambda_p^v|u(x)|>\delta_0\), impossible because both endpoints lie in the last-unstable aperture. Therefore \(v=0\) and \(x'=x\). This establishes geometric injection separately at durations \(r,r+1\), not merely at a fixed root. In particular the ordered pair in (1) is unique for each eligible source; the conventional \(m,m+1\) root multiplicities are justified.

## 3. Physical action difference at adjacent insertion lengths

We spell out the critical action estimate. Use the actual fixed prequantum lift calibrated in TRACE765/768, with action in turns \(A_x\) for the primitive source and \(A_p\) at the fixed point. The true local isolated \(l\)-step splice into the source at \(x=\Psi_p(u,s)\) begins at \(y_l=\Psi_p(u/\lambda_p^l,s)\) and ends at \(F^l y_l=\Psi_p(u,s/\lambda_p^l)\). These are respectively on the local unstable and stable leaves of \(x\). Along the inserted fixed-point segment the exact local covariance keeps the full splice inside the chart: its unstable coordinate grows toward \(u\) and its stable coordinate shrinks from \(s\). The past and future source tracking errors decay geometrically.

The two-seam ribbon calculation of TRACE1137/1141 gives in this one-copy case
\[
 A_{\gamma_l(x)}=A_x+l A_p+\Delta_l(x)+O((d+l)e^{-c_0d})\pmod1,
 \qquad
 \Delta_l(x)=\pm\int_{u/\lambda_p^l}^{u}\int_0^s q_p(v,t)\,dt\,dv .
 \tag{4}
\]
Here is why that calculation applies with one copy and growing \(l=O(\log N)\), rather than assuming a second tour of the source. The direct seam connector pair \(x\leftrightarrow p\) is inverse, so the cyclic reference holonomy is the single source holonomy times the \(l\)-fold fixed-point holonomy. Compare the finite shadow to the two-sided isolated splice on the inserted segment and both adjacent source collars of length \(\lfloor d/2\rfloor\) (the two collars share at most one source endpoint). Apply the two-ended cone estimate on the interior segment consisting of the insertion and adjacent collars of length \(\lfloor d/3\rfloor\), thereby obtaining \(O(e^{-c_0d})\) uniform difference, using the \(d/6-O(1)\) buffers. Outside those interior collars, both individual tracking errors against the uninterrupted source are already exponentially small, and all remaining tracking tails contribute \(O((d+l)e^{-c_0d})\) to the ribbon area. Choose unstable leaf connectors along the past source tail and stable leaf connectors along the future source tail; the original lift preserves the connection, so changing connectors telescopes and the vanishing tails remove endpoint terms. Through the inserted segment use \(p\to y_l\) along the unstable axis followed by the vertical segment, and transport this connector by the true \(F\) at every inserted date. Inner ribbons vanish. The two remaining seam ribbons form the product-chart rectangle with horizontal limits \(u/\lambda_p^l,u\) and vertical limits \(0,s\), giving precisely (4). This is the same actual rectangle as in the variable-loop theorem, with the fixed point iterated \(l\) times instead of a primitive loop of duration \(l\). The comparison of finite and isolated shadows uses only the single long source collar on each side, available in the one-copy cyclic reference because \(l\ll d\). All winding and calibration phases of the true source and fixed-point segments are retained by the connection argument.

Subtract (4) at \(l=r+1,r\). The source action cancels exactly, and
\[
 |\Delta_{r+1}(x)-\Delta_r(x)|
      \le C_{B,p}\lambda_p^{-r},
 \tag{5}
\]
by integrating the bounded density over the narrow difference strip. This is the physical reason for the critical length scale; a bound on the unrelated action values at each target would not suffice.

Use now the full original W6 monodromy. TRACE1221 equations (2)–(3) give \(\beta_{\gamma}=\alpha_{\gamma,N}(1+O(.175)^{m_\gamma})\), with \(\alpha\) the actual W6 ground scalar, and \(|\alpha_{\gamma,N}|=\Lambda_\gamma^{-1/2}\exp(O(m_\gamma/N^2))\). The exact common per-step scalar and winding phase convention is that of TRACE1221 §4. The smooth real angular representative \(I_h\) of the quantum ground correction, \(h=(2\pi N)^{-1}\), has fixed positive Hölder norm \(O(h)\), by `native_true_w6_all_polynomial_intensity_measurements.md` §1 (crediting TRACE629). Its periodic sum for each shadow differs from the sum on the cyclic reference by \(O(h)\), since the tracking errors have two geometric tails on both the source and inserted segment, summable after a fixed positive Hölder power. The periodic reference difference at adjacent durations is exactly \(I_h(p)\). Thus \(\omega_{N,p}\), the actual fixed-point ground phase, removes precisely the common per-step and fixed-point action/quantum phase in the ratio of target ground scalars. The residual unit phase of \(\overline{\omega_{N,p}}\beta_{\gamma_{r+1}}\overline{\beta_{\gamma_r}}\) has argument, modulo \(2\pi\), bounded by
\[
 C N\lambda_p^{-r}+O(h)+O(N(d+r)e^{-c_0d}),
 \tag{6}
\]
with exponentially small relative transverse errors in the full primitive traces. Increase \(b\) further to make the fixed first bound at most \(1/10\). The latter two tend to zero uniformly in the chosen band.

For the magnitude, the true unstable logarithm \(\phi\) is Hölder, and the same summable tracking tails give
\[
 \log\Lambda_{\gamma_l}=\log\Lambda_x+l\log\lambda_p+O(1)
\]
uniformly for both lengths. The original ground modulus bound then yields
\[
 |\beta_{\gamma_{r+1}}\beta_{\gamma_r}|
      \asymp \rho_d(x)\lambda_p^{-r-1/2},
 \qquad
 \operatorname{Re}(\overline{\omega_{N,p}}\,
       \beta_{\gamma_{r+1}}\overline{\beta_{\gamma_r}})
      \ge c\,\rho_d(x)\lambda_p^{-r-1/2}.
 \tag{7}
\]
No equality of exact and corrected phases is assumed; the bound uses the literal W6 angular representative. Notice that one-copy insertion is essential to obtain the pressure-zero weight \(\rho_d\) for the **paired** product, rather than the square of that weight.

Sum (7) over the actual eligible source roots using (3). For \(m,m+1\in I_N\) the ratio \(m(m+1)/N^2\) is bounded above and below by positive constants, and the nonnegative tent has discrete sum comparable to \(N\) even after omitting the end clock. Consequently (1) lies between the asserted positive lower and absolute upper constants times \(N\lambda_p^{-r}\); by the definition of \(r\), this proves (2).

## Boundary and relation to prior work

The previous insertion shore theorem treats two tours of a long primitive source and an independent true short loop, giving same-clock signed deletion. This theorem uses one source tour, repeated dates of one true fixed point, and the *difference of adjacent insertion actions*. The phase residual is at the critical physical scale because the actual local area strip decreases as \(\lambda_p^{-r}\), and the source weights for the cross product have pressure zero. The new evaluated object is a selected cross-clock signed subtotal of order one with a specified phase, including geometric injection and no extra random parameter. Neither the full adjacent-clock trace correlation nor the same-clock signed complement is evaluated; a cancellation of this positive rotated subtotal against the remaining cross-clock pairs is not excluded.

