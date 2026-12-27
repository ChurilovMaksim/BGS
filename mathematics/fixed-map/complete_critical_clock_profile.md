# Complete critical-clock signed profile of the literal fixed-map trace

**Claim:** BGS-TRACE-1158.

**Scope.** The actual \(U_N\) at the prescribed fixed \(\tau=10^{-80}\), zero characteristic, \(N=41^n\) (in fact all sufficiently large odd dimensions within TRACE-113). Keep the exact full W6 orbit expansion. This is a simultaneous subsequential classification at the critical super-Heisenberg clock \(m\asymp N^2/\log N\), including rectangular clock bands and radial tests; not an evaluation of the limiting defect and not a conclusion for the canonical \(m\asymp N\) statistic.

## 1. Normalize a single actual near-zero-gap measure

Use TRACE-113 with fixed \(C>0\) and \(1<a<\sqrt{\lambda}\), \(\lambda=3+2\sqrt2\), so \(|p_{m,N}|=|\operatorname{Tr}U_N^m|\le Ca^m\) for every \(m\ge1\) and sufficiently large odd \(N\), uniformly in both. Put
\[
 H=\left\lfloor(\log N-\sqrt{\log N})/\log a\right\rfloor,
 \qquad L=N^2/H.
\]
One can equally use \(\widehat H=\lfloor 2(\log N-\sqrt{\log N})/\log\lambda\rfloor\), and \(L=N^2/\widehat H\) throughout. Both choices have \(H\asymp\log N\) and \(N^{-1}\sum_{m=1}^H|p_{m,N}|=o(1)\).

Write eigenangles \(x_j\) on the unfolded circle of circumference \(N\). The ordered-gap measure is
\[
 \nu_N=\frac1N\sum_{j,k}\delta_{[x_j-x_k]_N},
\]
where \([y]_N\in[-N/2,N/2)\) is the shortest centered lift, and multiplicities are retained. The positive Fejér cap, already checked in the complete signed annulus theorem, gives for each fixed \(D>0\)
\[
 \sup_c\#\{j:\operatorname{dist}(x_j-c,N\mathbb Z)\le D\}
 \ \le (1+o_D(1))N/(H+1).
 \tag{1}
\]
Indeed the degree-\(H\) Fejér kernel has peak \(H+1\) and throughout \(|t|\le D/N\) its value is at least \((H+1)(1-O_D(H^2/N^2))\); the sum centered at any \(c\) is bounded by \(N+2\sum_{m=1}^H|p_{m,N}|\). Applying (1) centered at each reference eigenangle translates the same bound to \(\nu_N\) on every fixed-radius unfolded gap arc, uniformly in its center. In particular the **entire** central gap interval \([-1,1]\) has mass at most \((1+o(1))N/H\), not twice that bound.

Introduce the measure on the real line
\[
 \eta_N=\frac HN\, (y\mapsto u=(N/H)y)_*\nu_N .
\]
Its support is contained in \([-L/2,L/2)\) and its total mass is \(H\). On the image of every radius-one arc away from a choice of seam or with an arc interpreted circularly, its mass is at most \(1+o(1)\), uniformly. In particular the whole central region \(|u|\le N/H\) has mass \(\le1+o(1)\).

Every subsequence of physical dimensions admits a further vaguely convergent subsequence \(\eta_N\to\eta\), with \(\eta\) a positive **subprobability** Radon measure on \(\mathbb R\). To prove this, on every fixed compact set the mass is eventually at most \(1+o(1)\) (use the entire central region), so standard diagonal weak compactness on compact intervals gives a vague limit. For any nonnegative compactly supported continuous \(f\le1\), the integral of \(f\) is at most \(1\) in the limit. Exhausting \(\mathbb R\) gives \(\eta(\mathbb R)\le1\). The ordered pairs occur with both signs away from the possible single antipodal seam; the seam moves to radius \(L/2\to\infty\). Thus \(\eta\) is even. No simplicity or bounded microscopic second moment is required. Most of the mass \(H\) of \(\eta_N\) may escape; this creates no assumption of global tightness.

## 2. Exact full trace at all compact BV critical clock tests

Fix *any* real compactly supported bounded-variation function \(w\) on \([0,\infty)\), extended by zero off its support; values at endpoint jumps may be chosen arbitrarily subject to the same bounded variation convention. Set
\[
 \mathcal T_N(w)=\frac1{L^2}\sum_{m\ge1}w(m/L)|p_{m,N}|^2,
 \quad
 W_L(u)=\frac1L\sum_{m\ge1}w(m/L)e^{2\pi imu/L},
 \quad
 \widehat w_+(u)=\int_0^\infty w(t)e^{2\pi itu}\,dt .
\]
Direct evaluation of the finite spectral trace gives
\[
 |p_{m,N}|^2=N\int e^{2\pi i m y/N}\,d\nu_N(y).
\]
Since \(y/N=u/L\) and \(N^2/H=L\), the normalization is **exactly**
\[
 \mathcal T_N(w)=\int W_L(u)\,d\eta_N(u).                 \tag{2}
\]

On any fixed compact region \(|u|\le R\), Riemann sums give \(W_L(u)\to\widehat w_+(u)\) uniformly. More explicitly, if \(\operatorname{supp}w\subset[0,B]\) and \(\|w\|_\infty+\operatorname{Var}(w)\le M\), the error is \(O_{B,M,R}(1/L)\). Indeed on each mesh interval use the local variation of \(w\) and the \(2\pi R\)-Lipschitz bound for the exponential; summing the interval variation gives the global variation, with \(O(M/L)\) endpoint terms. This also covers a prescribed closed, open, or half-open rectangular interval: each endpoint changes at most one sampled coefficient. Including or dropping \(m=0\) contributes only \(O(M/L)\) on the kernel.

A uniform nonlocal estimate follows by one discrete summation by parts. Extend the sampled sequence \(w(m/L)\) by zero to all other integer \(m\), whose total discrete variation is bounded by \(O(M)\). For \(0<|u|\le L/2\),
\[
 |W_L(u)|\le \frac{C_M}{L|1-e^{2\pi iu/L}|}
              \le C_M/|u|,\qquad
 |W_L(u)|\le C_{B,M}\quad\text{everywhere}.            \tag{3}
\]
Use the **single** central gap cap from (1) on the portion \(R<|u|\le N/H\): its contribution in (2) is \(O_M((1+o(1))/R)\). On the remainder, correspondingly \(1<|y|\le N/2\), split the physical shortest gaps into the positive and negative unit shells \(j\le |y|<j+1\), \(j\ge1\). Each shell has \(\eta_N\)-mass at most \(1+o(1)\) by (1) uniformly in its center; (3) is bounded there by \(C_M H/(Nj)\). The total far term, including the terminal shell and possible antipodal mass, is \(O_M(H\log N/N)=o(1)\). Thus
\[
 \limsup_N\left|\int_{|u|>R}W_L(u)\,d\eta_N(u)\right|
 \le C_M/R.                                          \tag{4}
\]
In fact the same bound applies to the integral of the absolute value. No unsigned estimate of orbit-pair amplitudes is involved.

For the finite limiting measure, ordinary BV integration by parts gives \(|\widehat w_+(u)|\le C_M/|u|\) for \(u\ne0\) and hence the corresponding \(\eta\) tail is \(O_M(1/R)\). Now use a smooth compact cutoff equal to one for \(|u|\le R\), zero for \(|u|\ge2R\). Uniform compact kernel convergence, local mass bounds and vague convergence give the limit of the cut-off integral in (2). Let \(R\) grow in (4). On **every** vaguely convergent subsequence,
\[
 \mathcal T_N(w)\longrightarrow
 \int_{\mathbb R}\widehat w_+(u)\,d\eta(u)
 =\int_0^\infty w(t)\,F(t)\,dt,\qquad
 F(t)=\int_{\mathbb R}\cos(2\pi tu)\,d\eta(u).          \tag{5}
\]
The interchange is justified by \(\eta(\mathbb R)\le1\) and \(w\in L^1\); evenness ensures the imaginary part vanishes. Once the subsequence is chosen the conclusion holds for **all** compact BV \(w\), with no further test-dependent extraction. It is even uniform over the class with support in a fixed \([0,B]\) and \(\|w\|_\infty+\operatorname{Var}(w)\le M\): the estimates (3)–(4) and the Riemann bounds are uniform, while the cut-off family \(\widehat w_+\) is uniformly bounded and uniformly Lipschitz on compact sets, hence uniformly approximable by a finite net there. Vague convergence extends uniformly over that finite net using the uniform local measure cap.

The function \(F\) is real, even and continuous, by dominated convergence. For every nonnegative smooth compactly supported \(w\) in \((0,\infty)\), the left side of (5) is nonnegative; therefore \(F(t)\ge0\) for all \(t>0\) by continuity, then for all \(t\) by evenness and \(F(0)=\eta(\mathbb R)\). Directly
\[
 0\le F(t)\le F(0)=\eta(\mathbb R)\le1.               \tag{6}
\]
This is one positive-definite nonnegative defect profile with finite nonnegative Fourier measure, not an arbitrary independent coefficient in each clock window.

## 3. Complete exact W6 same-orbit subtraction

Keep the exact full W6 orbit coefficient \(\beta_{N,m}(x)\), and define
\[
 D_{m,N}^{\rm full}=\sum_{x\in\operatorname{Fix}\Psi^m}d(x)|\beta_{N,m}(x)|^2
\]
where \(d(x)\mid m\) is the least period. This is the actual complete same-geometric-orbit subtotal, including repetitions, by cyclic re-marking. The uniform all-clock input from *Actual microscopic log-determinant covariance: diagonal and a disjoint signed protected sector*, §§1–2, equation (A) and the classical bound, is
\[
 D_{m,N}^{\rm full}=m+O\left(m\theta^m+
 m^2N^{-2}e^{Cm/N^2}+N^{-1}m^3 b_0^m\right),
 \qquad 0\le\theta,b_0<1 .
\]
For \(\operatorname{supp}w\subset[0,B]\), the first and third error sums cost \(O_{B,M}(L^{-2}+N^{-1}L^{-2})\) under \(L^{-2}\) normalization. The middle costs \(O_{B,M}(L/N^2)=O_{B,M}(1/H)\), since \(m\le BL\) and \(e^{Cm/N^2}\le e^{CB/H}\). The leading Riemann sum tends to \(\int_0^\infty t w(t)\,dt\). Hence, on every convergent subsequence already chosen, the exact **complete signed distinct-geometric** result is
\[
 \boxed{\frac1{L^2}\sum_{m\ge1}w(m/L)
 (|p_{m,N}|^2-D_{m,N}^{\rm full})
   \longrightarrow \int_0^\infty w(t)\,[F(t)-t]\,dt.} \tag{7}
\]
All exact W6 orbit pairs are retained in each finite \(m\)-slice; the same-geometric diagonal alone is subtracted. The limit (7) describes weighted clock profiles, not individual \(m\) limits. Uniformity for bounded BV classes follows as above. There is no assertion of absolute convergence of the unsigned individual orbit pairs across arbitrary infinite clocks.

In particular for every \(0<a<b\), with a rectangle on \([a,b]\), the full trace window has subsequential limit \(\int_a^b F(t)\,dt\), and the distinct signed window has limit \(\int_a^b[F(t)-t]\,dt\). Its unconditional upper bound is \((b-a)-(b^2-a^2)/2\) and lower bound is \(-(b^2-a^2)/2\), since **every** sequence has a subsequence yielding such a profile. The resulting signed density is strictly negative at every \(t>1\) in every possible limiting profile. This is the simultaneous structural counterpart of a finite-band inequality. The defect \(\eta=0\) is equivalent to \(F\equiv0\), equivalently exact full cancellation of the same-geometric leading density in *every* positive-clock window: from zero nonnegative interval integrals and continuity \(F\) vanishes on \((0,\infty)\), and \(F(0)=\eta(\mathbb R)\).

## 4. Both Abel and secular annulus tests of the same profile

The convergence also applies to these decaying weights, not merely rectangles. For any positive \(s_0\), the functions to be used below have uniformly bounded tails of size \(C e^{-s_0t}\) for \(t\ge1\), with bounded variation on every compact interval, uniformly when their radial parameter lies in a compact subset of \((0,\infty)\). To justify truncation, the shifted interval of any \(\le L+2\) consecutive integers has
\[
 L^{-2}\sum |p_{m,N}|^2\le C
\]
uniformly in its starting clock: the kernel is bounded by \(C\min(1,1/|u|)\) by the finite geometric sum, unaffected by the modulation from moving the starting clock, and (1) with the same central/far shell argument yields the uniform bound. Partitioning into such blocks proves that the weighted full trace tail beyond \(BL\) costs \(O(e^{-s_0 B})\), uniformly in large \(N\). The diagonal has the uniform bound above; for the middle error use \(e^{Cm/N^2}=e^{C(m/L)/H}\le e^{s_0(m/L)/2}\) for large \(N\), so its tail is bounded by an exponentially convergent Riemann majorant, and the other two errors are smaller. Thus tails tend uniformly to zero, and (5) and (7) apply to the radial weights by truncation, also for a varying radial parameter converging to a positive constant.

Write \(hN/H=\alpha_N\to\alpha\in(0,\infty)\), so \(h\to0,\ hN\to\infty\). The complete signed pure Abel test
\[
 \frac{h^2}{N^2}\sum_{m\ge1}e^{-hm/N}(|p_{m,N}|^2-D_{m,N}^{\rm full})
\]
is \(\mathcal T_N\) with its diagonal subtracted and weight \(w(t)=\alpha_N^2 e^{-\alpha_Nt}\). Its subsequential limit is
\[
 \alpha^2\int_0^\infty e^{-\alpha t}(F(t)-t)\,dt .
\]
By (6) this lies in \([-1,\alpha-1]\). The actual complete signed secular annulus
\[
 \frac hN\sum_{m\ge1}\frac{e^{-hm/N}-e^{-2hm/N}}m(|p_{m,N}|^2-D_{m,N}^{\rm full})
\]
uses \(w(t)=\alpha_N(e^{-\alpha_Nt}-e^{-2\alpha_Nt})/t\) with its continuous value at zero, and has subsequential limit
\[
 \alpha\int_0^\infty\frac{e^{-\alpha t}-e^{-2\alpha t}}t(F(t)-t)\,dt .
\]
Its bound is \([-1/2,\alpha\log2-1/2]\), since the leading diagonal integral is \(1/2\) and the positive full trace integral is between \(0\) and \(\alpha\log2\) (integrate \((e^{-\alpha t}-e^{-2\alpha t})/t=\int_\alpha^{2\alpha}e^{-st}\,ds\)). Hence the Abel and secular endpoint signs stand as corollaries of the *same* near-zero-gap defect mechanism.

**Boundary.** Neither the existence of a unique limit \(\eta\) nor its vanishing has been demonstrated. The theorem gives a common profile for all critical super-Heisenberg windows and tests from the actual physical gap measure and exact full W6. It doesn't evaluate the physical defect or imply anything at the \(m\asymp N\) canonical scale, and no claim of a new independent solution of that problem is made.
For Complements A–C only, use the equivalent clock notation \(M=M_N=L=N^2/H\), \(H_N=H\), \(\widehat H_N=\widehat H\), \(D_{m,N}=D_{m,N}^{\rm full}\), and
\[
 \mu_N=M^{-2}\sum_{m\ge1}|p_{m,N}|^2\delta_{m/M},
 \qquad \sigma_N=M^{-2}\sum_{m\ge1}(|p_{m,N}|^2-D_{m,N})\delta_{m/M}.
\]
The limiting scalar density \(f\) is \(F\) in §2. The fixed cutoff may be replaced by the shorter explicit cutoff except in the sharpness example, where the stated \(H/q\to1\) is required.

## Complement A. Trace-envelope sharpness with simple spectra (non-native comparison)

For clarity on the limit of this method, there are simple unitary spectra even at the same dimensions \(N=41^n\), satisfying a uniform bound \( |p_m|\le C_a a^m\) for all positive \(m\), for which \(\mu_N\) converges to full Lebesgue measure on \([0,\infty)\). Thus the constant one in (1) cannot be lowered merely by invoking the trace pressure envelope and simplicity.

Use the cutoff \(H=\lfloor(\log N-\sqrt{\log N})/\log a\rfloor\) from §1 (not the optional shorter cutoff with the same a). Choose \(q=\lceil\log N/\log a\rceil\), \(K=\lfloor N/q\rfloor\), \(r=N-qK\). At each of \(q\) equally spaced centers on the unfolded circle place an identical packet of \(K\) distinct points of diameter \(\epsilon_N=o(H_N/N)\), not straddling another center. If \(r>0\), add a rotated \(r\)-point equally spaced clock avoiding exact collisions. Packet traces vanish unless \(q\mid m\), by the exact finite geometric sum; at those exceptional positive clocks they have modulus at most \(qK\le N\le a^m\). Clock traces vanish unless \(r\mid m\) and otherwise have modulus \(r\le C'_a a^r\le C'_a a^m\), using boundedness of \(k/a^k\) over positive integers. So the total traces satisfy the asserted envelope for a single \(C_a\).

For \(m\le BM\) and \(q\mid m\), each internal packet phase differs from its center phase by angle \(O_B(M\epsilon_N/N)=o(1)\); hence the packet trace modulus is \((1+o_B(1))qK=(1+o_B(1))N\), uniformly. The normalized measure of these exceptional clocks converges to Lebesgue measure: the mesh \(q/M\to0\) and \(N^2/(Mq)=H_N/q\to1\). The clock contribution to \(\mu_N([0,B])\) from its own squares is at most \(O_B(r^2/M)=o(1)\), and its mixed contribution tends to zero by Cauchy--Schwarz and bounded packet mass. This proves the claimed saturation with simple spectra. It is a comparison for the trace-energy cap only, not a physical-map orbit-diagonal or scalar counterexample.

An equally spaced \(N\)-point simple clock, also satisfying the envelope for large \(N\), has \(\mu_N\to0\) on bounded intervals because its traces vanish except at multiples of \(N\), yielding energy \(O_B(N/M)=o(1)\). Thus the inequalities genuinely leave the native limiting density \(f\) undetermined. The method cannot evaluate a canonical Heisenberg statistic without additional map-specific information; no such evaluation is claimed.


## Complement B. Abel annuli and arbitrary exponentially decaying weights as corollaries

The smooth majorant argument of §2 also gives an upper bound on the local mass \(\mu_N([j,j+1])\le C\), uniformly in all integers \(j\ge0\) and all large N. For this just translate one fixed nonnegative smooth majorant of \([0,1]\); its Fourier transform changes by a unit-modulus character, so *all* kernel bounds above have constants independent of the translation. Consequently the positive trace-energy estimate extends by truncation to every continuous nonnegative \(g\) on the half-line with \(g(t)\le C(1+t)^K e^{-ct}\) for fixed \(c>0,K\ge0\). The shell tail is uniformly summable. The W6 diagonal comparison extends to the same test: the main Riemann sum tends to \(\int_0^\infty t g(t)\,dt\); for the middle error, \(e^{Cm/N^2}g(m/M)\) is bounded by \(C(1+m/M)^K e^{-cm/(2M)}\) at large \(N\) because \(M/N^2\to0\). Its weighted normalized sum is \(O(M/N^2)=o(1)\). The other exponentially small diagonal errors have total \(O(M^{-2})\). Thus
\[
 -\int_0^\infty t g(t)\,dt
 \le\liminf_N\int g\,d\sigma_N
 \le\limsup_N\int g\,d\sigma_N
 \le\int_0^\infty(1-t)g(t)\,dt.
 \tag{6}
\]
This is convergence along the whole tower of the two bounding inequalities, not an evaluation of the native density.

For \(h_N\sim\alpha H_N/N\), \(\alpha>0\), and fixed \(\rho>1\), the exact secular signed annulus with radii \(e^{-h_N/N}\) and \(e^{-\rho h_N/N}\) is
\[
 Q^\ne_{\rho,N}(h_N)=\frac{h_N}N\sum_{m\ge1}
 \frac{e^{-h_Nm/N}-e^{-\rho h_Nm/N}}m
 (|p_{m,N}|^2-D_{m,N}).
\]
It equals \(\int g_{\alpha_N,\rho}\,d\sigma_N\), where \(\alpha_N=h_N M_N/N\to\alpha\) and
\[
 g_{\alpha,\rho}(t)=\frac{\alpha}{t}(e^{-\alpha t}-e^{-\rho\alpha t}),
 \qquad g_{\alpha,\rho}(0)=\alpha^2(\rho-1).
\]
The continuous value at zero and uniform exponential tail bounds for \(\alpha_N\) in a compact positive interval give the same estimate (6) for these varying tests. The elementary integrals are \(\int_0^\infty g_{\alpha,\rho}=\alpha\log\rho\), by integrating the exponential over the parameter between \(\alpha\) and \(\rho\alpha\), and \(\int_0^\infty t g_{\alpha,\rho}=1-1/\rho\). Therefore
\[
 -(1-1/\rho)\le\liminf Q^\ne_{\rho,N}
 \le\limsup Q^\ne_{\rho,N}
 \le\alpha\log\rho-(1-1/\rho).
 \tag{7}
\]
For \(\rho=2\) this is the signed doubling-annulus theorem, now a corollary of the measure domination. With the explicit clock \(\widehat H_N\), \(h_N\sim b\log N/N\) gives the completely explicit upper bound \((b\log(3+2\sqrt2)\log2-1)/2\) for doubling, strictly below \(-0.19\) when \(b=1/2\). Taking \(\rho\downarrow1\) through fixed parameters yields strictly negative signed contrasts for any \(0<\alpha<1\) by a suitable fixed \(\rho\), since \((1-1/\rho)/\log\rho\to1\). The spectral positivity identity in the earlier annulus note adds \(h_N^2(\rho-1)/2=o(1)\) to the full trace annulus. Thus (7) is consistent with and strengthens the exact determinant-kernel bound; no sign of the annulus's zero-gap defect is claimed at larger widths.

Another corollary for every fixed integer \(k\ge2\) is the complete signed radial derivative scalar
\[
 \left(\frac{h_N}{N}\right)^{k+1}
 \sum_{m\ge1}m^{k-1}e^{-h_Nm/N}(|p_{m,N}|^2-D_{m,N}).
\]
Its lower and upper limits are bounded by \(-k!\) and \((k-1)!(\alpha-k)\), respectively (take \(g(t)=\alpha^{k+1}t^{k-1}e^{-\alpha t}\)). This is strictly negative for \(\alpha<k\), but its dominant clock is \(m\asymp kN/h_N\), still at the critical super-Heisenberg scale for fixed k. It is not an extension to Heisenberg times.

## Complement C. Relation to earlier work

This is a sharp-constant refinement of the existing local Fejér cap (including the earlier discussion in *BGS Spacings*, §4) and the underlying large-sieve localization principle, not a new large-sieve technique. The earlier native TRACE-1129 §4 (*Actual negative distinct-orbit cancellation for vanishing endpoint shifts*) proves the full hard-band signed limit after the stronger hypothesis \(M\log N/N^2\to\infty,\ M/N^2\to0\) via a coarser Poisson-density upper bound \(O(M/\log N)\). Here the cutoff is precisely \(M=N^2/H\asymp N^2/\log N\); the sharp constant, full local measure domination, strict negative critical bands, and exact saturation example make the endpoint inequality substantive. No claim is made that every such critical band has the complete diagonal cancellation limit, that the literal and corrected orbit amplitudes match termwise there, or that the canonical unmarked \(V_N\) has been settled.



## Equality and the microscopic clustering interpretation

For each nonzero t_0, equality F(t_0)=F(0) holds only if the positive limiting gap measure η is supported on (1/t_0)Z, by integrating 1−cos(2πt_0u). In particular F identically one requires η=δ_0; F(0)=0 forces F identically zero. The same-label contribution to η_N is N/L→0. If η([-R,R]) is positive, a positive fraction of actual labels must have order N/H neighbors at unfolded radius O(H/N): η_N of this interval is the average, over one eigenlabel, of the neighbor count normalized by H/N. The uniform sharp cap bounds every such normalized count by 1+o(1), so a fixed positive average requires a fixed positive fraction above half that average. This does not establish that the actual clustered mass is positive.

Uniqueness of the limits of all rational-endpoint hard bands is equivalent to uniqueness of the vague gap profile: every subsequence admits a limit eta; hard-band integrals determine its continuous even Fourier transform, and Fourier uniqueness determines the finite measure. If the full positive trace limit of any one fixed critical Abel test is zero along the complete tower, every profile has nonnegative continuous F with zero positive Abel integral, hence F is identically zero and eta=0. All complete signed hard and radial tests then cancel the full leading diagonal. If the sharp upper bound for a single positive-length interval is attained by a profile, F(t)=1 throughout the interval, mass eta=1 and equality F(t)=F(0) on a dense set of interval points force eta=delta_0. Conversely delta_0 saturates all such bands. Neither condition has been established on the literal map.

## Complement D. Joint macroscopic Pell-residue profiles

**Scope.** Exactly the literal fixed native map \(U_N\), \(N=41^n\), literal \(\tau=10^{-80}\), zero characteristic, \(T=5N/41\). Use the same \(H\asymp\log N\), \(L=N^2/H\) and Fejér cap (1) from the frozen complete critical clock profile. This is a single joint limiting measure theorem extending the complete signed critical-clock profile, not an assertion about isolated individual residue classes or \(m\asymp N\).

### D1. All local Pell-shifted defect measures share one mass budget

For each fixed integer \(r\in\mathbb Z\), let \(c_r=Nr/T=41r/5\) in unfolded units. With shortest centered lift modulo \(N\), define
\[
 \eta_{N,r}=\frac HN
      \bigl(y\mapsto (N/H)[y-c_r]_N\bigr)_*\nu_N ,
 \qquad \nu_N=N^{-1}\sum_{j,k}\delta_{[x_j-x_k]_N}.
\]
Thus \(\eta_{N,0}\) is exactly the defect of the scalar profile. Each shifted measure is supported in \([-L/2,L/2)\) with mass \(H\). For each fixed \(r\) the central arc and all unit shells have the same uniform mass caps as for \(r=0\), by the uniform-center version of (1). Every sequence of native dimensions therefore has a common further subsequence on which all countably many measures \(\eta_{N,r}\) converge vaguely to positive finite measures \(\eta_r\). The diagonal subsequence is over \(r\in\mathbb Z\); no test-dependent extraction is needed.

The crucial stronger property is the **single mass budget**
\[
 \sum_{r\in\mathbb Z}\eta_r(\mathbb R)\le1.                      \tag{8}
\]
For any finite nonempty set \(S\subset\mathbb Z\) and fixed \(R>0\), all intervals \([c_r-RH/N,c_r+RH/N]\) for \(r\in S\) are disjoint for sufficiently large \(N\), because their centers differ by at least \(41/5\) and \(H/N\to0\). They are contained in one fixed bounded unfolded arc \([-D,D]\), with \(D\) depending only on \(S,R\), and for large \(N\) do not cross the modular seam. The cap of the *entire* enclosing fixed arc is \((1+o_D(1))N/(H+1)\) for \(\nu_N\). Consequently for any compactly supported continuous \(0\le f_r\le1\) on \([-R,R]\),
\[
 \sum_{r\in S}\int f_r\,d\eta_{N,r}\le 1+o_D(1).
\]
Taking common vague limits and then continuous exhaustion of \(\mathbb R\) proves \(\sum_{r\in S}\eta_r(\mathbb R)\le1\). Exhaust finite \(S\) to obtain (8). The entire ordered gap measure is invariant under sign modulo \(N\), implying \(\eta_{-r}\) is the reflection of \(\eta_r\). This statement passes to the real-line vague limits because the possible lifted antipodal seam moves to \(\pm L/2\) outside every compact test.

Define
\[
 F_r(t)=\int_{\mathbb R}e^{2\pi i t u}\,d\eta_r(u),\quad t\in\mathbb R .
\]
Each is continuous, \(F_{-r}(t)=\overline{F_r(t)}\), and \(\sum_r\sup_{t\in\mathbb R}|F_r(t)|\le1\), by (8). In particular \(F_0\) is the even real scalar profile.

### D2. Exact twisted full-trace limit and the continuous joint density

For compact real BV \(w\) on \([0,\infty)\), use the exact same clock kernel \(W_L(u)=L^{-1}\sum_{m\ge1}w(m/L)e^{2\pi i m u/L}\). Let \(z_m=m/T\bmod1\). The equality
\[
 e^{2\pi i m y/N}e^{-2\pi i r z_m}
 =e^{2\pi i m (y-c_r)/N}
 =e^{2\pi i (m/L) (N/H)[y-c_r]_N}
\]
uses \(c_r/N=r/T\), \(m\in\mathbb Z\), and exact modular periodicity. It fixes the sign of the Fourier twist. As in (2) of the scalar profile,
\[
 \frac1{L^2}\sum_{m\ge1}w(m/L)
                |p_{m,N}|^2e^{-2\pi i r z_m}
       =\int_{\mathbb R}W_L(u)\,d\eta_{N,r}(u).
\]
For each fixed \(r\), the support, center cap, uniform unit-shell caps, and summation-by-parts bound (3) are identical in the **recentered** gap coordinate \([y-c_r]_N\). Thus the entire tail estimate is \(O_M(1/R)+O_M(H\log N/N)\), now with shells about \(c_r\), including any circular wrap. Compact convergence and vague limits as already proved yield
\[
 \frac1{L^2}\sum_{m\ge1}w(m/L)
       |p_{m,N}|^2e^{-2\pi i r z_m}
     \longrightarrow\int_0^\infty w(t) F_r(t)\,dt.           \tag{9}
\]
It holds on the same common subsequence simultaneously for all fixed \(r\) and all compact BV \(w\).

By the absolute uniform series guarantee from (8), the function
\[
 G(t,z)=\sum_{r\in\mathbb Z}F_r(t)e^{2\pi i r z}
\]
is real and continuous on \(\mathbb R\times(\mathbb R/\mathbb Z)\), and \(|G(t,z)|\le1\). Its \(r\)-th Fourier coefficient in \(z\) with convention \(e^{-2\pi i r z}\) is exactly \(F_r(t)\). The positive joint finite-on-compact clock/residue measures
\[
 \Xi_N=\frac1{L^2}\sum_{m\ge1}|p_{m,N}|^2\delta_{(m/L,z_m)}
\]
converge vaguely on \((0,\infty)\times\mathbb R/\mathbb Z\) to \(G(t,z)\,dt\,dz\), where \(dz\) is probability Lebesgue measure. To verify this, on every compact \(t\)-range the total mass of \(\Xi_N\) is uniformly bounded by the rectangular full trace cap from the scalar profile; the same holds for \(|G|dt\,dz\). Equation (9) handles products of a piecewise linear compact \(t\)-test and any trigonometric polynomial in \(z\). Finite sums of such tests uniformly approximate every compactly supported continuous joint test (approximate the \(z\)-dependence by uniform trigonometric approximation, and the finitely many continuous coefficient functions by piecewise linear compact functions). Use the uniform measure bounds to pass to the limit. Alternatively first establish the approximation on a fixed compact \(t\)-rectangle with a slightly larger compact cutoff; this avoids any support issue. Since \(\Xi_N\) are positive and the limiting density \(G\) is continuous, \(G(t,z)\ge0\) for all \(t>0,z\), and also at \(t=0\) by continuity. Thus the stronger complete joint constraint is
\[
                  0\le G(t,z)\le1\quad(t\ge0,\ z\in\mathbb R/\mathbb Z).       \tag{10}
\]

### D3. Actual exact W6 signed joint limit

Subtract the complete exact W6 same-geometric coefficient \(D_{m,N}^{\rm full}\) from the scalar profile's §3, including all repetitions. For compact BV \(w\) supported in \([0,B]\), the magnitude-one \(e^{-2\pi i r z_m}\) leaves all previous W6 error sums unchanged: normalized by \(L^{-2}\), the correction between \(D_{m,N}^{\rm full}\) and \(m\) is \(O_{B,w}(H^{-1}+L^{-2}+N^{-1}L^{-2})=o(1)\). For \(r=0\), the leading term converges to \(\int_0^\infty t w(t)\,dt\). For each fixed nonzero \(r\), its leading term is
\[
 \frac1L\sum_{m\ge1}(m/L)w(m/L)e^{-2\pi i r m/T}=O_{B,w,r}(T/L)=o(1).
\]
Indeed the total discrete variation of the sampled function \(t w(t)\) is bounded, and partial sums of the nontrivial geometric progression are bounded by \(2/|1-e^{-2\pi i r/T}|=O_r(T)\) for all sufficiently large \(T\). Here \(T/L=5H/(41N)\to0\). Thus the normalized positive diagonal joint measure, by the same continuous approximation on compact rectangles, converges to \(t\,dt\,dz\). In this approximation its local total mass is uniformly bounded by the W6 all-clock diagonal estimate. It follows that the actual complete distinct-geometric signed measure has the vague joint limit
\[
 \boxed{\frac1{L^2}\sum_{m\ge1} \bigl(|p_{m,N}|^2-D_{m,N}^{\rm full}\bigr)
                  \delta_{(m/L,z_m)}
       \ \longrightarrow\ [G(t,z)-t]\,dt\,dz .}               \tag{11}
\]
This holds for all compact continuous tests, with no omitted sectors. It also holds for fixed joint clock/residue rectangles \([a,b]\times I\) with \(0<a<b<\infty\) and \(I\) an arc on the unit residue circle, of any fixed endpoint conventions. Indeed the two positive measures \(\Xi_N\) and the diagonal measure have absolutely continuous limits and bounded mass on a slightly larger compact set; the rectangle boundary has zero limit mass. Approximate the indicator above and below using continuous functions supported there, then subtract the limits for the two positive measures. The same method allows compact BV weights in \(t\) multiplied by the arc indicator in \(z\). This does not assert estimates after dividing by the length of an arc that shrinks with \(N\).

In particular every limiting joint signed density is strictly negative throughout \(t>1\), **uniformly in the macroscopic Pell residue** \(z\). For the fixed rectangle the unconditional limsup is
\[
 |I|\bigl[(b-a)-(b^2-a^2)/2\bigr],
\]
and liminf is at least \(-|I|(b^2-a^2)/2\), because (8)–(11) hold on a further subsequence of every sequence and (10) is independent of the subsequence. If \(\eta_0(\mathbb R)=1\), mass budget (8) forces all \(\eta_r=0\) for \(r\ne0\), so \(G(t,z)\equiv F_0(t)\) independently of \(z\). This is a necessary structural consequence of fully saturated central clustering, not a claim that the literal spectrum saturates. If \(\eta_0=0\), integrating \(G\ge0\) over \(z\) gives \(F_0=0\), hence \(G\equiv0\) on positive times and by (9)–Fourier continuity all \(\eta_r=0\). In this case complete cancellation holds simultaneously in every macroscopic residue rectangle.

**Boundary.** The theorem supplies a joint classification and strict signed result at the critical \(m\asymp N^2/\log N\) scale, not the numerical profile \(G\) of the literal map. It neither isolates the single exact residue \(m\equiv0\bmod T\) nor evaluates the complete original \(m\asymp N\) canonical statistic. The proof uses exact twist periodicity and the literal Pell clock but no approximate replacement of \(U_N\), no random phase ensemble, and no masked orbit pair.

## Complement E. Uniform shrinking Pell-residue windows

**Scope.** Companion to the common critical \(m\asymp L=N^2/H\) clock and joint Pell-residue profile theorems, with \(H\) the actual short-trace Fejér cutoff, \(T=5N/41\), \(x_m=m/T\bmod1\), literal fixed native \(U_N\), \(N=41^n\), and exact full W6 orbit expansion. The result concerns residue arcs with length \(\ell_N\gg H/N\), containing \(\gg\log N\) consecutive residue classes, not a single exact Pell residue. It holds along the full sequence, with no profile extraction.

### E1. Growing Fourier mass budget

The existing Fejér argument actually yields the same sharp cap for any growing unfolded radius \(D_N\) satisfying \(H D_N/N\to0\), because the lower bound on the degree-\(H\) kernel is then \((H+1)(1-O(H^2D_N^2/N^2))\) on that arc, uniformly in its center. Thus its \(\nu_N\) gap mass is at most \((1+o(1))N/H\). Retain the original shortest-lift ordered-gap \(\nu_N\) and normalized measure \((H/N)\nu_N\), the latter of total mass \(H\).

For any compact nonnegative BV weight \(w\) on \([0,B]\), let \(Q_N^w\) be the positive residue measure
\[
 Q_N^w=L^{-2}\sum_{m\ge1} w(m/L)|p_{m,N}|^2\delta_{x_m}.
\]
Let \(R_N\to\infty\) be integers with \(R_N H/N\to0\). The exact twisted representation from the joint theorem gives its Fourier coefficient at integer \(r\),
\[
 \widehat Q_N^w(r)
 =\int W_L\bigl((N/H)[y-c_r]_N\bigr)\,\frac HN d\nu_N(y),
 \quad c_r=Nr/T=41r/5,\quad |r|\le R_N,
\]
where \(W_L(u)=L^{-1}\sum_m w(m/L)e^{2\pi imu/L}\). Use the kernel estimates
\[
 |W_L(u)|\le A_N:=L^{-1}\sum_m w(m/L)\longrightarrow A:=\int w(t)dt,\qquad
 |W_L(u)|\le C_w/|u|\quad(0<|u|\le L/2).
\]
For sufficiently large \(N\) the centers \(c_r\) with \(|r|\le R_N\) are exactly uniformly separated by \(41/5\) on a circular arc of length \(O(R_N)=o(N/H)\). In particular the size-one neighborhoods \(d_N(y-c_r)\le1\) are disjoint and contained in a growing enclosing arc of radius \(O(R_N+1)=o(N/H)\). Thus their **total** measure under \((H/N)\nu_N\) is \(\le1+o(1)\). Their total contribution to \(\sum_{|r|\le R_N}|\widehat Q_N^w(r)|\), after the triangle inequality inside the integrals, is at most \(A_N(1+o(1))\).

For the remaining far contribution use an estimate before integrating that does not pay a separate shell sum at each \(r\). For any \(y\) the number of these uniformly separated centers within shortest circular distance \(d\) is \(O(1+d)\) (radius-\(d\) circle arcs have length \(2d\)). Removing distances \(\le1\), the \(k\)-th closest remaining center has distance at least \(c k\) for some fixed \(c>0\), by that packing bound and the minimum distance \(1\). Therefore
\[
 \sum_{\substack{|r|\le R_N\\d_N(y-c_r)>1}}
 \left|W_L((N/H)[y-c_r]_N)\right|
 \le C_w(H/N)\sum_{k=1}^{2R_N+1}\frac1k
 \le C_w(H/N)\log(R_N+2).
\]
This covers circular wraps directly by shortest distances. Integrate against \((H/N)\nu_N\) of total mass \(H\): the total far cost is \(O_w(H^2\log(R_N+2)/N)=o(1)\). It follows that
\[
 \boxed{\quad\sum_{|r|\le R_N}|\widehat Q_N^w(r)|
                   \le \int w(t)\,dt+o(1).\quad}                \tag{12}
\]
This finite-sequence, growing-conductor bound is stronger than the fixed-\(r\) profile limit; its proof uses a single enclosing near-gap cap plus a global reciprocal-distance packing estimate.

### E2. Sharp residue-arc density at every width much larger than \(H/N\)

Let \(\ell_N\in(0,1]\) satisfy \(\ell_N N/H\to\infty\). Choose integers \(R_N\) so \(R_NH/N\to0\) and \(R_N\ell_N\to\infty\), for example \(R_N=\lfloor\sqrt{N/(H\ell_N)}\rfloor\). Convolve the positive \(Q_N^w\) with the probability-normalized residue Fejér kernel of degree \(R_N\). Equation (12) gives pointwise on the residue circle
\[
 0\le (\mathcal F_{R_N}*Q_N^w)(z)
       \le \sum_{|r|\le R_N}|\widehat Q_N^w(r)|
       \le A+o(1).
\]
For any arc \(I_N\) of length \(\ell_N\), enlarge it by \(\epsilon_N\ell_N\) on either end, capping at the entire circle, with \(\epsilon_N\to0\) and \(R_N\epsilon_N\ell_N\to\infty\). For example use \(\epsilon_N=(R_N\ell_N)^{-1/2}\). For every \(x\in I_N\), the integrated Fejér mass over the enlarged arc centered at \(x\) is at least \(1-O((R_N\epsilon_N\ell_N)^{-1})\). This follows from the usual explicit sine quotient bound \(\mathcal F_R(t)\le C/((R+1)t^2)\) for shortest circle distances \(0<|t|\le1/2\); if the enlargement is the entire circle there is no loss. The estimate includes endpoints and wrapped arcs. Integrating with the positive \(Q_N^w\), whose convolution density is bounded above as just proved, gives uniformly in the location and endpoint conventions of \(I_N\)
\[
                      Q_N^w(I_N)\le (A+o(1))\ell_N .          \tag{13}
\]
The lower bound \(Q_N^w(I_N)\ge0\) is exact. This proof is a relative estimate at the shrinking width, not merely an additive \(o(1)\) consequence of weak convergence.

### E3. Restricted actual W6 diagonal at the same relative precision

For any arc \(I_N\) of length \(\ell_N\) as above, put \(k_N=\#\{0\le j<T:j/T\in I_N\}\), with the chosen endpoint convention. Then \(k_N=T\ell_N+O(1)\), uniformly for circular arcs; in particular \(T\ell_N\to\infty\). The period-\(T\) sequence \(b_m=\mathbf1_{x_m\in I_N}-k_N/T\) has zero sum over complete periods and **every** partial sum from the initial index is bounded by \(O(k_N)\): on an incomplete period both its number of selected residues and its baseline expected count are bounded by \(k_N\). For the sampled finite sequence \(f(m/L)=(m/L) w(m/L)\), the total discrete variation including endpoints is uniformly \(O_{B,w}(1)\). Summation by parts therefore gives
\[
 \frac1L\sum_{m\ge1} b_m f(m/L)=O_{B,w}(k_N/L)=o(\ell_N),
\]
since \(k_N/L=O(\ell_N T/L+1/L)\) and \(T/L=O(H/N)\). Moreover \(k_N/T=\ell_N+O(1/T)=\ell_N(1+o(1))\). The ordinary Riemann sum tends to \(\int t w(t)dt\). Hence
\[
 L^{-2}\sum_{m\ge1} w(m/L)m\mathbf1_{x_m\in I_N}
     =\ell_N\left(\int_0^\infty t w(t)\,dt+o(1)\right).        \tag{14}
\]

Use the exact all-clock W6 diagonal error already audited in the profile theorem:
\[
 D_{m,N}^{\rm full}=m+O\left(m\theta^m+
 m^2N^{-2}e^{Cm/N^2}+N^{-1}m^3 b_0^m\right),
 \quad 0\le\theta,b_0<1.
\]
The first and third error terms sum even without the residue selection at cost \(O_{B,w}(L^{-2}+N^{-1}L^{-2})=o(\ell_N)\). On \(m\le BL\) the middle term is bounded by \(C_B m/H\) (use \(L/N^2=1/H\)), so for nonnegative \(w\) its restricted normalized cost is \(O_B(1/H)\) times the leading restricted nonnegative sum (14), hence \(o(\ell_N)\). Accordingly (14) remains valid with the actual full same-geometric diagonal. All estimates are uniform in the moving residue arc, not dependent on a limiting position.

Subtract the exact full diagonal from (13), with every distinct geometric pair retained in each selected clock slice. We obtain the unconditional relative full signed bound
\[
 \boxed{
 -\int_0^\infty t w(t)\,dt +o(1)
 \ \le\ \frac1{\ell_N L^2}
 \sum_{\substack{m\ge1\\x_m\in I_N}}\!
    w(m/L)\left(|p_{m,N}|^2-D_{m,N}^{\rm full}\right)
 \ \le\ \int_0^\infty(1-t)w(t)\,dt+o(1)
 }.                                                          \tag{15}
\]
For the hard rectangle \(w=\mathbf1_{[a,b]}\), \(0<a<b\), the interval of signed limiting bounds is exactly
\[
 \left[-(b^2-a^2)/2,\ (b-a)-(b^2-a^2)/2\right].
\]
If \(a+b>2\), the upper bound is strictly negative uniformly on *every* residue arc of length \(\ell_N\gg H/N\), equivalently any consecutive set of \(\gg\log N\) residue classes mod \(T\) of that arc size. In particular this applies to shrinking windows around the exact Pell residue, not merely a fixed positive fraction of residues or a wide average over the entire Pell clock.

**Boundary.** The scale here is still \(L\asymp N^2/\log N\), not the literal canonical \(m\asymp N\) band. We do not claim estimates for intervals of \(O(\log N)\) residue classes with arbitrary threshold constant, for the singleton \(m\equiv0\bmod T\), or that the original critical defect vanishes. In (15) the sum over all orbit pairs at a given selected clock is exact, with only the complete same-geometric subtotal removed. This is a quantitative fine-resolution corollary and strengthening of the common joint profile theorem, not a separate scalar mechanism.

For a fixed hard band [a,b] with a+b>2 the strict negative sign also holds uniformly on residue arcs of length at least K H/N for a sufficiently large fixed K depending on the band (not arbitrary K). Indeed choose R=floor(gamma N/H) with fixed positive gamma<5/41. The enclosing arc has normalized Fejér minimum tending to sinc^2(pi 41 gamma/5), so its sharp cap loses only the reciprocal of this factor. The reciprocal-distance far estimate is unchanged. For fixed enlargement epsilon, the Fejér tail outside the enlargement is at most 1/[2(R+1)epsilon ell], by sin(pi x)>=2|x| on the centered half-circle. Thus the relative positive mass upper coefficient is at most

  (b−a)(1+2 epsilon)/[sinc^2(pi 41 gamma/5)(1−1/(2 gamma epsilon K))]+o(1).

Choose gamma=c K^(-1/5), epsilon=K^(-2/5), then large fixed K makes the factor tend to one and strictly less than (a+b)/2. The relative W6 diagonal proof applies unchanged since T ell is at least a constant times H and tends to infinity. This gives strict sign even at sufficiently large fixed multiples of log N residues, but not a uniform sharp constant for arbitrary fixed K and not single residues. Here sinc(x)=sin(x)/x.
