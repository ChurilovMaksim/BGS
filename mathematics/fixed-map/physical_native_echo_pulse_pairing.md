# Cross-label tests on the actual chord-echo critical manifold: failure of cyclic reroot and interior pulse pairing

Registered scope: **BGS-TRACE-940**.

Uses the [native winding Poisson representation and phase-space stationary chart](physical_native_bulk_stationary_alias.md). Fixed literal original map, actual continuous open-winding stationary echo, precise natural phase-space mark. Two natural reroot transformations do not pair saddles. A bounded interior winding pulse DOES give an exact cross-displacement pairing and can be coupled to a small integer chord step to pair different chords, with a precise action relation. This is not a pressure-scale sum or a local asymptotic remainder claimed summable over all labels.

Write \(G=\widetilde F_\tau^m\) and \(A=L^m-I\). An echo saddle for \((w,k)\), where \(w,k\in\mathbb Z^2\), is \(n\) with \(x=x(n),\,y=x(n+w),\,\delta=y-x=-Jk/N\) and \(G(y)-G(x)-\delta=w\). For each v in the admitted open bulk set use a fixed scaled square in real winding coordinates from the previous note, whose gradient image contains a uniform disk of radius \(c\tau\) and inverse Jacobian \(O(\tau^{-1})\). Restrict aliases to a fixed smaller disk with room in the chart. Retain the **strong** complementary mark guard: n away from \(\mathbb Z^2\) by \(C r_N\) for the relative origins with internal seam, and the actual early-date gaps \(x_0-y_j,\ y_0-x_j\) far from integer for all no-seam \(0\le j\le g\), \(r_N=N^{-1/4}\). This discards \(o((N\tau)^2)\) aliases per admitted v as in that proof (multiply constants if needed). No arbitrary extra geometric selector is assumed invariant.

## 1. Why true or bare cyclic reroot does not give a bulk stationary pairing

For the REAL open-winding extension, simultaneously advance endpoints \(x'= \widetilde F_\tau(x),\,y'=\widetilde F_\tau(y)\). Let \(z=G(x)=x+n\), \(g_\tau=\widetilde F_\tau-L\) periodic. Exact commutation and integer w give
\[
 \delta'=L\delta+\Delta_\delta g_\tau(x),\qquad
 G(y')-G(x')-\delta'=L w+\Delta_\delta g_\tau(z)-\Delta_\delta g_\tau(x).
\]
The right-side correction to the candidate integer winding is generally nonzero. It is not a contradiction to exact integer-root rerooting: when n is integer, the increments at z and x coincide, whereas real Poisson saddles typically have fractional n. On earlier bulk saddle pads, choose an open v subpad and X,Y pads satisfying \(\Delta_v g_1(Y)\ne\Delta_v g_1(X)\), where \(g_\tau=\tau g_1+O(\tau^2)\). This can be done without losing the previous strict Jacobian pads: the literal \((7,1)\) mode makes \(\Delta_v g_1\) nonconstant analytic for open v, so it cannot be the same constant on two arbitrary open pads. Shrink pads around one witnessing choice. The actual endpoints satisfy \(x=X+O(\tau),z=Y+O(\tau),\delta=v+O(\tau)\), uniformly m by periodic Green. Thus this correction has norm \(\ge c\tau\) and \(<1/2\), uniformly on those pads for the literal fixed tiny coupling (choose a concrete literal coefficient witness, then the same \(10^{30}\tau^2\) error bound is far below the witness; see the quantitative refinement below if a generic small open lower bound is used). In particular true reroot fails the integer deck condition independently of whether it happens to land in the quantum chord grid. Rounding the chord and changing ALL the four physical endpoints by \(O(N^{-1})\) cannot repair a fixed \(c\tau\) defect.

There is a separate exact formula for the bare integer reindex \((n,w,k)\mapsto(Ln,Lw,L^{-T}k)\), which preserves the allowable labels and the linear alias pairing. Up to the bare multiplier whose exponential at the actual odd N is one, its action defect is
\[
 \mathcal D^\tau_{Lw}(L n)-\mathcal D^\tau_w(n)
   =\frac{\tau}{2\pi}\,[\Delta_{Lv}a(LY)-\Delta_{Lv}a(LX)]
     +O_{C^1_{\rm sc}}(\tau^2),\quad X=A^{-1}n,\ Y=L^mX .
\]
Here a is the literal ordinary Weyl kick symbol, and the scaled coordinates vary \(X_s,Y_u\), so X and Y have the same meaning as in the stationary-disk construction. Proof of the uniform expansion: the HJ envelope at fixed real winding gives \(\partial_\tau\Phi_\tau(n)=(2\pi)^{-1}\sum_{j=1}^m a(\widetilde F_\tau^j x(n))\). Compare the true open orbit for \(Ln\) to the once-shifted open orbit for n. Their seam mismatch is \(\Delta_n g_\tau(x(n))=O(\tau)\), with \(O(\tau)\) first scaled derivatives. The difference of the two sequences satisfies the same cyclic difference inverse with one extra seam jump, and a small Lipschitz perturbation. Use an exponential weight \(e^{\gamma\,\mathrm{dist}_m(t,0)}\), \(\gamma<\log\lambda\), to bound the actual correction and its first scaled derivatives by \(C\tau e^{-\gamma\,\mathrm{dist}_m(t,0)}\). Thus the difference of the two a-sums is their one-date endpoint difference \(a(\widetilde F_\tau^{m+1}x)-a(\widetilde F_\tau x)\) plus \(O_{C^1_{\rm sc}}(\tau)\). The endpoints and their scaled derivatives differ from bare by \(O(\tau)\), so integrate to the endpoint expression. Then difference for n+w versus n and use \(L^m v\equiv v\) mod integers. Bare reindex has identical gradient by symplectic covariance, hence only a constant; its exponent is one by exact bare root cyclic invariance at integer n.

The literal \((7,1)\) Fourier mode makes the stable derivative of \(\Delta_{Lv} a(LX)\) nontrivial. On suitably chosen derivative subpads it is bounded away from zero, while the s derivative of the Y part is \(O(\lambda^{-m})\). Therefore the bare-reindexed saddle has pulled-back gradient residual \(\gtrsim N\tau\), not zero; a scaled coordinate move of \(O(N^{-1})\) changes that residual by only \(O(\tau)\). To make quantitative the two subpad nonvanishing choices without relying on an arbitrarily tiny open lower bound, note all first-order witness functions just used are fixed trigonometric polynomials in the finitely many variables of X,Y,v, whose degree and coefficients are explicitly bounded and nonzero. They cannot vanish on a preassigned open derivative pad. One can either give the finite exact pad evaluation, or choose pads first where all strict inequalities coexist and then take literal-time dominance using a nonzero lower bound verified there. The structural equalities and generic first-order nonzero defects above are exact independently; a uniform quantitative positive-density REAL-time obstruction needs this last margin, whereas the pulse result below has no such requirement.

## 2. Interior pulse retains echo stationarity and the actual natural-complement guard

Fix a nonzero bounded pure momentum \(\rho\in\mathbb Z^2\) (e.g. \((0,1)\)), and \(t_0\in[m/3,2m/3]\). Put
\[
 u=L^{m-t_0}\rho\in\mathbb Z^2,\qquad
 \eta_0=A^{-1}u,\qquad w'=w+u .
\]
Then \(\eta_0\ne0\) and \(|\eta_0|\le C e^{-c m}\), so it is nonzero modulo the integer lattice for large m. Thus these are genuinely different relative displacement labels. At frame \(t_0\) the displacement has winding \(\rho\bmod A\mathbb Z^2\). The bare sequence \(L^t\eta_0\) differs by an integer sequence from the localized real periodic solution \(\eta_t\) of \(\eta_{t+1}-L\eta_t=-\rho\,1_{t=t_0-1}\), which has the identical \(\eta_0\) and bound \(C e^{-\gamma\,\mathrm{dist}_m(t,t_0)}\). The difference integer sequence is obtained by propagating the single integer jump; at date m it equals u. The physical interpolation for \(y(n+w')\) differs from that for \(y(n+w)\) by this bare shift and a correction solving the same cyclic inverse equation with forcing \(g_\tau(b_t+\eta_t+\zeta_t+\xi_t)-g_\tau(b_t+\zeta_t)\). Integer decks disappear by periodicity. Weighted Green gives \(|\xi_t|\le C\tau e^{-\gamma\,\mathrm{dist}_m(t,t_0)}\), uniformly over n. For first scaled derivatives, difference forcing adds \((Dg_\tau(\cdots)-Dg_\tau(\cdots))\partial(b_t+\zeta_t)\), localized by \(\eta_t+\xi_t\) and uniformly bounded reference derivatives. The same weighted contraction gives the identical decay after differentiating. Consequently
\[
 \|\nabla_n\mathcal D_{w'}-\nabla_n\mathcal D_w\|_{C^1_{\rm sc}}
 =\|J[y(n+w')-y(n+w)]\|_{C^1_{\rm sc}}\le C e^{-c m}.
\]
All endpoint differences are in the real small lifts chosen by u. The old exact saddle at k/N in the inner disk has a UNIQUE paired new saddle \(n'\) for the SAME k in the same chart, by the quantitative inverse argument, with \(n'-n=O(\tau^{-1}e^{-cm})\). Restrict to a common inner chart and reverse by \(-u\) to get an injective pairing. These are not two descriptions of the same echo path; w and physical interior shifted y are different.

More generally take any fixed integer \(b\ne0\) and pair \((w,k)\) with \((w+u,k+b)\) in the interior disk. The actual inverse gives \(n'-n=O((|b|/N+e^{-cm})/\tau)\). This is a genuine cross-CHORD pairing (\(\delta'=\delta-Jb/N\)) as well as a different displacement; even \(|b|=o(N\tau r_N)\) keeps the following guard. For the natural phase-space mark, seam origins depend on n at the shared \(Cr_N\) margin from integer. No-seam origins use only EARLY \(x_0-y_j\) and its mirror \(j\le g\), none of which are altered by the midpoint pulse except exponentially; the \(O((|b|/N+e^{-cm})/\tau)=o(r_N)\) motion of n is uniformly Lipschitz on early trajectories. Thus both mark values remain \(O(e^{-c\sqrt N})\), no matter what the physical tracks look like at the midpoint. This is specific to the earlier retained guard; an arbitrary hard added selector need not be invariant. For the finite named displacement lists, restrict both v,v+eta to be outside: translation permutes \(G_m\), so the loss of that many labels is still negligible in positive-density label count, NOT a signed removal statement.

## 3. Exact paired phase representation and amplitude control

Use \(\mathcal P_w(k)=N\mathcal D_w(n_w(k))-k\cdot n_w(k)\) on the local continuous inverse branch with k measured in integer-frequency units. For fixed k the phase difference with the pulse is
\[
 \mathcal P_{w+u}(k)-\mathcal P_w(k)
  =N[\mathcal D_{w+u}(n)-\mathcal D_w(n)]+O(\mathrm{poly}(N)e^{-cm}).
\]
The error is from the exponentially small true saddle shift and bounded phase gradients. The derivative in n of the bracket is exponentially small uniformly (same pulse estimate above), so replace real n by its closest integer winding \(n_0\), moving only O(1); phase error remains \(\mathrm{poly}(N)e^{-cm}\), not a polynomial stationary-phase approximation. At integer \(n_0\), the bracket gives exactly the odd-signed one-pulse angle between the two TRUE periodic roots labelled \(n_0+w\) and \(n_0+w+u\), since the extra \(-u_p n_{0,q}\) is integer. Re-root at \(t_0\), where \(L^{t_0}u\equiv\rho\bmod A\mathbb Z^2\), and apply the actual single-pulse phasor in TRACE-896 §§Exact phasors and composition (equivalently the unit momentum carrier source). For pure momentum \(\rho\) its fixed \((-1)^{\rho_q\rho_p}\) is one. That gives the real carrier \(B_\rho\) at the re-rooted actual orbit, with the finite-to-infinite action correction exponentially small, keeping true odd deck angle. Use just its action phase, not its finite imaginary amplitude ratio. Since \(n_0-n=O(1)\), real winding interpolation differences at the middle date are exponentially small: bare \(L^{t_0} A^{-1}(n_0-n)\) has both expanding/or contracting endpoint decays, and the actual Green difference inherits the sum of those weights. Thus the same carrier can be evaluated at the real paired echo y at \(t_0\), with compatible lifts and \(\mathrm{poly}(N)e^{-cm}\) phase error. This gives
\[
 e^{2\pi i[\mathcal P_{w+u}(k)-\mathcal P_w(k)]}
 =e^{2\pi iN B_\rho(y_{t_0})}\bigl(1+O(\mathrm{poly}(N)e^{-cm})\bigr).
\]
The carrier's fixed finite derivatives at the unit pulse, and action parity, are from the audited source; no Taylor expansion in \(N\tau\). For a different chord k+b retain the EXACT Legendre integral
\[
 \mathcal P_{w+u}(k+b)-\mathcal P_{w+u}(k)
   =-\int_0^1 b\cdot n_{w+u}(k+t b)\,dt .
\]
Its leading form \(-b\cdot n+O(|b|^2/(N\tau)+|b|\tau^{-1}e^{-cm})\) is only a local interpretation; do not throw that polynomial error under the exponential label census.

The paired Hessians in physical n coordinates are exponentially close at fixed k, since the gradient difference and derivatives are; at k+b the relative error is \(O(|b|/(N\tau)+e^{-cm}/\tau)\), from \(D_n^2 x=O(\tau)\) uniformly by differentiating the actual Green equation. Thus the signature is unchanged on an inner nondegenerate branch, and the stationary half-density ratio follows this bound. For the true interpolated ground factors themselves, the y paths differ only in a geometric-near-\(t_0\) tail (and for k+b small endpoint changes); the x changes are at endpoint tails. Therefore the classical amplitude ratio is \(\exp(O(\|\phi-H\|_{\rm Lip}))\), and the actual \(q_h\) difference in the phase is \(O(h)\) using its \(O(h)C^\sigma\) norm; both bounded uniformly across fixed macro times. No sum of unproved uniform stationary phase remainder terms is being claimed.

## 4. What these transformations do not buy at positive pressure

The leading B carrier is essentially constant across all k of the same stationary disk and displacement: varying n by a bounded amount moves the middle y-date only \(e^{-cm}\). Adjacent aliases therefore do not sample its phase independently; the extra exact chord phase in §3 is instead governed by \(-n\). A polynomial block of chord shifts may cancel when n is not near integer, but a second Poisson stationary calculation returns the original integer winding constraint. It cannot certify full raw pressure cancellation.

Several pulses supported in the interior share the identical endpoint localization (weighted Green, summing distant forcing), so for bounded menus and sufficiently separated times the exact label shifts are translations and the shared inner-disk/guard mechanism persists up to exp-small endpoint changes. This does not turn translations into commuting involutions or supply disjoint binary sheets: all averaging is to be done over actual finite displacement labels, with exact support on the admitted set, and only the stated mask. An \(O(\log N)\)-separated bounded pulse family can have only \(O(m/\log N)\) such sites; even a fixed relative cancellation factor at every site saves only \(\exp(-c m/\log N)\), not against \(e^{2Pm}\). Variable polynomial pulse menus require exact real phase/carry conditions, not just the first jet: under the usual sufficient weak-interaction guard \(N M^2\lambda_*^{-L}\ll1\) for pulses of size M separated by L, \(r\le m/L\), a pure momentum menu of \(O(M)\) possibilities can save at best \(\frac12r\log M\) by a square-root-type local norm, and \(r\log M\le(\tfrac12\log\lambda_*+o(1))m\) in this scheme. These are limitations of the near-independent scheme, not bounds on the true dense coupled signed transfer. Exact complex transfer of overlapping pulse interactions or a different signed echo relation is still needed for a full pressure gain, canonical \(-4/3\), or BGS.

## 5. Quantitative literal witness for the two reroot failures

All three required directional witnesses and both defects occur simultaneously, with large margin, at \(v_*=(1/2,0),\,X_*=(1/4,1/4),\,Y_*=0\), then on fixed open subpads. The center v may be torsion; positive-density actual labels in its open neighborhood are not, after the same named exclusions. At this v, \(Lv\equiv v\) and \(L^2X_*\equiv X_*\) mod integers. Differentiate the literal symbol printed in FM-001 in angular variables \(u=2\pi q,\ p_\angle=2\pi p\). In the tuple \((a_u,a_{p_\angle},a_{uu},a_{u p_\angle},a_{p_\angle p_\angle})\), the exact \(10^3\) multiples of the half-q difference at \(LX_*,L^2 X_*,LY_*\) are, respectively,
\[
 (12528,0,260,96,0),\qquad
 (-12528,0,-260,-96,0),\qquad
 (0,0,87824,0,0).
\]
These integers use only \(\sin,\cos\) of multiples of \(\pi/2\), \(\cos\alpha=-3/5,\sin\alpha=4/5\), and the derivatives of \(r=(1-\cos7u)(1+\cos u)\). Thus \(\Delta_v g_1(X_*)=(0,12.528)\), \(\Delta_v g_1(Y_*)=0\). Also
\(\partial_{e_s}[\Delta_{Lv}a(LX_*)]=2\pi\lambda^{-1}\sqrt2\,12.528>19\).
The prior scaled derivative disk is valid at these same points, since the finite Fourier response is now geometrically two-periodic:
\[
 \partial_{e_s}\Delta_v G_u(X_*)=
  -\frac{\lambda^{-1}}{1+\lambda^{-2}}\,\pi\lambda^{-1}
       (.260\sqrt2+.192)\in(-.051,-.049),
\quad
 \partial_{e_u}\Delta_v G_s(Y_*)=
  -\frac{\pi\sqrt2\,87.824}{1-\lambda^{-2}}\in(-404,-400).
\]
So fixed open pads retain robust constants for the actual tiny specified \(\tau\), not merely a generic limit as \(\tau\to0\). Bare mixing provides a scaled square simultaneously entering both pads for every sufficiently long m. The literal open-winding stationary-disk construction, including phase-space mark guard removal, thus applies to these quantitative reroot-failure pads.
