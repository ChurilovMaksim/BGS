# Native pressure-zero action dephasing and exponentially small signed half-period repeats

**Claim:** BGS-TRACE-1132.

**Status.** Signed bound for the actual unmarked corrected orbit trace, not its primitive leading sum. Earlier [TRACE-684, equation W17](physical_native_split_line_fejer_bridge.md) proves exponential signed repeat suppression for the older exact Wiener/comb coefficients, including the unmarked scoped physical clock band. The present construction instead treats the explicit corrected phase of [TRACE-765](physical_native_corrected_prequantum_bridge.md) at every clock, via an independently damped real packet lift, and proves an analytic zero-preserving primitive-only corrected determinant. Fix \(\tau=10^{-80}\), the original \(F=C_\tau L\), zero character on the given odd \(N=41^n\), and the unchanged TRACE-765 calibrated holonomy and 31-coordinate Riccati–feedback extension.  This uses the same real packet transfer estimate and graph trace as TRACE-765 §§B–D,G, with a different scalar weight and no approximation of a physical even-dimensional band.

## Auxiliary damped transfer at arbitrary integer level

For each large positive integer \(\ell\), use the same torus connection line at level \(\ell\), with transition functions
\[
 u(z+n)=(-1)^{\ell n_1 n_2}\exp(-i\pi\ell \sigma(n,z))u(z).
\]
For \(\ell=2N\) this is exactly the tensor square of the given level-\(N\) line, including its zero character. Calibrate the bare and Hamiltonian lifts at level \(2N\) by this tensor square, so the prequantum holonomy at level \(2N\) of a period-\(m\) orbit is precisely the square of its actual level-\(N\) holonomy. For other positive integers one can choose the analogous tensor power of the unit line and ignore its common unit phase in absolute bounds. No corrected fibre phase is included in this choice of line lift.

Keep exactly the horizontal prequantum transport and vertical map \(\mathcal R\) of TRACE-765, and take scalar rate \(c\,b/\ell\) on the kick, with **no** \(a\) rate and **no** bare \(\sqrt\lambda\) normalization. Here \(c\) is real in a fixed bounded range, e.g. \(|c|\le4\), and \(a,b,\lambda\) are the exact quantities of TRACE-765. Denote the transfer by \(\mathcal T_{\ell,c}\). It is compact/trace class on the same anisotropic real packet–vertical Hilbert space, and
\[
 \|\mathcal T_{\ell,c}\|_1\le C\ell,\qquad
 \|\mathcal T_{\ell,c}^{j}\|\le C .6^{j}.
\tag{A}
\]

Here is the verification that removal of the half-density and doubling the level are legitimate in the input estimates. In TRACE-765 §B the gauge \(v=e^{i\pi\ell qp}u\) is q-periodic with the twist \(v(q,p+1)=e(\ell q)v(q,p)\) at **every** integral level: translations by each coordinate generator introduce no extra parity sign. The Zak decomposition into \(\mathbb C^\ell\otimes L^2(\mathbb R)\), ordinary-half guiding Weyl formula and transverse \(S_d\) therefore follow by the same direct calculation for even \(\ell\). The guiding Weyls still satisfy \(W_d^*=W_{-d}\) by direct reindexing at any integral level, so their kick \(K_t\) is unitary for real \(g\). The fixed \(L\equiv I\bmod2\) preserves the line transition cocycle for either parity. Its connection-preserving pullback decomposes as a unitary guiding metaplectic factor times the same continuous transverse squeeze (its scalar phase is the chosen one); this is the same covariance and irreducibility argument as §B, and no spectral claim for an even physical quantization is needed.

After this split the bare transfer is the same \(U_\ell^{\mathrm{aux}}\otimes D\otimes D_v\) of TRACE-765 §D, **multiplied by \(\lambda^{-1/2}\)**, where \(U_\ell^{\mathrm{aux}}\) denotes the auxiliary unitary guiding bare times kick. This removes the previously inserted bare \(\sqrt\lambda\). The kick residual generator in the notation of TRACE-765 §C is
\[
 \sum_d K_t^{-1}W_dK_t\otimes
 \{g_d F_{\varepsilon,d}+e^{\varepsilon S_d}[
                 -\mathrm{div}(\widehat V_d\,\cdot)+c\varepsilon^2\widehat b_d]\},
 \qquad \varepsilon=\ell^{-1/2}.
\]
It is the same exact real displacement and vertical transport, deleting \(g_d a_d\) and multiplying the bounded scalar feedback by c. In particular the skew-adjoint output scalar subtraction for \(F_{\varepsilon,d}\) is entirely unchanged. Removing one bounded polynomial term and multiplying the other by at most 4 affects only an absolute factor in the Gaussian/weighted Schur estimates of §D; the degree/shift bounds, radius gain, and density justification are unchanged. For example multiplying the displayed form and full-generator safety ceilings by 10 is already enough; the resulting kick-vs-identity discrepancy after the bare gain is below \(10^{46}\tau\), while the fixed radius gaps have unchanged trace-class factorization \(O(\ell)\). This proves the claimed trace-norm bound, and the same uniform tiny norm perturbation of the scaled bare model. The latter has a uniform resolvent on \(|w|=.6\) and outside: scale by \(\sqrt{\lambda}\), so \(|w|\sqrt\lambda>1.44>1\), and use the explicit vacuum plus contracting-power bound in §D (equivalently its convergent resolvent geometric series with the vacuum split). The perturbation is far smaller than the inverse of that fixed resolvent bound. The contour therefore encloses the whole spectrum and gives (A), via the Cauchy power formula. No transverse Taylor cancellation or outer-band conditioning is invoked.

The exact graph trace proof of TRACE-765 §G uses the real approximate identity and analyticity/contraction in the same vertical variables; the only altered part is the scalar amplitude. It gives exactly
\[
 \operatorname{Tr}\mathcal T_{\ell,c}^{m}
  =\sum_{F^m x=x}
 \frac{ a^{\mathrm{pq}}_{m,x}(\ell)\exp(c B_{m,x}/\ell)}
      {|\det(I-DF^m(x))|\det(I-D\mathcal R_x^{(m)})},
\tag{B}
\]
where \(a^{\mathrm{pq}}(\ell)\) is the true holonomy at this level. The missing \(\sqrt{\Lambda_m}\) in the numerator is precisely the missing scalar \(a\) and bare \(\sqrt\lambda\), not a change to the actual derivative of \(F\) or \(\mathcal R\). Since \(B\) is purely imaginary on true cyclic lifted fibres, dropping the vertical determinant has absolute error \(O(.2^m)\sum_x|\det(I-DF^m(x))|^{-1}=O(.2^m)\). The last positive sum is \(O(1)\) by the existing W6 squared-amplitude orbit mass. From (A) and trace norm, for this full pressure-zero weighted holonomy sum,
\[
 \left|\sum_{F^m x=x}\frac{a^{\mathrm{pq}}_{m,x}(\ell)
                    \exp(cB_{m,x}/\ell)}
                              {|\det(I-DF^m(x))|}\right|
 \le C\ell\, .6^m .
\tag{C}
\]
The term \(|\operatorname{Tr}\mathcal T^m|\) uses \(\|\mathcal T\|_1\|\mathcal T^{m-1}\|\), so a fixed extra factor \(1/.6\) is absorbed. This is a genuine exponentially long signed estimate at the full inverse unstable weight, not the half unstable weight of the primitive physical trace. It is also an actual action Fourier coefficient bound at \(c=0\), uniformly for high integral frequencies. It does not assert absolute phase cancellation of full half-density orbit sums.

## Exact half-period component of the original odd-level corrected trace

For \(x\in\operatorname{Fix}F^m\), let
\[
 H_N(m)=\sum_{F^m x=x} a_{2m,x}\,a^{\mathrm{pq}}_{2m,x}(N)\,
                       \exp(B_{2m,x}/N).
\]
This is their exact contribution to the actual period-\(2m\) sum: \(a^{\mathrm{pq}}_{2m,x}(N)=a^{\mathrm{pq}}_{m,x}(2N)\) by the tensor-square choice, and \(B_{2m,x}=2B_{m,x}\) by uniqueness of the periodic vertical fibre. Apply (C) at \(\ell=2N,c=4\), which keeps **exactly** the physical feedback phase \(2B_{m,x}/N\). Finally
\[
 a_{2m,x}=\frac{\Lambda_{m,x}^{-1}}{1-\Lambda_{m,x}^{-2}},\qquad
 |\det(I-DF^m(x))|^{-1}
   =\frac{\Lambda_{m,x}^{-1}}{(1-\Lambda_{m,x}^{-1})^2}.
\]
Their ratio is \(1+O(5^{-m})\) uniformly. W6 controls the absolute total error of the amplitude substitution, so
\[
 \boxed{|H_N(m)|\le C N\, .6^m.}
\tag{D}
\]
At an arbitrary period s, all proper orbit divisors other than its half divisor are \(\le s/3\), hence their combined absolute contribution is \(O(s5^{-s/6})\) by the already established repeat-amplitude inequality; to avoid double counting, subtract the half-period set first, which only restricts the other absolute sums. Therefore
\[
 |p_N(s)-p_N^{\rm prim}(s)|\le C N\, .6^{s/2}+C s\,5^{-s/6}.
\]
This strengthens the absolute O(1) repeat control for the explicit corrected orbit series to a signed all-clock exponential tail; the separate older exact W17 band result is credited above. It does not estimate the dominant primitive sum or prove a finer spectral cap. The mechanism also applies to unbalanced holonomy harmonics of strictly full-inverse-unstable weighted actual orbit sectors, but it does not apply just by declaring the primitive half-density weight to be full inverse unstable weight.


## Primitive-only actual orbit determinant with exactly the same outer zeros

Let \(p_N^{\rm prim}(s)\) keep only exact primitive-period trajectories in the corrected orbit trace, and \(d_N(s)=p_N(s)-p_N^{\rm prim}(s)\). Estimate (D) and the other short-divisor bound give
\[
 |d_N(s)|\le C N(\sqrt{.6})^s+C s\,5^{-s/6}.
\]
The earlier positive W6 estimate also gives \(|d_N(s)|\le C\) at all clocks, independently of N (only the half-period term is not absolutely exponentially small). Choose any fixed \(1<R<1/\sqrt{.6}\), since \(5^{-1/6}<\sqrt{.6}\). Then \(L_{\rm rep,N}(z)=\sum_{s\ge1}z^s d_N(s)/s\) is holomorphic on the common fixed disk \(|z|<1/\sqrt{.6}\). For every such fixed R there is \(\delta_R>0\) with
\[
 N^{-1}\sup_{|z|\le R}\big(|L_{\rm rep,N}(z)|+|z L'_{\rm rep,N}(z)|\big)
       \le C_R N^{-\delta_R}.
\]
Indeed use the uniform O(1) bound below \(s=c_R\log N\), with \(c_R\log R<1/2\), and the signed exponential bound above, absorbing the second summand's factor s by its strictly smaller exponential base. The normalized tail from the first summand is \(O((R\sqrt{.6})^{c_R\log N})\). This estimate uses no short physical trace cancellation.

The primitive-only corrected orbit determinant, defined by its convergent germ \(\exp(-\sum z^s p_N^{\rm prim}(s)/s)\), continues as
\[
 Z_N^{\rm prim}(z)=Z_N(z)\exp L_{\rm rep,N}(z)
\]
throughout that disk. The previous all-clock corrected determinant extension has radius \(.54^{-1}>1/\sqrt{.6}\), so every corrected outer zero is preserved exactly, with its multiplicity, and the factor introduced by deleting every repeat is zero-free. In particular all uniform microscopic zero matching and sharp count-law transfers for the corrected orbit determinant continue to hold for this primitive-only analytic factor, with the displayed log-derivative error if one uses its direct Fourier/phase formula. None evaluates those physical zeros or their signed primitive correlations.


## Exact primitive cycle factors, count-law transfer and Pell tower exclusion

### 1. Exact repeat decomposition, including the cyclic correction

For a primitive real classical orbit \(\gamma\) of period \(d\), denote its expanding multiplier by \(\Lambda_\gamma>0\), its level-one lifted geometric holonomy by \(\omega_\gamma\in\mathbb S^1\), and its corrected scalar orbit integral on the unique cyclic fibre by \(B_\gamma\) (using the coefficient \(B/N\) in TRACE-765's corresponding normalization). The common guiding scalar may be absorbed into an \(N\)-dependent constant \(\zeta_N^d\), one fixed scalar per step. Put
\[
 \eta_{\gamma,N}=\zeta_N^d\,\omega_\gamma^N e^{B_\gamma/N}.
\]
The phase from the actual corrected lift is multiplicative around the primitive loop, not an independently chosen branch of the angle at each repetition. Indeed the horizontal phase is the exact prequantum circle-bundle holonomy, including the deck cocycle, so iteration raises it to a power. The \(s d\)-periodic vertical fixed point above a d-cycle is the same as the d-periodic vertical fixed point: the d-step vertical map is a strict contraction, and its iterate has the same unique fixed point. Thus the cyclic correction is exactly \(sB_\gamma\), not an asymptotic replacement, and \(\Lambda_{sd}=\Lambda_\gamma^s\). TRACE-765 §J proves \(B_\gamma\) purely imaginary on this cyclic fibre, so \(|\eta_{\gamma,N}|=1\). These identities also follow directly by multiplying the time-one weights of the corrected trace formula. In dimension two its real denominator is \(\sqrt{|\det(I-DF^{sd})|}=\Lambda_\gamma^{s/2}(1-\Lambda_\gamma^{-s})\), from area preservation and positive unstable multiplier. There are exactly d roots representing this primitive orbit in \(\operatorname{Fix}F^{sd}\). Consequently
\[
 p_N(m)=\sum_{d\mid m}\ \sum_{\gamma:\,|\gamma|=d}
    d\,\frac{\eta_{\gamma,N}^{\,m/d}\Lambda_\gamma^{-m/(2d)}}
                {1-\Lambda_\gamma^{-m/d}} .                         \tag{1}
\]
The modulus-one factor retains the scalar and full order-\(1/N\) phase.

### 2. Absolute repeat bound and the literal tower obstruction

The adapted unstable cone gives \(\Lambda_\gamma\ge 5^d\), and
\[
              \sum_{|\gamma|=d} d\,\Lambda_\gamma^{-1}\le C
              \quad\text{uniformly in }d.                          \tag{2}
\]
Use the existing [stability-weighted periodic theorem (T)](weighted_periodic_equidistribution.md) with the observable one: the full fixed-root sum of inverse stability determinants is uniformly bounded, and it majorizes the primitive sum in (2).

For \(d<m\) dividing m, \(d\le m/2\), so use \((1-\Lambda_\gamma^{-m/d})^{-1}\le C\) and retain the excess unstable power:
\[
 \sum_{\gamma:\,|\gamma|=d}
      d\,\frac{\Lambda_\gamma^{-m/(2d)}}{1-\Lambda_\gamma^{-m/d}}
        \le C\,5^{-(m/2-d)}.
\]
Summing the geometric series over even the larger set of all integers \(d\le m/2\) gives a **uniform \(O(1)\) bound on the total absolute imprimitive amplitude, unnormalized, per clock**, independent of N and of all phases. If all repeats have order \(\ge3\), then \(d\le m/3\), and the bound is \(C5^{-m/6}\). Thus the only possibly \(O(1)\) term ordinarily is a double repeat; replacing its denominator by one costs exponential \(O(5^{-m})\) times (2).

At the exact first Pell clock \(T_n=5\cdot41^{n-1}\), every proper divisor is at most \(T_n/5\). The entire repeated corrected trace is therefore \(O(5^{-3T_n/10})\) before trace normalization. The particular incoming period \(T_{n-1}=T_n/41\), when \(n\ge2\), contributes at most \(C5^{-(41/2-1)T_{n-1}}\). Its \(N\)-dependent horizontal phase at level \(N_n\), \(N_n=41N_{n-1}\), uses \(41^2N_{n-1}\) times the primitive holonomy angle, while the cyclic \(41\)-fold correction has exactly \(41 B_\gamma/N_n=B_\gamma/N_{n-1}\). Thus the structural phase formula and the amplitude are not those of the lower-level signed complete return; accidental equality modulo $2\pi$ for an individual phase is not excluded. On the first Pell tower,
\[
 q_{T_n}=\frac{T_n}{N_n}\sum_{\gamma:\,|\gamma|=T_n}
                 \eta_{\gamma,N_n}\Lambda_\gamma^{-1/2}
                +O(N_n^{-1})+O(N_n^{-1}5^{-3T_n/10}),                \tag{3}
\]
using TRACE-765's actual corrected comparison and absorbing the primitive stability factor omission (see below). In particular any persistence of the certified finite n33 first-return floor, which would drive the long-window void witness, requires cancellation control on new genuinely primitive \(T_n\)-orbits: literal repetitions of lower-level orbits cannot carry it. This obstructs one specific proposed tower passage, not every possible continuity argument involving primitive transport.

Prior art in the project: TRACE-827 `physical_native_exact_geometric_level_one_amplifier.md` and `physical_native_global_odd_level_shift_action_localization.md`, and `physical_native_signed_soft_assignment_variation.md`, as well as the unmarked ledger in `physical_native_negative_ap_relinked_primitive_family.md`, already use this \(O(1)\) imprimitive amplitude in the canonical band, including pressure zero for double repeats. It is not a new unmarked-band imprimitive estimate. The improvement here is the **all-clock corrected** exact cyclic phase and arithmetic tower statement, its quantitative transfer to the entire local count law, and the precise primitive Euler product factor below.

### 3. Exact primitive Euler product factor, and dropping also its repeats for count statistics

Write
\[
 \mathcal P_N(z)=\prod_{\gamma\ {\rm primitive}}
        (1-z^{d_\gamma}\eta_{\gamma,N}\Lambda_\gamma^{-1/2}),\quad
 \mathcal S_N(z)=\prod_{\gamma\ {\rm primitive}}\ \prod_{\ell\ge1}
        (1-z^{d_\gamma}\eta_{\gamma,N}\Lambda_\gamma^{-(\ell+1/2)}).
\]
In a fixed small disk the logs converge absolutely by the standard fixed-point count and unstable multiplier. Expand \(\log(1-w)\) and the geometric denominator of (1). Exactly
\[
                         Z_N(z)=\mathcal P_N(z)\,\mathcal S_N(z).
\]
The factor \(\mathcal S_N\), unlike the principal factor initially, converges absolutely and is zero-free throughout \(|z|<\sqrt5\), with \(\log\mathcal S_N\) and \(z(\log\mathcal S_N)'\) uniformly bounded on smaller closed disks. Indeed \(\sum_{\ell\ge1}\Lambda_\gamma^{-(\ell+1/2)}\le C5^{-d_\gamma/2}\Lambda_\gamma^{-1}\), and (2) bounds the d-group by \(C d^{-1}(|z|/\sqrt5)^d\); the derivative simply removes \(d^{-1}\). All factors individually stay strictly in the zero-free log branch since \(|z|^d \Lambda_\gamma^{-3/2}<1\) on this disk. Thus \(\mathcal P_N=Z_N/\mathcal S_N\) has the same analytic continuation and all the same relevant zeros in the corrected theorem's disk \(|z|<.54^{-1}<\sqrt5\). This removes the stability denominators **exactly up to a nonvanishing analytic factor**, not by perturbing roots. The formal repeats are part of this principal Euler product.

For sharp-count approximation one can discard also the repeats from the *series*, The signed all-clock estimate above now also gives analytic zero preservation for this further truncated exponential, on the smaller common fixed disk; its additional primitive denominator deletion has a zero-free factor since the coefficient error is exponentially small. Define the strictly primitive coefficient
\[
             p_N^\circ(m)=m\sum_{\gamma:\,|\gamma|=m}
                                  \eta_{\gamma,N}\Lambda_\gamma^{-1/2}.
\]
By §2 and (2), \(|p_N(m)-p_N^\circ(m)|\le C\) for every m,N: subtracting the primitive denominator costs at most \(C5^{-m/2}\), and the all-clock imprimitive bound handles the rest. The stronger first-Pell error uses its min divisor 5 as in (3). For any real periodic \(f\in L^2([0,N])\), define \(\mathscr W_{f,N}\) by the doubled-Abel formula of the corrected count note, with \(\int f\) and \(\int f(u)e^{2\pi i m u/N}du\) in place of interval mass and coefficient. Replace \(p_N\) there by \(p_N^\circ\) to define \(\mathscr W_{f,N}^\circ\). Exact Parseval in the uniform origin and \(|2r^m-r^{2m}|\le1\) give
\[
 \|\mathscr W_{f,N}-\mathscr W_{f,N}^\circ\|_{L^2(dx/N)}^2
  \le \frac C{N^2}\sum_{m\ge1}
      \left|\int_0^N f(u)e^{2\pi i m u/N}du\right|^2
  \le \frac C N \|f\|_{L^2(du)}^2 .                                \tag{4}
\]
For real f the exact doubled positive-and-negative coefficient factor is 2. This bound is uniform even as the positive smoothing width \(a_N\downarrow0\) in its allowed corridor, because it uses absolute squared summability of the repeat deletion itself. It is a nontrivial control of the full local random count, not just of one radial functional or one time band.

In particular for a fixed interval I, the probability of primitive deletion changing the rounded sharp count comparison at threshold \(1/4\) is \(O_I(1/N)\) by (4). Combining it with the original doubled-Abel sharp-vs-smoothed \(L^1\) comparison proves the same quantitative count-vector/void transfer to strictly primitive amplitudes: the total error is \(O_I(a_N+(N a_N)^{-1}+N^{-\delta}+N^{-1})\) for the stated old error exponent, or whatever stronger full-orbit count transfer is independently available. Use a union bound for several windows. At canonical Heisenberg clocks, normalized trace repeat-removal has \(\ell^2=O(N^{-1/2})\); Cauchy with the actual \(V_N=O(N/\log N)\) gives the familiar additive \(o(1)\) canonical energy comparison. Neither comparison supplies a native limit or decay of the purely primitive signed sum.
