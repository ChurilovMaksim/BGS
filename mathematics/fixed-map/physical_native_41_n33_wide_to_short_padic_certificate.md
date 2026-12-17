# Same-seam physical comparison from the wide Born model to the appended width-\(100\) model

This is the wide-to-short annex for [TRACE-834](physical_native_41_n33_full_four_clock_form_factor.md). It bounds the **complete** physical demodulated traces of the original zero-character map at \(N=41^{33}\) and \(\tau=10^{-80}\) by comparison to a specified short linear band with the entire inherited quadratic correction. It does not calculate the target trace and does not drop the inherited correction. The separate common diagonal bound is proved in [the diagonal annex](physical_native_41_n33_common_diagonal_certificate.md).

## 1. Operators and statement

Use the exact map of [Fixed model and normalization](fixed_map_path_model.md). Put
\[
 p=41,\quad N=p^{33},\quad T=5p^{32},\quad s=N\tau,\quad
 \kappa=s^2T,\quad \Gamma=2^{80},\quad J=100,\quad L=2000 .
\]
The scalar bare return satisfies \(M_N^T=\omega I\); write
\(q_k=\overline\omega^{\,k}\operatorname{tr}_N U_N^{kT}\).
Bare phase projections have the complete multiplicity
\(8\sum_{a=0}^{32}\mathbf1_{p^a\mid r}+\mathbf1_{r=0}\). All norms below are normalized Schatten norms.

Let \(V_h=sT\Pi_h(A_N)\) be the cyclic bare energy mode \(h\), and use the two-sided notation \(V_{(C,S]}=\sum_{C<|h|\le S}V_h\), \(V_{\le C}=\sum_{|h|\le C}V_h\). On a chosen opening seam, \(D\) is the diagonal of unwrapped \(2\pi r\) in all bare eigenspaces, and a prime indicates a cyclic mode restricted to its actual signed hop on that interval. For opened nonzero modes define \((\mathcal IX)_h=-X_h/(2\pi h)\), with \((\mathcal IX)_0=0\); thus \([D,\mathcal IX]=-X_{\rm off}\). The identical signed multiplier on a cyclic mode is also denoted \(\mathcal I\), with the branch of \(h\) fixed by the finite band. Opening and this multiplier commute.

Take the optimized physical path down through
\[
 \Gamma,\ 2^{75},\ldots,2^{20},\ 27552,\ 2000
\]
and **append** the additional step \(2000\to100\). At each step the inherited correction is the open final output of the cyclic sum of all actual quadratic stage contributions, together with the retained flat term from the first coarse stage. Thus the target is
\[
 H_{100}=D+V_{\le100}'+B_{100}',\qquad
 B_{100}=B_{100,0}+B_{100,\rm off}.
\]
No alternate path to width \(100\) is used in this theorem. For the uniform common-seam average \(\langle\ \rangle\) the following strict estimates hold at \(k=11,12,13,14\):
\[
\begin{split}
 |q_k-\langle\operatorname{tr}_N e^{ikH_{100}}\rangle|
    &<.02060\,k/13,\\
 |\langle\operatorname{tr}_N e^{ikH_{100}}\rangle-
  \langle\operatorname{tr}_N e^{ik(D+V_{\le100}'+B_{100,0})}\rangle|
    &<.015785\,k/12 .                                                   \tag{1}
\end{split}
\]
The second line removes \(B_{100,\rm off}'\) only by gauge comparison; it preserves the entire inherited diagonal.

## 2. Exact inherited coefficient, split defects, and opening

For a step \(S\to C\) the cyclic quadratic retained output is
\[
 Z(S,C)=\Pi_{\le C}\left([V_{\le C},\mathcal I V_{(C,S]}]
              +\tfrac12[V_{(C,S]},\mathcal I V_{(C,S]}]\right).          \tag{2}
\]
This is the retained correction in the physical normal form of [TRACE-813](physical_native_41_n33_full_M_orbit_local_trace.md); the input linear modes are always the original \(V_h\). In particular the zero part is
\[
 Z(S,C)_0=-\frac1{4\pi}\sum_{C<|h|\le S}\frac{[V_{-h},V_h]}h.            \tag{3}
\]
The terms \(|h|\le C\) restored by the final Born zero give a common coefficient through \(\Gamma\); the first coarse flat part is kept separately. Formula (3) uses neither equality of different paths' offsite terms nor commuting of the inherited diagonal with a short gauge.

One can recombine the absolute \(B_C\) into the direct term \(Z(\Gamma,C)\), the original flat restriction, and exact split defects. For an unordered pair \(|a|<|b|\) with both \(|a|,|b|>C\), output \(\nu=a+b\), the direct coefficient of \([V_a,V_b]\) is \(-(1/b-1/a)/(4\pi)\). If an intermediate cut separates these legs, the actual coefficient is \(-2/(4\pi b)\), from the single stage removing \(b\); it differs by
\[
 -\frac{\nu}{4\pi ab}.                                                   \tag{4}
\]
A pair is counted only once even if some path had several separating cuts. For our two absolute recombinations, the internal cut spacings exceed the final width of the corresponding output, so there is at most one. Pairs with \(|a|\le C\) or equal absolute legs have no split defect. For \(\nu>0\), a separating cut \(S_1\) has
\[
 b=h>0,\qquad a=\nu-h<0,\qquad S_1<h\le S_1+\nu.
\]
For negative \(\nu\) reverse the two signed hops. The two recombinations needed here have small internal cut lists \(\{27552\}\) at final width \(2000\), and \(\{27552,2000\}\) at final width \(100\), in addition to all \(2^{75},\ldots,2^{20}\). Every such cut is included in the absolute norms. More generally, to compare two distinct paths at the same width, subtract the two exact indicators for whether a pair is separated, not two positive ledgers that overlook overlapping cut intervals. For (1) there is **no different-path correction**: the model is explicitly appended.

For each early cut with \(S_1\ge2^{20}\), there are at most \(|\nu|\) lags in the interval for a fixed output. [TRACE-815](physical_native_41_n33_two_energy_signed_cutoff.md) gives \(\|V_h\|_4^4<1.443\) uniformly, so the normalized HS of a single unordered commutator is at most \(2\sqrt{1.443}\). Formula (4) yields respective HS norm and high-inverse bounds
\[
 \frac{\sqrt{1.443}}{2\pi}\,
 \frac{(2\sum_{\nu=1}^C\nu^4)^{1/2}}{(S_1-C+1)(S_1+1)},\qquad
 \frac{\sqrt{1.443}}{4\pi^2}\,
 \frac{(2\sum_{\nu=1}^C\nu^2)^{1/2}}{(S_1-C+1)(S_1+1)}.                  \tag{5}
\]
Sum them over all the early cut widths; the flat per-mode bound is added separately. The zero part of \(B_C\) uses the direct signed coefficient bound of the hard-band antecedent; (4) vanishes there.

**Product opening lemma.** On every matrix column of fixed bare phase, \(V_aV_b\) goes through the same intermediate phase, irrespective of the source/intermediate multiplicities. Hence \(V'_aV'_b\) is \(V_aV_b\) multiplied on the right by the input-phase indicator that both literal hops are retained. Opening the single net mode \(V_aV_b\) instead gives its net-hop input mask. Their difference is the *same* cyclic product times a signed input-phase mask, supported on the union of the two intermediate crossing events and the net crossing event. For an individual input phase the fraction of seams in that union is at most \((|a|+|b|+|a+b|)/T\). Squaring and summing the columns proves
\[
 \bigl(\mathbb E_{\rm seams}\|V'_aV'_b-(V_aV_b)'_{\nu}\|_2^2\bigr)^{1/2}
 \le \sqrt{4L/T}\,\|V_aV_b\|_2,\qquad |a|,|b|\le L.                     \tag{6}
\]
All charges can be averaged on the **same** global seam. By the fourth moment, and triangle in \(L^2\) of this seam variable, any directed single-product sum with weight at most \(1/(2\pi |b|)\) changes by at most
\[
 \sqrt{4L/T}\sqrt{1.443}\,(2L+1)(2L)/(2\pi)<2\cdot10^{-18}.
\]
Extra mode projections and inverse divisors do not enlarge this bound. Adjoints and the few conversions needed below are covered by \(10^{-16}\) in the per-time nuclear certificate. This is not a claim that opening two separate factors contracts the norm of their product.

## 3. Orthogonal Weyl norm bounds modulo \(p^2\)

This section proves the norm-base reduction in the replay. It applies to every raw mark and every phase multiplicity. Use the standard split diagonalization with \(\rho=\sqrt2\equiv17\pmod p\), \(\lambda=3+2\rho\), and \(T=5p^{32}\), as in the bare-period input of [TRACE-786](physical_native_41power_two_clock_weights.md). In the modular Weyl convention
\[
 V_h^{(a)}
   =s\sum_{j=0}^{T-1} e_T(-hj)\,W_{\Lambda^j a},
\]
up to simultaneously reversing the sign of all mode indices. The coefficient of raw mark \(a\) is the exact centered coefficient in the fixed map, with absolute sum \(<1.151\), and \(\Lambda\) dilates split coordinates by \((\lambda,\lambda^{-1})\). In a single ordered product \(V_{\nu-h}^{(b)}V_h^{(a)}\), a relative lag \(z=\lambda^\ell\) gives the output label
\[
 w(z)=(u z+x,v/z+y),\quad
 P(z)=(u z+x)(v/z+y)=uv+xy+uyz+xv/z                                    \tag{7}
\]
for the split input labels \((u,v),(x,y)\). The coefficient is a lag kernel in \(h\), times the Weyl midpoint phase and the common \(\nu\)-projected Cartan orbit sum of \(w(z)\). In particular the phase multiplying a fixed \(h\) has \(h\)-dependent part \(e_T(-h\ell)\); the midpoint phase for a fixed lag is independent of \(h\). The primitive orbit has \(T\) distinct Weyl labels; its normalized HS factor including the \(s^2\) prefactor is \(\kappa/\sqrt T\). Orthogonality here is of actual finite Weyl labels, not of guessed spectral values.

### Regular primitive bins

Separate primitive orbit outputs by \(P(z)\bmod p^2\), with one additional orthogonal bin for all divided outputs. All such spaces are invariant under common dilation and the mode projection. The group modulo \(p^2\) has order \(T_2=205\). For a fixed \(\ell\bmod205\), the lag sequence has length \(T/205=p^{31}\). At each given output \(\nu\), the exact harmonic kernel \(F_{\nu,\ell}=\sum_h f_\nu(h)e_T(-h\ell)\) has support width at most \(2\Gamma<p^{16}\), and hence is unaliased on this progression:
\[
 T^{-1}\sum_{\ell\equiv\ell_0\ ({\rm mod}\,205)}|F_{\nu,\ell}|^2
      =\frac1{205}\sum_h|f_\nu(h)|^2.                                   \tag{8}
\]
All support claims apply to the **actual finite** kernels; extension of a final positive squared-energy sum never precedes Parseval.

For a depth-zero primitive regular output, the quadratic norm equation (7) has at most two simple roots. Its only possible partner of \(z\) is \(z'=(xv)/(uyz)\). Count a potential two-fold same-orbit contribution only if the partner lies in the residual Cartan group and its two reduced output coordinates agree after a dilation in that group. Both one-coordinate-zero cases are checked directly by the nonzero other coordinate; a zero/nonzero disparity cannot reflect the same orbit. The exact mod-\(p\) multiplicity bound \(m(z)\in\{1,2\}\) can therefore weight the mod-\(p^2\) catalog in (8). A primitive label of norm zero mod \(p^2\) still belongs to a primitive bin, not to the separate divided bin.

### Tangent primitive bins

For a noninverse raw pair the unique critical Cartan residue, if it exists, is a square root \(z_*^2=xv/(uy)\) modulo \(p\) in the order-five subgroup, with a unique such residue since the subgroup order is odd. Lift it by Hensel. The identity
\[
 P(z)-P(z_*)=uy(z-z_*)^2/z                                              \tag{9}
\]
puts every tangent lag in the same mod-\(p^2\) norm bin, with no depth-zero regular lag in that bin. At exact tangent depth \(t\le16\) each full orbit fiber comes from at most two progressions of \(p^t\) lags. This follows by factoring the norm quadratic with its reflection: each root ball has modulus \(p^{33-t}\); for the terminal \(v_p(z-z_*)\ge17\) group there is one such ball of size \(p^{16}\), treated at effective \(t=16\). The noninverse tangent output has unit first coordinate: its vanishing at the critical residue would, by the tangent equality, also make the other coordinate vanish, which is the exact inverse alignment case treated separately.

Set \(c=(2\rho)^{-1}\), \(\eta=p^{-1}\log(\lambda^5)\), with the symplectic factor \(c\) included as appropriate in the split labels. For an increment of the lag by \(jT/p^t\), the multiplier changes by \(1+p^{33-t}j\eta\) modulo \(p^{33}\). The change in first output coordinate relative to its value is \(p^{33-t}j\eta\theta\), with \(\theta=(uz_*)/(uz_*+x)\bmod p^t\). This is the common-dilation rephasing of its projected orbit at \(\nu\). The Weyl midpoint changes by the character with slope \(\rho_t=\eta u y z_*\bmod p^t\) in true symplectic coordinates (or \(\eta c u y z_*\) in the unscaled split coordinates used to generate the code). The latter formula uses the tangent equality \(uy z_*=xv/z_*\). Summing the complete progression yields the exact one-orientation filter
\[
        h\equiv \nu\theta+\varepsilon \rho_t\pmod {p^t}                \tag{10}
\]
for that ordered product, with one fixed sign \(\varepsilon\). Cauchy over the at most two progressions costs two; when their \(p^t\) lags are regrouped, the normalized factor is \(2p^t/T\). Their lag residues sit in the tangent progression modulo \(T_t=5p^{t-1}\); unaliased Parseval on the latter gives exactly \(2p^t/T_t=2p/5\). One can extend the exact-depth restriction to the entire \(T_t\)-progression in this positive upper bound. The simultaneous reversal \((h,\nu)\mapsto(-h,-\nu)\) converts the total of a single sign to the sum of both signs over positive \(\nu\), with the same \(2p/5\) factor. No factor of two for sign choices is inserted on top of that relation.

### Inverse and divided bins

In an exactly inverse-aligned pair, primitive lag multiplicity is one. The reflected divided roots have a relative negative Cartan factor on their reduced unit coordinate, outside the odd subgroup, and therefore are distinct full divided orbits. For a divided output of exact depth \(e\), its period is \(T/p^e\). A nonzero output has a contribution only when \(p^e\mid\nu\). The squared projected orbit gains \(p^e\) relative to the primitive normalization. The two nested lag progressions for depths at least \(e\) and \(e+1\) have index \(5p^{e-1}\) and \(5p^e\); subtract their individually exact Parseval masses to select exact depth \(e\). Their contribution factor is
\[
 p^e\left(\frac1{5p^{e-1}}-\frac1{5p^e}\right)=8.                       \tag{11}
\]
For the present nonzero support \(|\nu|\le4000\), only \(e=1,2\) can occur and both progressions are separately unaliased. Hence the single divided bin uses \(8v_p(\nu)\). The zero-label alignment projects only to \(\nu=0\), outside these bounds; (3) accounts for the separate zero-output estimate.

### Specific harmonic masks and directed arithmetic

For a direct nonzero \(Z(\Gamma,C)\) output, the single ordered-product coefficient is \(h^{-1}\) times \(1+\mathbf1_{|\nu-h|\le C}\) on \(|h|>C,\ |h|,|\nu-h|\le\Gamma\). The squared weight is bounded by \(h^{-2}\) for all \(|h|>C\) plus \(3h^{-2}\) on the finite cone \(|h|>C,\ |\nu-h|\le C\). For a prescribed residue class mod \(m=p^t\), with least permitted positive magnitudes \(a,b\) on the two signs, the infinite tail bound is
\[
 a^{-2}+\frac1{m(a+m/2)}+
 b^{-2}+\frac1{m(b+m/2)} .
\]
This is the convex midpoint integral bound on all terms past the first. For the inverse-output estimate multiply by \(\nu^{-2}\) and the extra \((2\pi)^{-2}\). The half of the commutator in (2) cancels the factor two of product/adjoint triangle. For the split term (4) the energy on the exact interval \(S_1<h\le S_1+|\nu|\) is \(\nu^2/((\nu-h)^2h^2)\), or \(1/((\nu-h)^2h^2)\) if an additional homological divisor is applied; each has the recorded \(2\pi\) normalization after including the two commutator orientations.

For finite \(F=V_{\le100}\), \(G=V_{(100,2000]}\), \(K=\mathcal I G\), the single-product masks for \(FK\) and \((GK)_{\rm off}\) are the exact partitions \(|\nu-h|\le100\) and \(100<|\nu-h|\le2000\), with \(100<|h|\le2000\). \(FK\) has no zero mode. For \(\mathcal I Z_{>100}\) use the combined product \((2F+G)K\), with weight \(4\) on a squared low-leg coefficient and \(1\) on a squared high-leg coefficient, and the further \(\nu^{-2}\) for \(|\nu|>100\). This is because \(Z=[F,K]+[G,K]/2=(FK+GK/2)+(FK+GK/2)^*\); there is no repeated counting of the adjoint factor. The zero part of \(GK\) is handled by (3) on the actual harmonic interval.

For a fixed raw pair in each invariant bin, (8), (10), and (11) bound the squared coefficient sum. Use triangle over raw weights *inside* that bin, then sum the squared bin bounds orthogonally. The replay makes the actual \(32^2\) raw pair catalogs, lifting \(\rho,\lambda,\eta\) and the tangent roots; all finite harmonic energies and raw amplitudes are rounded upward in integers. The finite prefix-sum optimization in the short product filter is exact; inverse and high masks still apply after taking each output norm. No shell, mismatched phase, or complete output channel is silently suppressed.

## 4. Exact trace-transfer comparison and arithmetic receipt

The hard-band physical antecedent [TRACE-825](physical_native_41_n33_full_first_period_two_energy_gauges.md), together with its [stage hypotheses](physical_native_41_n33_first_period_hard_band_antecedent.md), preconditions the original return through the earlier width \(3\cdot10^{30}\) and then \(\Gamma\), with total comparison below \(.0008706\) at time 14 in the stage ledger. Its exact smaller-width recurrence applied to
\[
 \Gamma,2^{75},\ldots,2^{20},27552,2000
\]
gives a strict time-13 cost \(<.011906\) (the directed scalar row is \(0.011905017804232398\ldots\)). In particular this is a whole retained model, neither an operator with only low output \(B\) nor an assertion about an evaluated trace. The preconditioning flat per-mode bound and the signed zero-mode profile in §2 are the same antecedent constants.

For a seam, drop the primes temporarily in \(X=D+F+G+B\), where \(B=B_{2000}\), and put \(K=\mathcal I G\). Integrate \(e^{-tK}De^{tK}\) using \([D,K]=-G\). The exact identity is
\[
 e^{-K}Xe^K=D+F+B+\int_0^1 e^{-tK}[F+B,K]e^{tK}\,dt
                         +\int_0^1 t\,e^{-tK}[G,K]e^{tK}\,dt .
\]
It leaves \(D+F+B+Z\) with \(Z=[F,K]+[G,K]/2\) and nuclear error
\[
 R_1\le\|K\|_2\left(2\|FK\|_2+\tfrac43\|GK\|_2+2\|B\|_2\right).          \tag{12}
\]
Indeed \(\|[Z_*,K]\|_1\le2\|Z_*\|_2\|K\|_2\); the factors \(1/2,1/3\) are respectively \(\int t\,dt,\int t^2dt\). The inherited \(B\) itself is not commuted for free. Orthogonality gives
\(\|GK\|_2\le\bigl(\|(GK)_{\rm off}\|_2^2+\|(GK)_0\|_2^2\bigr)^{1/2}\).
Let \(W=B+Z\). Gauge only its high outputs by \(K_2=\mathcal I W_{>100}\). The same integral leaves \(D+F+W_{\le100}\) with cost
\[
 R_2\le\|K_2\|_2(2\|F\|_2+2\|W_{\le100}\|_2+\|W_{>100}\|_2)
      \le\|K_2\|_2(2\|F\|_2+\sqrt5\|W\|_2).                             \tag{13}
\]
The two parts of \(W\) are orthogonal. The numerical proof uses \(\|\mathcal I B_{>100}\|_2\) plus the \(Z\) part of §3, which is the cutoff 100, not 200. Convert the product form \(Z\) to the open cyclic form by (6); \(W_{\le100}\) is now exactly the fresh appended model. No corrective third gauge is needed. The norms in (12)–(13) are taken in \(L^2\) of the same seam variable when not uniform; Cauchy bounds their products. The Duhamel trace comparison costs \(k\) times the resulting nuclear bound. The inherited final \(B_{100,\rm off}\) is separately eliminated by exactly the same integral with no output correction retained, giving coefficient
\[
 \|\mathcal I B_{100,\rm off}\|_2\left(
     2\|F+B_{100,0}\|_2+\|B_{100,\rm off}\|_2\right).                     \tag{14}
\]

The directed integer \(p^2\) producer and exact Fraction consumer give the following display values (the proof uses the exact rational endpoints, not the displays):
\[
\begin{array}{l|r}
 \text{time-13 full physical to fresh width 100, (12)--(13) plus ancestor}
       & .020585969227475465\\
 \text{time-12 removal of the complete inherited nonzero correction, (14)}
       & .01578419587080816
\end{array}
\]
The literal upper caps \(.02060\) and \(.015785\) in (1) are each checked strictly. The last removal changes no onsite inherited term. The floor and remaining short gauge are not in these two costs.

## Verification

* [Optimized physical stage replay](../../computations/verification/replay_native_41_width_optimized_physical_stages_20261218.js) checks the antecedent stages. The standalone consumer described next also checks the exact ancestor recurrence for this particular path.
* [Directed raw p-adic producer](../../computations/verification/replay_native_wide_to_same_short_padic_norm_bins_20261218.js) emits the exact rational ordered norm tuples for args \(100,2000\). It performs no native matrix or trace evaluation.
* [Strict J100 consumer](../../computations/verification/replay_native_41_n33_wide_to_short_J100_certificate_20261218.py) requires exactly one nonempty JSON row, the literal widths \(100,2000\), and a zero different-path ledger. It checks the same-seam guard, all scalar parts of (12)–(14), and the strict advertised caps. From the verification directory:
    node replay_native_wide_to_same_short_padic_norm_bins_20261218.js 100 2000 | python -B replay_native_41_n33_wide_to_short_J100_certificate_20261218.py
The consumer rejects empty or multiple producer rows. It can display its exact very large rational endpoints with --fractions. The bounds do not use measured values of a retained model. Applied with the common diagonal and the entire short transfer, these are the upstream inputs to the finite conclusion of [TRACE-834](physical_native_41_n33_full_four_clock_form_factor.md).
