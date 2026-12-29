# Complete balanced first-return bounds at three finite levels of the fixed map

**Claim:** BGS-TRACE-1017.

We study the literal zero-character propagator \(U_N=e^{iN10^{-80}A_N}M_N\) for \(N=41^n\), \(n=30,31,32\), of [FM-001](fixed_model_symmetry_theorem.md). All statements are finite. The balanced scalar renewal is a rank-one compression of \(\operatorname{Ad} U_N\) by the unit vector flat in a Hilbert–Schmidt orthonormal eigenoperator basis. Its raw statistic is exactly the original canonical form-factor band. Its nonlinear expansion is not identified with a primitive matrix renewal or with the average nonlinear response of the physical position channels.

## Result and normalization

Write \(e^{i\theta_a}\) for the actual eigenvalues, with angles in radians. Put
\[
\nu=N^{-2}\sum_{a,b}\delta_{\theta_a-\theta_b},\quad
k_\theta(z)=\frac{ze^{i\theta}}{1-ze^{i\theta}},\quad
C=1+\int k_\theta\,d\nu,\quad H=1-C^{-1},\quad
\mathcal R(C)=C-2+C^{-1}.
\]
The gap measure is even and is the true ordered-label probability. By [TRACE-1005](native_projective_phase_independence.md) its stationary mass is precisely \(1/N\). We keep every angular contact and every positive contact length. Define \(\Phi f=\sum_{m\ge1} w(m/N)[z^m]f\) with \(w(t)=(4-16|t-3/2|)_+^2\), and \(\operatorname{tr}_N=N^{-1}\operatorname{Tr}\). Then \(\Phi(C-1)=V_N=\sum_m w(m/N)|\operatorname{tr}_N U_N^m|^2\) and \(\Phi\mathcal R(C)=V_N-\Phi H\). Put \(C_{\rm st}=1+N^{-1} k_0\). The exact difference \(\Phi[\mathcal R(C)-\mathcal R(C_{\rm st})]\) retains all tested nonlinear terms with at least one true nonzero angular contact, including arbitrary other contacts. This follows coefficientwise by expanding \(\mathcal R(C)=\sum_{\ell\ge2}H^\ell\) and the original contact coefficients inside \(H\).

The following inequalities are strict:
\[
\begin{array}{c|c|c|c}
 n&\Phi H\text{ (upper)}&\Phi\mathcal R(C)\text{ (lower)}
 &\Phi[\mathcal R(C)-\mathcal R(C_{\rm st})]\text{ (lower)}\\\hline
30&0.00874&21.718&19.638\\
31&2.459&19.265&17.185\\
32&13.728&7.4149&5.3349
\end{array}
\]
The first two first-return bounds are absolute-value bounds. The \(n=32\) bound in the table is a signed upper; separately \(|\Phi H|<14.57\). No sign of any individual nonzero angular mark, angular aperture or other partition is asserted; in particular this is not a selected core-plus-far or central negative-lobe theorem. The raw comparison is unchanged, and there is no \(n\ge33\), uniform-tower or limiting conclusion.

Two general identities enter. Accretivity \(\Re C\ge1/2\) gives \(|H|\le1\) on the disk, with all real test values by symmetry of \(\nu\). Off the finitely many original poles the boundary satisfies \(\Re C=1/2\); \(C^{-1}\) extends continuously by zero at those poles. For \(F_N(\alpha)=\sum_m w(m/N)e^{-im\alpha}\), the exact original tent bound \(\int |F_N|\,d\alpha/(2\pi)\le16\) is [TRACE-1013](native_finite_microscopic_count_and_selected_near_through32.md). We use either the boundary pairing with this polynomial or the same pairing at radius \(r<1\) with \(r^{-m}\) inserted in each test coefficient; the latter does not alter any tested date.

## 1. Low-level comparison of the entire true inverse (\(n=30,31\))

Let \(p=41\), \(T=5N/p\) and \(\lambda=2\pi N/T=82\pi/5\). The literal coordinate and angular transfer in [TRACE-997](native_multicut_fixed_angular_transport_through32.md), with [TRACE-807](physical_native_41_cayley_spectral_barriers.md) and TRACE-1013, matches each actual label to a bare phase node \(j/T\) in turns after a common alignment. The exact bare multiplicity is \(d_j=8\sum_{k<n}\mathbf1_{p^k\mid j}+\mathbf1_{j=0}\). If \(q_a=T\) times the circular matched displacement in turns, then
\[
 N^{-1}\sum_a q_a<c_n,\qquad
 (c_{30},c_{31},c_{32})=(1345/10^{12},353/10^9,965/10^7).
\]
The transport is an actual label permutation, since the finite equal-label coupling can be minimized at a permutation. Only distances and actual assigned labels are used; neither gaps nor multiplicities of actual eigenvalues are replaced by their bare counterparts.

Let \(C_B\) denote the separate bare comparison contact. On \(r=e^{-1/N}\) we show
\[
 \sup_{|z|=r}|C-C_B|\le\delta_n,\qquad
 \delta_n=(21/5)\lambda(8n+1)c_n.                                  \tag{1}
\]
Diagonal pairs cancel exactly. Assign each unordered distinct pair to its larger displaced endpoint, with a fixed tie rule. If \(q\) is that endpoint's displacement, the gap moves along an arc of length at most \(h/N\), \(h=2\lambda q\), because the common alignment drops out. With \(u\) the scaled principal distance of its bare gap after the contour angle shift, the path distance is at least \((u-h)_+\). The chord inequality gives for the normalized change at one bare center the upper
\[
 \frac{|\Delta k|}{N}\le
 \min\{2.01,\ h/[.99+.4(u-h)_+^2]\}.
\]
Indeed \(k'_\theta=ize^{i\theta}(1-ze^{i\theta})^{-2}\), \(N(1-r)>.999\), and \(4r/\pi^2>.4\) at these dimensions. In a row at fixed endpoint, the centers have spacing \(\lambda\) in scaled angle. For \(h\le\lambda/4\), the closest center costs at most \(h/.99\); the remaining two signed rays cost at most \(5h\lambda^{-2}\sum_{j\ge1}(j-.75)^{-2}\le100h/\lambda^2\). For \(h\ge\lambda/4\), at most \(2h/\lambda+3\) centers have \(u\le h+\lambda\), each costing at most \(2.01\), and the rest cost at most \(10h/\lambda^2\). Extending the positive ray bounds to infinity is harmless on the circle. Since \(\lambda>51\), both totals are below \(1.05h\). Multiply by \(d_{\max}\le8n+1\), sum charged endpoints and BOTH ordered orientations, and divide by \(N\) when converting \(|\Delta k|/N\) to \(N^{-2}\) pair probability. This proves (1).

The exact bare Fourier coefficients are \(p^{-2j}\) at the first divisible layer \(T/p^j\), \(j=0,\dots,n-1\), and \(N^{-2}\) when no layer divides. This follows by summing the displayed \(d_j\) on the cyclic grid. They are \(T\)-periodic, so
\[
 C_B=\frac{1+P}{1-z^T},\qquad G_B=C_B^{-1}=\frac{1-z^T}{1+P},\qquad
 H_B=\frac{P+z^T}{1+P}.
\]
Here \(P\) has nonnegative coefficients in degrees \(1,\ldots,T-1\). The exact multiplicity sum \(\sum_j d_j^2=(42N-37)/5\) gives \(P(1)=T(42N-37)/(5N^2)-1<1/41\). Hence for \(z=e^{-(1+iy)/N}\),
\[
 |G_B|\le \min(97/50,\sqrt{1+y^2}/8).
\]
For the first bound use \((1+e^{-5/41})41/40<97/50\); for the second use \(|1-e^{-(1+iy)5/41}|\le (5/41)|1+iy|\). Terms through \(\ell=9\) of \((P+z^T)\sum_{\ell\ge0}(-P)^\ell\) have all dates at most \(10T<5N/4\), so
\[
 |\Phi H_B|\le16(1+1/41)\sum_{\ell\ge10}41^{-\ell}<10^{-13}.
\]
The actual contact is never truncated. Its exact resolvent identity with the bare comparison yields
\[
 |H-H_B|\le\frac{\delta_n}{1-(97/50)\delta_n}|G_B|^2.                \tag{2}
\]

Here is the directed whole-circle bound used with (2). The compensated scaled test is \(W_{N,1}(y)=N^{-1}\sum_m w(m/N)e^{m/N}e^{imy/N}\), with reflection supplying the negative half. On \(0\le y\le10^6\) it satisfies
\[
 |W_{N,1}(y)|\le \min\{16,\ 1153/(1+y^2)+4801/(1+y^2)^{3/2}\}.
\]
Indeed the continuum transform of \(w(t)e^t\) here is
\(e^{3(1+iy)/2}[-256/(1+iy)^2+1024\sinh((1+iy)/4)/(1+iy)^3]\). Bounds \(e^{3/2}<4.5\), \(\cosh(1/4)<1.04\) give the two constants with slack; the finite error is at most \((208+16y)/N\) by variation, smaller than the spare \(1/(1+y^2)\) at the finite \(N\) in this section. The height bound follows from \(e^{7/4}<6\) and \(N^{-1}\sum w\le8/3\). On the entire scaled circle two finite differences and the chord bound give \(|W_{N,1}|\le8750/y^2\) for \(y\ne0\): the derivative of \(w e^t\) has variation at most \(e^{7/4}(512+64+8/3)\).

On \([0,50]\) use \(G_B^2\) in absolute value bounded by
\[
 (41/40)^2[(1-r_T)^2+4r_T\sin^2(\kappa y/2)],\qquad
 \kappa=5/41,\quad .885<r_T=e^{-\kappa}<.886,
\]
as well as the squares of the two prior bounds. The exact quadrature uses interval length \(1/20\), a decreasing left envelope for \(W_{N,1}\), and a right-directed sine bound (left sine Taylor through degree nine plus Lipschitz increase \(1/328\), then cap at 1). On \([50,10^6]\) the clock envelope is bounded by \(f(y)=1153/y^2+4801/y^3\). Extend the resulting nonnegative multiplier \((41/40)^2 f(y)[1+r_T^2-2r_T\cos(\kappa y)]\) from 50 to infinity. The boundary signs \(\sin(50\kappa)\le0,\cos(50\kappa)\ge0\) and two integrations by parts give \(\int_{50}^\infty f(y)\cos(\kappa y)\,dy\ge-|f'(50)|/\kappa^2\). Finally the true interval \(y>10^6\) costs less than .04 before division by \(\pi\), using \(8750/y^2\) and \((97/50)^2\). These estimates and the rational replay give
\[
 J=\frac1{2\pi}\int_{-\pi N}^{\pi N}|W_{N,1}(y)|\,|G_B|^2dy<124.417.
\]
Combining (1)–(2) with the actual compensated pairing yields the absolute bounds in the first two table rows. The comparison estimate is on the full actual inverse; there is no bare term silently removed from the tested chronology.

## 2. Two disjoint upper gains on the actual \(n=32\) boundary

The raw count and signed tests here use only two data from the literal \(n=32\) gap measure in scaled angles \(u=N\theta\): with \(\mu=N\nu\),
\[
 \mu(|u|\le .1)>7.1329,\qquad
 \mu(\pi/3\le |u|\le\pi)<.174282.                                  \tag{3}
\]
The first is TRACE-1013 including the stationary one, and the second is proved in the appendix below. We also use the TRACE-1013 true all-angle tail \(\int_{|u|\ge R}u^{-2}d\mu\le35/R^2+1.4/R\) at \(R=10^6\). The weighted upper bound in this section is on the full actual first return, not on the raw marked data in (3).

### 2.1. Signed boundary gain on a finite arc

At \(z=e^{-iy/N}\) the actual boundary has \(C=1/2+iY(y)\) off poles. Exact reflection gives paired integrand
\[
 \frac{\sin(y/N)}{2N[\cos(y/N)-\cos(u/N)]}\,d\mu(u)
\]
for \(Y(y)\); its unpaired integrand is \((2N)^{-1}\cot((u-y)/(2N))\). Work on \(I=[1.05,2.8]\). The true tiny core has contribution at most \(-7.125/y\) by (3), comparing the paired kernel to \(u=0\) and using \(t\cot t\ge.999\) for \(t=y/(2N)\). The rest of \(|u|<\pi/3\) is nonpositive.

In the two-sided first lobe the negative unpaired angles are nonpositive. On its positive half replace the cotangent kernel by \(1/(u-y)\) at cost \(<10^{-6}\) in total (\(|\cot t-1/t|\le2|t|\) at these tiny arguments). For \(F(y)=\sum_j \mu_j/(u_j-y)\) over the positive actual poles, the set \(F>.7\) has length \(\sum_j\mu_j/.7<.087141/.7\). To see this exact real-line identity, merge equal poles; positive residues and monotonicity on the pole intervals give one root of \(F=.7\) before each next pole. Clearing denominators and comparing the coefficient of degree one below the top yields the sum of those interval lengths. Points at poles themselves do not affect length.

Every \(|u|>\pi\) is included in the following upper estimate, so this is not a selected near-contact computation. The true weighted mass \(\int u^{-2}d\mu\) of same-center pairs there is bounded by \(2\lambda(8n+1)c_n/\pi^3<.083\), since \(|u|\le\lambda(q_a+q_b)\). For different matched centers at cyclic distance \(D\) with \(|u|<\lambda D/2\), charge the larger endpoint \(q>D/4\); at most \(8q\) signed centers, multiplicity \(\le257\), and two orientations give \(16(257)c_{32}/\pi^2<.041\). Remaining cross-center pairs have \(|u|\ge\lambda D/2>25\); the signed-offset Cauchy bound \(\sum_j d_jd_{j+l}/N\le8.401\) and both signs give \(8\,(8.401)\lambda^{-2}\sum_{D\ge1}D^{-2}<.043\). Through \(10^6\), exact sine products bound the paired kernel by \(1.001y/(u^2-y^2)\). Beyond \(10^6\) use \(4y/u^2\) from \(\operatorname{sinc}(t)\ge.62\) on the two arguments in \([0,1.6]\), paying \(<.0001\) by the stated tail. This covers the full positive far contribution by
\[
 f(y)=.0001+1.001y\left[\frac{.124}{1-(y/3.14)^2}+\frac{.043}{1-(y/25)^2}\right].
\]
Consequently on \(I\) outside the exceptional length just counted, \(Y(y)\le-g(y)\) for \(g(y)=7.125/y-f(y)-.7-10^{-6}>0\), decreasing on \(I\).

At such points \(H=e^{-i\varphi}\) with \(0\le\varphi\le2\arctan(1/(2g))\), since \(H=1-(1/2+iY)^{-1}\). The matching clock, using the boundary \(z=e^{-iy/N}\), has phase \(e^{+3iy/2}\). Its centered finite envelope exceeds \(2.60\) on \(I\), by exact tent symmetry and \(\cos v\ge1-v^2/2\): the centered second moment integral is \(1/60\) and its Riemann error is at most \(8/N\). On each \(1/400\)-cell \([l,r]\subset I\) use \(g(r)\); the maximum phase cosine at \(3l/2\) occurs at the two allowed endpoints because all their angle differences are in \((0,2\pi)\), where the only interior critical point is a minimum. This interval property follows automatically for \(l\ge2.1\), and for earlier cells the guard gives \(g(r)>2\). Use endpoint \(1\) and \(H_g=(g^2-1/4-ig)/(g^2+1/4)\) and subtract \( (3/2)(r-l)\) for movement of clock phase. The exact replay integrates the clipped nonnegative deficit so obtained. The lost exceptional length costs at most \(2(.087141)/.7\) before multiplying by \(2.60/\pi\); both signed arcs are accounted for by reflection. The directed improvement over the global \(16\) norm bound supplied on \(\pm I\) alone is \(>2.07078\).

### 2.2. Radial gain paid on the complement, not counted twice

Write \(y=N\alpha\) now and keep the original boundary pairing \(F_N(y/N)H(e^{iy/N})\). On \(|y|\le Y=1000\) the centered clock \(F_N(y/N)e^{3iy/2}/N=M_N(y)\) is positive and satisfies
\[
 M_N(y)\ge (133/50)/(1+y^2/80).
\]
For clarity, the continuum centered envelope is \(16(x-\sin x)/x^3\), \(x=|y|/4\), which is at least \((8/3)/(1+y^2/80)\). For \(x\le\sqrt{15}\) use the cubic/quintic sine bound and \((1-x^2/20)(1+x^2/5)\ge1\); for \(\sqrt{15}\le x\le6\) use \(\sin x\le0\); for \(x\ge6\) use \(x-\sin x\ge5x/6\). Centered finite variation pays \((32+(8/3)|y|)/N\).

Take the true Poisson value at \(\rho=e^{-s/N}\), \(s=7/2\). The tiny actual count in (3) and \(\Re C=1/2+(1/2)\int P_\rho\,d\nu\) give
\[
 C(\rho)\ge1/2+7.1329\,s(1-s/N)/(s^2+.01),\qquad H(\rho)>.6057.
\]
The scaled Poisson density \(p_N(y)=P_\rho(y/N)/N\) differs from \(p_\infty(y)=2s/(s^2+y^2)\) by relative \(<10^{-4}\) on this interval, using the elementary sine/exponential bounds. The ideal norming phase has real whole-line Cauchy average \(e^{-3s/2}<.0053\); each continuum tail \( |y|>Y\) has combined normalized mass \(<.00223\), and the finite tail adds at most \(10^{-4}\) by normalization. Therefore the central real Poisson mismatch of \(H\) from either \(+e^{3iy/2}\) or \(-e^{3iy/2}\) is \(>.5957\), after subtracting both relevant tail prices and \(2\cdot10^{-4}\).

For either sign the pointwise Schur deficit is nonnegative, and centrally at least \(M_N|H-\text{ideal}|^2/2\) in normalized \(dy\). Weighted Cauchy–Schwarz has denominator at most the integral of the positive majorant
\[
 p_N^2/M_N\le (1.0001)^2 p_\infty^2(1+y^2/80)/(133/50).
\]
On the whole line this gives \(J_0\le(1.0001)^2(1/s+s/80)/(133/50)<.123884\), so the loss is \(>(.5957)^2/(2J_0)>1.43\). This proves the separate **absolute** n32 bound \( |\Phi H|<14.57\).

For the stronger signed bound keep only the radial deficit on the central interval OUTSIDE \(\pm I\). The Poisson mismatch consumed on \(\pm I\) is at most
\[
 (1.0001/\pi)\int_I p_\infty(y)[1-\cos(3y/2)]\,dy<.414614523
\]
using \(\Re H\le1\). The remaining mismatch exceeds .181085477. Subtract the integral on \(\pm I\) of the SAME positive denominator majorant from its own whole-line integral; this leaves an outside denominator \(<.0813861310\). In the directed replay the on-interval error upper uses left \(p_\infty\), cosine Lipschitz and Taylor remainder; the subtracted lower uses right \(p_\infty\) and \(1+l^2/80\) on each cell with downward rounding. It is not a lower bound asserted for the physical denominator. The outside gain \(>.20145\) lies on disjoint arcs from the Boole gain \(>2.07078\). Adding gives \(>2.272\), hence the signed \(\Phi H<13.728\).

## 3. Actual nonlinear consequences

The directed raw lower bounds from TRACE-1013 are \(21.72712406,21.72481347,21.14292525\), respectively. Subtract the full first-return bounds above. For the all-nonzero-contact increment, the exact stationary first-return coefficients are \(N^{-1}(1-1/N)^{m-1}\). Jensen at the tent mean \(3N/2\) gives the stationary nonlinear band at most
\[
 W_N^{\rm tent}\big[1-(1-1/N)^{3N/2-1}\big]<2.08,\qquad W_N^{\rm tent}=N^{-1}\sum_m w(m/N)\le8/3.
\]
For example \(\log(1-1/N)\ge-1/(N-1)\) and \(e^{1.501}<50/11\) give the strict inequality at each stated size. Subtract only this true stationary-only nonlinear expansion, not any other angular sector. The final strict arithmetic gives the table.

## Appendix. Independent actual first-lobe count for the signed n32 guard

Set \(a=5/246,b=5/82\), the exact bare-grid distance thresholds corresponding to actual scaled angular thresholds \(\pi/3,\pi\). For a same-center ordered pair in this interval \(q_a+q_b\ge a\). If its center multiplicity is \(d\), its total charged cost is at least \(aE/[2(d-1)]\) for \(E\le d(d-1)\) such pairs. Relax to fractional allocation: descending \(d\) spend the entire available \(c_{32}N\) at the highest remaining cost-efficiency first. The exact numbers of noncentral centers of valuation \(j\) are
\[
 T/p^j-\max(1,\lfloor T/p^{j+1}\rfloor),\qquad 0\le j\le n-1,
\]
each of multiplicity \(8(j+1)\); the one central center has multiplicity \(8n+1\). This computes the same-center upper by integer fractions, without assuming the relaxed optimizer is realizable.

For different centers charge the larger displacement \(q\), as both orientations. Then \(q\ge(1-b)/2\) and \(D\le\lfloor2q+b\rfloor\) for the bare distance \(D\). If \(q\le10\), the available nonzero offsets have \(D\le20\). Ordinary eight labels per signed center cost at most \(64q/(1-b)\) after both orientations. At most one divisible-by-\(p\) center lies in the inclusive cyclic interval of radius 20. If its valuation is less than \(k=4\), the extra labels cost at most \(4(8k-8)q/(1-b)\). For rare recipients divisible by \(p^k\), their exact extra mass is \(8\sum_{j=1}^{n-1}T/p^{\max(j,k)}+1\), each with at most \(40\cdot8\) neighbors at nonzero offsets within 20 (these offsets have valuation zero), or 640 after both orientations. For \(q>10\), summing all multiplicities over cyclic radius \(D\) bounds the count after orientations by
\[
 q \left(\frac{64p}{(p-1)(1-b)}+\frac{16(n-1)+2}{10}\right).
\]
Take the maximum of low and high per-cost constants, add the explicit rare cost, and normalize by \(N\). The same and different-center upper bounds each safely use the full budget \(c_{32}\); no hidden subtraction of a common budget. The exact replay proves their sum \(<.174282\) in (3). No finite eigenphase sample enters any calculation.

## Reproducibility

The [exact replay](../../computations/verification/replay_balanced_scalar_finite_complete_first_return.cjs) and [reference output](../../evidence/research/balanced_scalar_finite_complete_first_return/expected.json) give the directed arithmetic, including both n32 deficits on their separate domains. Printed integer floors/rounded diagnostics are not themselves used as proof assumptions; the comparisons in the tape are exact. The verified native inputs are the literal transport labels, bare multiplicities, and finite tiny count/raw clocks of the registered sources above, not numerical approximations to actual spectra.


## Sharpened complete finite inverse bounds

Use the original zero-character fixed map \(U=e^{iN10^{-80}A}M\),
\(N=41^n\), \(T=5N/41\), and the complete balanced scalar renewal
\(C=1+\int k_\theta\,d\nu\), \(H=1-C^{-1}\) and
\(\mathcal R=C-2+C^{-1}\) exactly as TRACE1017. All angles here are
radians unless stated as turns. The test is the full original squared
tent \(w(t)=(4-16|t-3/2|)_+^2\), with \(\Phi\) summing actual coefficient
dates m, including the complete first return and every angular contact.
This is rank-one balanced scalar compression, **not** an identification
with primitive crossed or position matrix renewal.

For n30 and n31 we prove the substantially improved complete absolute
first-return bounds
\[
|\Phi H|<1.773\,10^{-8},\qquad |\Phi H|<0.001428822.
\]
Using the refined raw lower bounds (21.74011,21.73752), this
gives complete multireturn \(\Phi\mathcal R>21.74010998,21.73609117\)
respectively, and the complete nonlinear increment containing at least
one true nonzero contact \(>19.66010998,19.65609117\).
No claim about individual signed contacts, primitive physical position
inverse, later n, uniform tower or BGS asymptotics is made.

## 1. Exact signed hybrid displacement and Taylor splitting

From the [sharper one-seam transport comparison](native_finite_transport_refinement_through32.md) and TRACE997/813/980, a conjugate of
the original U is within normalized nuclear distance E/T of
\[
V'=\mu\exp(i(D+F_0)/T),\quad D=2\pi R,\quad [D,F_0]=0,\quad
\|F_0\|_2\le\gamma.
\]
The gauge proof retains exactly
\(F_0=-iT(W_0+Y_0)=TN\tau A_0-iTY_0\), where \(W=isA\),
\(s=N\tau\), A0 and Y0 are the zero Fourier modes under Ad_M, Y is the
original quadratic correction, and its mode bound is
\(\|Y_0\|_2\le180s^2/\sqrt L\). No extra terms from static cuts remain.
Here the one fixed seam does not affect the zero mode. The comparison
is a unitary conjugation plus a controlled one-step comparison, not
an operator equality.

Match the actual eigenvalues to V' via the trace-norm angular theorem
in turns, then to the bare labels via the exact block diagonal F0.
For each actual eigenlabel a, choose signed displacements in scaled
radians \(x_a=N(\theta_a-\bar\theta_a)\pmod{2\pi N}\) represented
exactly by \(x_a=u_a+v_a\), where u_a is the chosen signed shortest
actual-to-V' difference and v_a=(N/T)f_a is the signed full F0
eigenvalue shift (no wrap required in its definition).
Thus \(\theta_a=\bar\theta_a+x_a/N\pmod{2\pi}\), and
\[
N^{-1}\sum_a|u_a|\le \lambda E/4=:u,\qquad
N^{-1}\sum_a v_a^2\le(N/T)^2\gamma^2=:v_2,\qquad
\lambda=2\pi N/T=82\pi/5.
\]
All eigenlabels, including bare multiplicities, are included.
The common scalar mu cancels in paired gaps. We do not require
individual displacements to be pointwise small.

Set \(z=e^{-1/N}e^{i\alpha}\), so |z|=r=e^{-1/N}.
Use the exact real Taylor formula around the matched bare gap:
\[
k_{\bar\theta_a-\bar\theta_b+(x_a-x_b)/N}(z)
=k_{\bar\theta_a-\bar\theta_b}(z)
+\frac{x_a-x_b}{N}k_{\bar\theta_a-\bar\theta_b}'(z)+R_{ab}.
\]
The prime denotes angular derivative; no series approximation is made
by replacing the full actual inverse. The remainder is bounded below.

## 2. First-order cancellation from primitive Weyl marks

Let \(B_m=N^{-1}\sum_a e^{im\bar\theta_a}\) and
\(X_m=N^{-1}\sum_a x_a e^{im\bar\theta_a}\). The Fourier series of the
angular derivative is absolutely convergent at r<1. After summing all
ordered pairs, the linear difference is bounded by
\[
|\mathcal L(z)|\le \frac2N\sum_{m\ge1} m r^m |B_m||X_m|.
\]
Remove only the common bare phase (irrelevant in modulus). The exact
multiplicity census from TRACE807 gives
\[
|B_m|=\frac1N+\sum_{j=0}^{n-1}
(41^{-j}-41^{-(j+1)})1_{L_j\mid m},\qquad L_j=T/41^j .
\]
This follows either by geometric sum or by the valuation of m; all L_j
are multiples of 5. For \(a>0\),
\(\sum_{\ell\ge1}\ell e^{-a\ell}=1/(4\sinh^2(a/2))\le a^{-2}\).
Consequently
\[
\frac1N\sum_{m\ge1} m r^m|B_m|\le1+8n,
\]
because \(N(41^{-j}-41^{-(j+1)})/L_j=8\) for each j. On the restriction
\(5\nmid m\) the same sum is <=1, since \(|B_m|=1/N\).

The u part of X is bounded by u. The Y part of v is bounded by
\((N/T)180\kappa/\sqrt L=:Y_*\), \(\kappa=s^2T\).
The remaining A part is \(Ns\,{\rm tr}_N(A_0 M^m)/\mu^m
=Ns\,{\rm tr}_N(A M^m)/\mu^m\) by trace invariance of the exact
zero-mode averaging.

There is an exact stronger cancellation in this A part. All 32 raw
centered Weyl marks of the literal A are primitive mod 41 and have
total Wiener norm <1.151. If \(5\mid m\), then \(S^m-I\equiv0\bmod41\)
because the exact two split eigenvalues have order five modulo 41.
Every \(w\in41^{n-1}(\mathbb Z/N)^2\) is fixed by S^m. Exact Weyl
covariance implies \(W_w\) commutes with \(M^m\), while for any raw
primitive mark v one can choose such w with nontrivial Weyl conjugation
character on \(W_v\). Cyclic trace therefore gives
\({\rm tr}_N(W_v M^m)=0\). There is no constant centered mark.

If \(5\nmid m\), then \(I-S^m\) is invertible modulo 41 and hence modulo N.
Weyl conjugation of \(M^m\) by all w produces, up to unit phases,
\(W_{(I-S^m)w}M^m\), ranging over every Weyl label. All
\(|{\rm tr}_N(W_v M^m)|\) are equal. Normalized Hilbert-Schmidt
orthonormality of all N² Weyl matrices and unitary \(M^m\) give
their squared sum exactly one, so each modulus is 1/N.
Consequently the A part of X is zero at every 5-divisible date and
at most \(1.151s\) at every other date. This is not a bound on a random
or proxy map; it is exact covariance for the literal bare comparator.
Therefore the entire actual contact linear term has the upper
\[
D_{\rm lin}=2[(1+8n)(u+Y_*)+1.151s].
\]

## 3. Complete nonlinear Taylor remainder without a maximum displacement

Charge each unordered pair to its larger absolute x endpoint (ties
deterministically). For that endpoint fix \(h=2|x_a|\), so
\(|x_a-x_b|\le h\). A row of bare gap centers after the contour angle
shift has scaled principal-distance spacing lambda>51 and multiplicity
at most \(d_{\max}=8n+1\). Distances on the moving gap arc are at least
\((q-h)_+\), where q is the scaled original principal distance. The
source TRACE1017 chord/derivative guards hold at these enormous N:
\[
|\Delta k|/N\le\min(2.01,h/[.99+.4(q-h)_+^2]).
\]
For \(h\le\lambda/4\), the nearest center contributes at most h/.99,
and the two rays beyond it at most \(100h/\lambda^2\), by the integral
bound \(\sum_{j\ge1}(j-.75)^{-2}\le20\). For larger h the at most
\(2h/\lambda+3\) centers within h+lambda each cost 2.01, and the
remaining two rays cost at most \(10h/\lambda^2\). Both totals are
less than 1.05h; extending the positive rays to infinity is harmless
on the circle. Taking the small-h limit also bounds the initial
linear derivative row by 1.05h.

For \(h\le1\) use the exact derivative
\(k''_\theta=-ze^{i\theta}(1+ze^{i\theta})/(1-ze^{i\theta})^3\)
and the integral Taylor remainder. Dividing by N, the remainder
at a single center is bounded by
\[
h^2/[.99+.4(q-h)_+^2]^{3/2}.
\]
The nearest center is at most \(.99^{-3/2}h^2\), and the two
rays cost at most
\(2(72)h^2/(.4^{3/2}51^3)\), since
\(\sum_{j\ge1}(j-.75)^{-3}\le64+8=72\).
The resulting small-displacement row is <1.1h².
For h>=1 combine the full difference and initial derivative rows,
giving <=2.1h. Hence **all** displacement sizes give a uniform
row remainder bound \(2.1N\min(h,h^2)\) before multiplicities.

The function \(\phi(t)=\min(t,t^2)\) for t>=0 is 2-Lipschitz and
at most t². Because \(h=2|u_a+v_a|\),
\[
\phi(h)\le4|u_a|+4v_a^2.
\]
Multiply the row cost by dmax; restore BOTH ordered orientations,
and divide by N² for actual normalized gap probability. This proves
\[
D_{\rm rem}\le16.8\,d_{\max}(u+v_2),\qquad
\sup_{|z|=r}|C-C_B|\le D_*=D_{\rm lin}+D_{\rm rem}.
\]
No omission of rare large displacements occurs. The linear cancellation
is performed on the full double sum, whereas remainder estimates
use assigned unordered pairs only; these are compatible exact stages.

## 4. Full inverse, original clock and numerical closure

The exact bare spectrum has \(C_B=(1+P)/(1-z^T)\),
\(\|P\|_{A}<1/41\). TRACE1017 gives \(|G_B|\le97/50\) and
\(|\Phi H_B|<10^{-13}\). For \(D_*(97/50)<1\), the exact resolvent identity
gives
\[
|H-H_B|\le D_*|G_B|^2/(1-(97/50)D_*).
\]
Use the compensated original circle pairing; no tested date is changed.
The separately re-executed rational quadrature of the TRACE1017 whole
circle multiplier uses step 1/100 on [0,50], exact exponential and
sine bounds, the source envelope for the original finite compensated
clock, and the original two integrations-by-parts tail bound.
It gives \(J<123.460438\), better than the prior 124.417.
Thus \(|\Phi H|\le D_*J/(1-(97/50)D_*)+10^{-13}\).
The exact rational script gives the stated n30/31 bounds, using the
refined exact E, gamma and original raw V lower.
This is complete actual balanced first-return, not only a selected
sector; all positive contact lengths and angles enter the resolvent.

The stationary-only nonlinear expansion cost remains the TRACE1017
strict bound 2.08. Subtract the entire first-return upper from the
complete raw lower; subtract 2.08 once to obtain the nonlinear
increment containing at least one true nonzero angular contact.
These are finite balanced scalar statements and do not close BGS.

## 5. Separate complete n32 signed and absolute refinement

At n32 use the original TRACE1017 proof's two disjoint domains,
not the small-inverse perturbative estimate (which is not asserted
at n32). The improved hybrid tiny count gives actual scaled gap mass
\(\mu(|N\theta|\le .1)>7.6105\), including the exact stationary mass 1.
Here \(\mu=N\nu\). Express hybrid distances in T grid widths, with
\(U_*=\mathbb E|u_a|\le E/4\) and
\(V_*=\mathbb E v_a^2\le(\gamma/(2\pi))^2\).
Use the same complete symmetric actual gap measure.

The first lobe \(\pi/3\le |N\theta|\le\pi\) forces same-center
pair \(q_a+q_b\ge a=5/246\); cross-center has bare distance
\(D\le2q_a+b\), \(b=5/82\), after charging larger q endpoint.
For same-center pairs, split \(a=a_1+a_2\). Each pair has
\(|u_a|+|u_b|\ge a_1\) or \((v_a^2+v_b^2)\ge a_2^2/2\).
Within a center of multiplicity d, a budget of displacement
(first absolute or squared, respectively) for E ordered pairs
must be at least \(E c/[2(d-1)]\), with c=a1 or a2²/2.
Relax to fractional allocation by descending d, applying each
budget separately, at most d(d-1) pairs per center per budget.
This overcounts allowable pairs, so is an upper bound independent
of a feasible joint optimizer. The exact degree groups in the
TRACE1017 appendix are used. Minimize over the 99 fixed rational
splits a1/a=j/100; best at 51/100. For cross-center pairs,
\(q_a\ge(1-b)/2\) and \(q_a1_{q_a\ge c}\le2u_a+v_a^2/c\)
on the charged endpoint. Thus their normalized count is at most
\(8d_{\max}(2U_*+2V_* /(1-b))/(1-b)\).
Adding the separate budgets proves a lobe upper <.041736913,
versus the source .174282. No mass from the actual stationary atom
is assigned to the lobe.

For all true far angles beyond pi, the same-center weighted mass
\(\int |N\theta|^{-2}d\mu\) is at most the same fractional pair
relaxation with threshold b, divided by pi² (best split 61/100),
giving <.000702790. Collapsed different-center pairs have
\(|N\theta|<\lambda D/2\), so q>D/4>=1/4 at the charged endpoint.
The original eligible count is at most 8q centers; both ordered
orientations give 16dmax times the tail first moment, and
\(|N\theta|>\pi\) supplies the division by pi². The hybrid tail
bound replaces the original c_n by \(2U_*+4V_*\), giving <.003115367.
All remaining cross-center pairs obey the original Cauchy
signed-offset bound <.043; the all-angle tail beyond 1e6 is unchanged.
These are three disjoint covering classes, not an omitted angular band.

On the exact original signed arc I=[1.05,2.8], keep the source
cotangent and far-kernel estimates, replacing the core upper
by \(-.999(7.6105)/y\), far coefficient .124 by the outward rounded
sum .0038182, and the first-lobe bad length by the new lobe mass
divided by 2(.7). The latter is the exact positive-residue
Boole length identity on the positive lobe, with reflection.
Integrate the clipped clock-phase deficit on 1/1000-cells using
the same two endpoint maximization (g(r)>2 before l=2.1,
otherwise 3l/2>pi) and Lipschitz bound. Exact degree-32 Taylor
with remainder gives the inner improvement >2.2850076.

On the complement of ±I inside the radial test, keep the same
source s=7/2, M=133/50, Y=1000, relative Poisson error 1e-4.
The improved core gives
\(C(\rho)\ge1/2+7.6105s(1-s/N)/(s^2+.01)\), hence the exact
lower \(H(\rho)\ge1-1/C_{\rm lower}\).
Deduct .0053 (ideal phase), both .00223 tail costs and .0002
relative comparison. The on-I mismatch upper is integrated with
left P and upper cosine error; the on-I denominator subtraction
is a lower integral of the SAME positive majorant, not of the
actual denominator. In the source normalization these give
outside improvement >.2508499. This is disjoint from the signed
arc gain just above. Therefore the complete signed upper at n32 is
\(\Phi H<13.464143\); using the entire radial mismatch separately
gives \(|\Phi H|<14.469093\). The latter is not added to the
signed arc gain. All calculations are directed and retain the
complete gap law and complete first-return function.

Combining the refined complete raw lower >21.45230
with the signed upper gives the complete balanced multireturn
>7.988157 and true-nonzero-contact nonlinear increment >5.908157.
No assertion is made for marked individual angular subsets,
the physical position inverse, n>=33, or the canonical limit.

Reproducibility: [directed rational and Arb verification with corrected rounded output](../../record/audits/editorial_review_cycle36_20261228/native_balanced/README.md).

## Updated complete nonlinear bounds from the full raw enclosure

At the same three literal levels, the new [two-sided raw enclosure](native_finite_raw_two_sided_through32.md), combined with the signed first-return upper estimates already proved above and the unchanged stationary-only upper bound $2.08$, gives complete balanced scalar multiple-return lower bounds $21.7401410270,21.7387116067,8.2506375147$, and strict true-nonzero-contact increments $19.6601410270,19.6587116067,6.1706375147$, respectively. This retains all true contacts and all positive contact lengths in the balanced scalar renewal; the raw statistic, selected band and physical position inverse remain distinct observables. The finite conclusions imply no infinite tower limit.
