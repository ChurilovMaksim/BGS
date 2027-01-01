# Exact sharp joint-time Lévy weak-plus-pair Sine criterion for arbitrary inputs, and the actual native logarithmic-prefix application

**General theorem.** Let $U_N$ be any deterministic or random finite unitary arrays, and $t_N\to\infty$ any simultaneous diverging microscopic cot-level Lévy times. With the original uniform independent common origin, the actual full central rank-one Lévy outputs at $t_N$ satisfy both weak unit Sine₂ convergence and all local square-count uniform integrability **if and only if**
$$
V_N(2\pi t_N,0)\longrightarrow0,\qquad
V_N(h,0)=2\sum_{m\ge1}e^{-2hm/N}\mathbb E|\operatorname{Tr}U_N^m/N|^2.
\tag{1}
$$
In particular this criterion now requires neither convergence nor any component-density assumption for the initial rooted laws, and it tests a genuinely moving height of the actual initial spectra. The necessity and sufficiency are for both weak law and pair UI; weak Sine₂ alone is not here assumed to imply (1).

**Actual native application.** For the unchanged literal odd-dimensional native $U_N$ having its maintained logarithmic short-trace prefix, the full actual auxiliary Lévy outputs at every microscopic age
$$
t_N\log N/N\longrightarrow\infty
\tag{2}
$$
have weak Sine₂ **and** ordinary pair convergence with local square-count UI. In particular these ages may be $o(N)$, such as $N/\sqrt{\log N}$. The scale cannot in general be improved from even the exact complex native logarithmic traces plus determinant alone: the maintained exact-prefix-fitted simple nonnative comparators fail weak Sine₂ at bounded $t_N\log N/N$ in this same actual Lévy perturbation. No conclusion of the original unperturbed BGS weak law or original $J_2$ follows at these diverging ages.

Inputs: refined all-time variance transport, `general_refined_Levy_Poisson_variance_transport_and_arbitrary_time_pair_relaxation.md`, SHA256 `3a6302c39696da18284023dfb0ecb631cae9cc452035904dc604ca5ec5ba6fbd`, Eqs. (8)–(10); zero raw slope and positive tiling criterion, `general_zero_raw_low_band_slope_forces_pair_UI_and_full_Levy_retrospection.md`, SHA256 `57f79008bc39d7022ee5188567ecc63149595f8e4038a44e853c2ccb9ba1fc27`; original uniform late-time gradient and unit-component candidate identification `uniform_levy_gradient_decay_and_joint_time_full_sine_relaxation.md`, SHA256 `f926f59d19139faef172a30e0a80ef40c2c6d1beceef74d72b84bd2d28793776`, §§2,4.

## 1. Uniform finite height-shift comparison

For $0<R<S$, the single circular Poisson kernel at radius $e^{-R/N}$ is pointwise at most $S/R$ times that at radius $e^{-S/N}$. To check, write $r=e^{-R/N}$, $s=e^{-S/N}$ with $0<s<r<1$. The ratio of their kernels as a function of $c=\cos(2\pi x/N)$ is
$$
\frac{1-r^2}{1-s^2}\frac{1-2sc+s^2}{1-2rc+r^2}.
$$
Its derivative has positive sign since the surviving numerator is proportional to $(r-s)(1-rs)>0$, so its maximum is at $c=1$, and equals
$$
\frac{\coth(R/(2N))}{\coth(S/(2N))}\le S/R.
$$
The last inequality follows from monotonicity of $x\coth x$ on $x>0$ (its derivative has numerator $\sinh x\cosh x-x\ge0$). Consequently for every finite array, after the positive sum over labels and uniform root expectation,
$$
0\le V_N(S,0)\le V_N(R,0),\qquad
1+V_N(R,0)\le(S/R)^2[1+V_N(S,0)] .
\tag{3}
$$
The monotonicity is immediate from the nonnegative Fourier series. Both are retained under any independent random input averaging. If $R_N\to\infty$ and $V_N(R_N,0)\to0$, then for each fixed $M<\infty$,
$$
\sup_{|d|\le M} V_N(R_N+d,0)\longrightarrow0.
\tag{4}
$$
For sufficiently large $N$ both heights are positive; for $d\ge0$ use monotonicity, for $d<0$ use (3) and ratio $R_N/(R_N-M)\to1$. Conversely, if $\limsup_NV_N(R_N+d,0)$ is bounded for some fixed positive $d$, the same argument gives $\limsup_NV_N(R_N,0)\le\limsup_NV_N(R_N+d,0)$.

## 2. Necessity

Write $R_N=2\pi t_N\to\infty$. The exact nonnegative drift-production characteristic (source Eq. (9)) implies
$$
V_N(h+R_N,0)\le V_N(h,t_N).
$$
If the outgoing rooted laws converge weakly Sine₂ with all local square counts UI, the previous zero-slope proof §3 gives actual fixed-height Poisson second-moment convergence
$$
\lim_N V_N(h,t_N)=V_{\mathrm{Sine}_2}(h)\le 1/(2h^2).
$$
Thus (3) at $R_N$ versus $R_N+h$ gives
$$
0\le\limsup_NV_N(R_N,0)\le V_{\mathrm{Sine}_2}(h).
$$
Send the independent fixed height $h\to\infty$. This proves (1).

## 3. Sufficiency: discard the distant past only after the fixed-height estimate

Suppose (1), and fix $h>0$ and $M>h$. For $\tau\in[0,t_N]$, let $v=h+2\pi(t_N-\tau)$ be the radial characteristic height. The exact variance transport is
$$
V_N(h,t_N)=V_N(h+R_N,0)+\int_0^{t_N}\mathcal P_N(v,\tau)\,d\tau,
\qquad \mathcal P_N(v,\tau)=2\sum_{m\ge1}e^{-2vm/N}P_m(\tau)\ge0 .
\tag{5}
$$
The old first term tends to zero by monotonicity and (1). For $v>M$, use the universal actual bound $\mathcal P_N(v,\tau)\le2\pi/v^2$; its integral, after the characteristic substitution $dv=-2\pi\,d\tau$, is at most $1/M$.

On $h\le v\le M$, retain the *shifted* argument in the coarse estimate of the refined source:
$$
V_N(v/2,\tau)\le V_N(v/2+2\pi\tau,0)+2/v
=V_N(R_N+h-v/2,0)+2/v.
$$
This original argument stays within a fixed bounded distance of $R_N$ for all such $v$. By (4) its variance term tends to zero uniformly in $v$ on this finite interval. The actual refined production estimate $\mathcal P_N(v,\tau)\le C v^{-2}(V_N(v/2,\tau)+1/v)$ therefore gives
$$
\limsup_N \int_{\{h\le v\le M\}} \mathcal P_N(v,\tau)d\tau
\le C'\int_h^M v^{-3}dv\le C''/h^2 .
$$
Here $M$ is fixed before $N\to\infty$, and any missing upper interval endpoint at small dimensions only reduces the nonnegative integral. Combine with the far-past $1/M$ bound, then send $M\to\infty$. We obtain the genuine outgoing fixed-height estimate
$$
\limsup_N V_N(h,t_N)\le C''/h^2,\qquad h>0.
\tag{6}
$$
It follows that the output raw low slope is zero via the previous Fejér/positive tiling theorem, giving true square-count UI and unit component density of every outgoing weak subsequential law. This does not assume or infer any local density for the initial spectra.

For weak Sine₂, use the maintained dimension-uniform reverse-Poincaré/gradient estimate on the actual finite flow (uniform relaxation source §2, Eq. (5)). Specifically for each fixed positive ratio-product root observable, on every fixed finite cot interval the integrated square of the difference between its reflected output expectation and unreflected output expectation tends to zero at $t_N\to\infty$. Jensen handles independent random inputs. For any outgoing weak limit $Q$, its just-proved unit component density allows the fixed-real-level rooted reflection continuity theorem on that same sequence of outgoing arrays. Fatou gives reflection-invariance of $Q$ for almost every real level on each compact interval, on each probe, and continuity of level expectation extends to every fixed level. A countable determining probe family and continuity of probe parameters give full fixed-phase invariance. The maintained §4 proof then identifies $Q$ as Sine₂ by its small-phase Trotter/large-time heat uniqueness argument. This stage uses only the unit-density **output**; the assumption of unit-density initial weak law in the older simultaneous relaxation theorem had been needed solely to obtain this output property, which (6) now supplies directly. Tightness uses exact finite intensity one. All outgoing weak subsequences therefore give Sine₂, with the established square UI. This proves sufficiency without a separate initial-gauge or initial-density premise.

## 4. Actual logarithmic-prefix application, with the exact native scope

For general deterministic or random arrays let positive integers $J_N\to\infty$ and suppose
$$
\sum_{m=1}^{J_N}A_m(0)\longrightarrow0.
\tag{7}
$$
The exact shifted Fejér inequality in the preceding zero-slope theorem, with a window of degree $J_N$, controls the sum of $A_m(0)$ in every consecutive block of $J_N$ positive integer clocks by $C(1+2\sum_{m\le J_N}A_m(0))=O(1)$ (eventually $J_N\ge2$). Split the Fourier expression at $J_N$ and sum the high blocks:
$$
V_N(R,0)\le 2\sum_{m=1}^{J_N}A_m(0)
   +C\sum_{j\ge1}\exp(-2R j J_N/N).
$$
Consequently (1) holds whenever $t_N J_N/N\to\infty$. Notice that no positive radial width $R$ has to be fixed in this application; the actual moving radial scale is the theorem's premise.

For the literal original all-odd pin the strongest consecutive power-saving prefix located in the maintained proof is TRACE-651 (L1), `physical_native_raw_leclerc_pressure_prefix.md`, SHA256 `7ab2df10f0fb48c62e6a7b3bccc62af8a444598e3d1eebdec68851538e7d8947`: explicitly the original fixed $\tau=10^{-80}$ in zero twist and **every sufficiently large odd dimension**, with $J_N=\lfloor(1/P+a)\log N\rfloor$ for fixed physical pressure $P$ and positive $a,b$, and $|p_m/N|\le CN^{-b}$ throughout that range. Its all-start bound (L2) remains only logarithmic, consistent with the shifted-Fejér estimate above. A simpler all-odd short trace bound is cited in `actual_exact_native_trace_prefix_cannot_give_faster_weak_heat.md`, SHA256 `0ece4c1b7097dbf64e81d9e97261e31a7d95578cf7d185b5fad98b5ecf26b54a`, §1: $J_N=\lfloor c\log N\rfloor$ with some fixed native $c>0$, and $d_N=\max_{1\le m\le J_N}|p_m/N|\le C(N^{-1/40}+J_N/N)$. Alternatively use the actual all-odd TRACE-113 strict geometric trace envelope in `native_short_trace_fejer_capacity_rigidity_and_mesoscopic_bragg.md`, SHA256 `420af21ae0542838cbfcba3ba2353d9872c8dcbbfe4e66b386aacb5a9cae1d31`, §1, and choose a sufficiently small fixed logarithmic coefficient. All give (7) for the actual native spectra. Polynomial clock results located for equal-occupation positive sectors or monitored/non-scalar returns do not bound the full unmatched signed scalar trace prefix. Thus (2) implies the actual genuine central Lévy output full weak Sine₂ and square UI at that submacroscopic diverging age.

For sharpness of the *prefix information*, the exact-fitted simple comparators in the first of those pinned native-prefix sources retain the literal determinant and every complex native trace through $J_N$, while their mode $k_N=2J_N+1$ has normalized modulus tending to one before any auxiliary perturbation. This is explicit from its §1: the centers lie within $o(1/k_N)$ of the balanced $k_N$-root comb, hence the $k_N$th phases tend uniformly to that comb's common phase. For the genuine Lévy flow, the exact holomorphic drift (raw slope source §1) is $\mathbb E q_m(U_t)=e^{-2\pi m t/N}q_m(U_0)$. Thus for these same simple exact-prefix-fitted arrays and any bounded $t_N J_N/N$, the expected modulus of that normalized moving mode stays bounded below by a strictly positive constant. The exact-fitted comparator source §3 proves that weak Sine₂ alone would instead force $\mathbb E \max_{1\le m\le C N}|q_m|\to0$ for every fixed $C>0$, so this is a genuine weak-law adverse obstruction for the exact-prefix data at critical or smaller Lévy ages. Equivalently its moving original variance cannot tend to zero in (1). The adverse arrays are not the literal pin and do not retain its actual long primitive action structure. The new unconditional native result concerns full **perturbed** weak-plus-pair Sine₂, never the original unperturbed BGS or original canonical $J_2$ at zero age.
