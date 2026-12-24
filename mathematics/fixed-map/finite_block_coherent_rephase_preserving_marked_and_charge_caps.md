# Numerical marked repeat and mixed-charge caps in coherent finite-block comparison

**Stable claim:** BGS-TRACE-1235

Use the already independently audited coherent finite-block construction in finite_block_coherent_rephase_exact_polynomial_full_prefix_obstruction.md. The following extensions preserve exact finite unitary polynomials, each individual native pressure prefix and matched data and common principal phase compatibility, but not the native auxiliary-dimension comb identity.

## 6.  Marked numerical repeat-cap preservation in the same coherent finite block (additional proof)

The preceding construction may be strengthened so the comparison at **each** of the \(J+1\) levels satisfies the same-type numerical marked bound W17 for repeated roots, with a fixed J-dependent constant. As in the single-level independently rephased marked-cap proof, this does not preserve W17's underlying exact native auxiliary-dimension comb identity, nor the arbitrary nonzero-charge transport identities of the actual map. The common action shift and finite exact polynomial closure, full individual prefixes and matched invariance of §§1–5 remain unchanged. We use a probabilistic existence step only for assigning the nonnative comparison phases, not averaging the literal dynamics.

Write \(k_j=41^j,\ \ell_0=(\log\lambda)/2,\ c_W=\ell_0-.001\). Exact W6 ground/transverse bounds at every level yield
\[
 |\alpha_{\gamma,j}|\le e^{-(\ell_0-.0002)d},\quad
 |\operatorname{Tr}T_{\gamma,N_j}^{k}|\le C|\alpha_{\gamma,j}|^k
 \quad(k\ge1),\qquad
 \sum_{\gamma:d}d|\alpha_{\gamma,j}|^2\le C e^{Cd/N^2}.
\]
Indeed the ground per-edge scalar has modulus \(\le1.0002\), \(\log1.0002<.0002\), and the dominated transverse power bound has constant independent k. The positive squared modulus stability sum is exact GC. For all large d we also have \(|\operatorname{Tr}T_{\gamma,N_j}|\ge|\alpha_{\gamma,j}|/2\). Consequently for \(k\ge2\)
\[
 \sum_{\gamma:d}d^2|\operatorname{Tr}T_{\gamma,N_j}^{k}|^2
 \le C d e^{Cd/N^2}
                 e^{-2(\ell_0-.0002)(k-1)d}.             \tag{9}
\]
Constants uniform in d,k,N and the fixed finite block.

### 6.1 Transition periods require no further restriction

All already assigned phases at \(d<Q\) in §§3–4 remain as before (including completely protected periods). For these periods absolute summation suffices: the exact ground modulus bound and the classical half-pressure partition give
\(\sum_{\gamma:d}d|\alpha_{\gamma,j}|\le C e^{Pd+Cd/N^2}\), uniform also at bounded d by enlarging C. Since \(d<Q=q_J+K=(\log N_J)/P+O_J(1)\), this is \(\le C_J N_j\). Therefore every bare character J_b of the root group \(G_d\) and every integer k≥2 have the uniform bound on the primitive repeated-root sum
\[
 \left|\sum_{\gamma:d}\eta_\gamma^{k_jk}\operatorname{Tr}T_{\gamma,N_j}^{k}
                      \sum_{X\text{ rooted on }\gamma}J_b(X)\right|
 \le C_J N_j e^{-(\ell_0-.0002)(k-1)d}.                \tag{10}
\]
There are d rooted copies per primitive and \(|J_b|\le1\). This works for the discrete transition choices regardless of frequency aliasing; no change to the exact prefix construction is needed.

### 6.2 Larger exact joint reserve

For \(d\ge Q\), the previously fixed repeats give the same target vector \(t_j=p'_{j,d}-I_{d,j}\). Retain the normalized inverse-Jacobian reserve construction of §2.2 and the same phase/amplitude bins of §4, but choose enough reserve blocks to cover a larger coordinate error
\[
 L_{\rm res}=d^2 e^{C_2d/N^2}
\]
at every level, with \(C_2\) a sufficiently large fixed constant for (9)'s first-sum analogue (and all levels in the finite block). Specifically use
\(G=\lceil C_J^*\max_j L_{\rm res}/|a_j^*|\rceil+1\)
blocks of L primitives per group, so \(G c_J|a_j^*|\ge L_{\rm res}\) in every coordinate. The bin mass lower estimate of §4 remains exponentially larger than \(L_{\rm res}\):
\[
 \max_j L_{\rm res}/(n_{\rm bin}|a_j^*|)
   \le C_J(1+d)^{r+2}e^{-(P-C_J/N^2)d}\to0
\]
uniformly \(d\ge Q\), even \(d\gg N^2\). Thus enough blocks exist. The amplitude ratio (2) gives the total reserve side mass at each j
\[
 S_{\rm res,j}\le C_J G|a_j^*|
             \le C_J d^2 e^{C_4 d/N^2},
\]
still \(o(S_{d,j})\) uniformly. This estimate follows by bounding \(|a_j^*|/|a_l^*|\le C e^{Cd/N^2}\) and absorbing the small largest side term. The fixed normalized inverse of every block is unchanged; it covers the stated larger joint residual simply by distributing it over G blocks.

### 6.3 Biased bulk phases and simultaneous marked repeat concentration

For each bulk primitive (outside this reserve), use an independent comparison phase \(\eta_\gamma=e^{i\theta_\gamma}\) drawn with density
\[
 \frac1{2\pi}\left[1+2\operatorname{Re}\sum_{j=0}^J
              z_{\gamma,j} e^{-ik_j\theta_\gamma}\right],
 \quad z_{\gamma,j}=\frac{t_j}{S_{\rm bulk,j}}
                                  e^{-i\arg a_{\gamma,j}}.
\]
The sum of \(|z_{\gamma,j}|\) is at most 1/2 by (5) and negligible reserve mass (enlarge K once for all if needed); hence this is a nonnegative probability density. Orthogonality of the distinct positive integer \(k_j\) gives
\(\mathbb E\eta_\gamma^{k_j}=z_{\gamma,j}\). Thus the bulk first-trace vector has exact expectation \((t_j)\). For every j its variance is at most \(\sum_{\gamma:d}|a_{\gamma,j}|^2\le C d e^{Cd/N^2}\), by the ground squared stability sum, so the probability of any coordinate residual exceeding \(L_{\rm res}/2\) is \(O_J(d^{-3})\) by Chebyshev.

Fix now j, a repeat exponent \(k\ge2\), and a bare character \(J_b\) on that actual root group \(G_d\). Consider the independent complex bulk summands in the marked sum
\[
 Z=\sum_{\gamma\ {\rm bulk}}\eta_\gamma^{k k_j}
                 \operatorname{Tr}T_{\gamma,N_j}^{k}
                          \sum_{X\text{ rooted on }\gamma}J_b(X).
\]
Its expectation is zero unless \(k k_j=k_l\) for some l in the selected block, necessarily l>j. This follows because the angular density has nonconstant Fourier support only at \(\pm k_l\), and \(k k_j\) is a positive integer. In a resonance it is not zero, but its magnitude is bounded by
\[
 \begin{split}
 |\mathbb E Z|
 &\le \frac{|t_l|}{S_{\rm bulk,l}}
                    \sum_{\gamma:d}d|\operatorname{Tr}T_{\gamma,N_j}^{k}|\\
 &\le C_J N_j e^{C_5d/N^2}
                    e^{-(\ell_0-.0002)(k-1)d}.              \tag{11}
 \end{split}
\]
Indeed \(|\operatorname{Tr}T^k|\le C|\operatorname{Tr}T||\alpha|^{k-1}\) for these long d. The sum is \(\le C S_{d,j} e^{-(\ell_0-.0002)(k-1)d}\). Equation (2) gives \(S_{d,j}/S_{\rm bulk,l}\le C e^{Cd/N^2}\) since reserve negligible. Also \(|t_l|\le N_l+C e^{Cd/N^2}\le C_J N_j e^{Cd/N^2}\), explicitly covering very long d when the repeat bound need not be O(N_l). This uses no false claim that the resonant harmonic has zero mean.

Apply real/imaginary Hoeffding to the centered sum, bounding each original real or imaginary summand by \(d|\operatorname{Tr}T^k|\), with variance proxy (9). The probability that \(|Z-\mathbb E Z|>t_{d,k}\), for
\[
 t_{d,k}=d e^{C_3 d/N^2}
                 e^{-(\ell_0-.0005)(k-1)d},
\]
is at most \(4\exp(-c\, d e^{.0006(k-1)d})\), for suitable fixed \(C_3\); here the ratio \(t^2\) to the proxy (9) has the stated lower bound. The bare root group has cardinal and number of characters \(\le C\lambda^d\), and the levels are a fixed finite set. The sum over every such character, every level j and **all** integers \(k\ge2\) of these failure probabilities tends to zero uniformly \(d\ge Q\to\infty\): for large d it is bounded by the first superexponentially small term times a geometric series (use \(e^{A(k-1)}\ge e^A[1+A(k-2)]\) for \(A=.0006d\)). Together with first-sum Chebyshev, there is a bulk assignment satisfying all these bounds simultaneously and every first residual \(\le L_{\rm res}/2\).

Fix such a deterministic bulk assignment. The normalized continuous reserve blocks now correct the full vector of first-trace residuals exactly, by their already proved joint disk; no marked constraints are imposed on reserve phases. Their absolute marked repeated subtotal at level j is bounded by
\[
 C S_{\rm res,j}e^{-(\ell_0-.0002)(k-1)d}
    \le C_J d^2 e^{C_4d/N^2}e^{-(\ell_0-.0002)(k-1)d},
\]
using again the bound by \(|\operatorname{Tr}T||\alpha|^{k-1}\). This costs no number of characters.

Combine expectation (11), concentration t and reserve estimate. For all sufficiently large N and \(d\ge Q\to\infty\), all fixed polynomial factors in d are at most \(C_J e^{.0001(k-1)d}\), and \(e^{C_i d/N^2}\le e^{.0001(k-1)d}\) for each fixed \(C_i\) after once increasing the N threshold. Thus all three bounds are absorbed with common weaker exponential rate \(\ell_0-.0008\):
\[
 \left|\sum_{X:\,\mathrm{leastperiod}=d}
       \eta_{\gamma(X)}^{k_j k}\beta_{N_j,kd}(H_{\rm conj}X)J_b(X)\right|
 \le C_J N_j e^{-(\ell_0-.0008)(k-1)d}.                  \tag{12}
\]
The exact cyclic/plane phase scalar in identifying this with the primitive-root sum is unit for all rooted copies, and multiplication by \(\eta^{k_jk}\) is the exact reassigned repeat. The bound for characters implies the same bound with factor \(\|J_b\|_{\mathcal A(G_d)}\) for any Wiener mark on the finite root group by character expansion.

### 6.4 Restore the full group and conclusion

For the group \(G_d\) in W17 with repeat \(m=kd>d\), partition by true least period e|d. For each e use (10) or (12) at the same selected dimension and repeat exponent \(m/e\ge2\), and restrict the Wiener mark from \(G_d\) to its subgroup \(G_e\) (restriction sends characters to characters, norm cannot increase). All periods therefore obey the common rate \(\ell_0-.0008\), and summation over e|d costs only the geometric \(\sum_{e\le d} e^{-(\ell_0-.0008)(d-e)}\). It follows that the complete reassigned marked repeat bound at each selected dimension is
\[
 \left|\sum_{X\in G_d}\eta_{\gamma(X)}^{k_j m/\mathrm{leastperiod}(X)}
                       \beta_{N_j,m}(H_{\rm conj}X)J_b(X)\right|
 \le C_J (m/d)N_j e^{-c_W(m-d)}\|J_b\|_{\mathcal A(G_d)} .  \tag{13}
\]
Indeed the actually proved bound is stronger before including the harmless factor m/d and slightly decreasing its exponential rate. In particular it holds on every original W17 clock range. This is preservation of the marked numerical **upper inequality**, with a constant dependent on the fixed finite block, not equality of the actual signed sums, and emphatically not preservation of the exact native auxiliary-dimensional phase/Wiener identity or all arbitrary interlevel charge transport bounds.

This bias/concentration + exact joint reserve replaces the continuous bulk rounding choice in §4 for \(d\ge Q\); transition discrete assignments and every other conclusion of §§1–5 are unchanged. It therefore yields a finite-block dimension-coherent exact-polynomial countermodel with full individual protected pressure prefixes, exact same-primitive matched terms, the numerical marked repeated-root upper bounds at all selected levels, and nevertheless zero canonical high-band energy at every selected level. No global infinite coherent closure is claimed. In particular any argument requiring the exact native auxiliary-dimensional identity, deterministic phase constraints between distinct primitives, or compatibility across the whole **infinite** tower still has additional data not replicated here. Independent audit requested of the resonant expectation (11), larger reserve uniform at d≫N², simultaneous Hoeffding union and transition absolute estimates, and scope (13).


## 7. Numerical mixed cross-charge caps and principal-action discrepancy in the same finite comparison block

This optional strengthening also reproduces the **numerical same-root mixed-charge bounds and principal-phase discrepancy** of the actual cross-tower theorem within the chosen finite tower block (with constants depending on the fixed block and fixed compact \(d/N_i\) band). It does not reproduce the exact native auxiliary-dimensional transport identity from which those inequalities were obtained, or any law for distinct primitive action correlations. No exact polynomial completion at omitted levels or beyond a block is claimed. Fix \(0<\alpha<B<\infty\) before constructing the comparison (e.g. the canonical band); the additional requirements below are imposed for every anchor \(0\le i\le J\) and \(d\) with \(\alpha N_i\le d\le B N_i\).

### 7.1 Same first/repeat construction with smaller joint reserve

In §6 replace the joint correction radius \(L_{\rm res}\) by
\[
             L_{\rm res}=d e^{C_2d/N^2}.
\]
The previously used first-sum variance bound \(C d e^{Cd/N^2}\) gives Chebyshev failure \(O_J(1/d)\) instead of \(O_J(d^{-3})\), still tending to zero uniformly \(d\ge Q\). The exact reserve block existence and coverage hold with this smaller radius by the identical normalized inverse construction and bin mass argument. Its total mass in each coordinate now satisfies
\[
 S_{\rm res,j}\le C_J d e^{C_J d/N^2}.
 \tag{14}
\]
All marked W17 expectation/fluctuation estimates and reserve repeat absolute estimates of §6 remain valid; only a smaller polynomial prefactor is used. The transition \(d<Q\) is unchanged and is outside all specified compact positive anchor bands for N sufficiently large. At later periods we retain the same continuous bulk probability density of §6.3, and choose bulk phases satisfying additional high-probability bounds before the exact vector reserve correction.

### 7.2 Exact weighted same-root charge numerator in the comparison

Write \(\xi_j(X)\) for the original normalized native unit phase (common dimension phase removed) in the cross-tower theorem. Its scalar includes the true subprincipal angle and complete higher transverse/log correction; do not replace it by the classical principal phase. On a least-period d root \(X\) of primitive \(\gamma\), the reassigned normalized phase is
\[
   \widehat\xi_j(X)=\eta_\gamma^{41^j}\xi_j(X).
\]
On a repeated root of least period e|d, the phase multiplier is \(\eta_\gamma^{41^j d/e}\). Its absolute sector coefficient is unchanged at every dimension. For anchor \(i\), use the exact same half-pressure probability law
\(\nu_{i,d}(X)=|b_{N_i,d}(X)|/Z_{i,d}\) on rooted labels, and \(Z_{i,d}\asymp e^{Pd}\) throughout the fixed band by the actual real-h modulus and classical pressure (as in the cross-tower theorem). For an integer charge vector \(\mathbf k=(k_j)_{i\le j\le J}\) (zeros allowed), put
\[
 K=\sum_{j=i}^J k_j41^j,\qquad K_i=K/41^i\in\mathbb Z.
\]
The mixed phase product on each primitive root receives exactly the common factor \(\eta_\gamma^K\). Indeed \(K_i\) is the principal charge relative to the specified anchor dimension. For a bare character \(\chi\), the unnormalized marked numerator restricted to bulk least-period d roots is therefore
\[
 \mathcal Y_{\mathbf k,\chi,i}
 =\sum_{\gamma\ {\rm bulk}}\eta_\gamma^K
     \sum_{X\ {\rm rooted\ on}\ \gamma}
             |b_{N_i,d}(X)|\chi(X)\prod_{j=i}^{J}\xi_j(X)^{k_j}.
 \tag{15}
\]
The inner factor is deterministic under the random comparison choices at this stage, regardless of all actual physical correlations and subprincipal phases. Its modulus is at most \(d|\operatorname{Tr}T_{\gamma,N_i}|\), because the d rooted sectors equal the same coefficient up to the common unit scalar (the weaker bound by the sum of absolute root weights suffices). Hence the sum of squared absolute inner factors is \(\le C d e^{Cd/N^2}\le C_{\alpha,B,J}d\) in the specified anchor band. This is exactly the marked half-pressure weight, not an unweighted average over independently chosen roots.

If \(K\ne0\), the expectation in (15) is zero unless \(K=\pm41^l\) for some selected l, by the continuous phase density of §6. In the exceptional Fourier frequency case the modulus of the per-primitive mean is \(|z_{\gamma,l}|=|t_l|/S_{\rm bulk,l}\). Thus, using the cross-level side ratio and negligible reserve,
\[
 |\mathbb E\mathcal Y_{\mathbf k,\chi,i}|
 \le \frac{|t_l|}{S_{\rm bulk,l}} S_{d,i}
 \le C_{\alpha,B,J} N_l
 = C_{\alpha,B,J}|K_i|N_i .                             \tag{16}
\]
Indeed \(|I_{d,l}|\le C e^{Cd/N^2}=O_{\alpha,B,J}(1)\) in these bands, \(|p'_{l,d}|\le N_l\), and \(S_{d,i}/S_{\rm bulk,l}\le C e^{Cd/N^2}=O_{\alpha,B,J}(1)\). The resonance necessarily has \(l\ge i\) since K is divisible by \(41^i\), but the equality \(N_l=|K_i|N_i\) follows directly. For every nonresonant charge the mean vanishes. No assertion that the actual true nonzero-charge phase transport identity holds for these reassigned actions is used.

### 7.3 Simultaneous Hoeffding for every integer charge and bare character

For each \(K_i\ne0\), apply real/imaginary Hoeffding to the independent bulk summands of (15) centered at their expectations. A threshold
\[
 t_{\mathbf k,i}=D_0 |K_i|N_i\,e^{\|\mathbf k\|_1},
\]
with a fixed \(D_0\) large depending on \(\alpha,B,J\), gives failure probability
\[
 \Pr(|\mathcal Y-\mathbb E\mathcal Y|>t_{\mathbf k,i})
 \le4\exp[-c_{\alpha,B,J}D_0^2 d\, e^{2\|\mathbf k\|_1}].
 \tag{17}
\]
This follows from the \(C_{\alpha,B,J}d\) square-range bound and \(N_i^2/d\ge d/B^2\), using \(|K_i|\ge1\). The number of charge vectors with \(\ell^1\) norm n is at most \((2n+1)^{J+1}\); the bare character group has cardinal at most \(C\lambda^d\), and there are \(J+1\) anchors. Choose \(D_0\) to dominate this exponential character count. The union of (17) over **all** integer nonzero-charge vectors and all such characters/anchors tends to zero as \(d\to\infty\): the remaining norm-n series has exponentially increasing negative exponent against polynomial growth. This event can be intersected with the simultaneous first-sum and W17 event of §6, since every failure sum tends to zero. For periods in none of the specified anchor bands no extra events are imposed.

Use the same normalized inverse-Jacobian reserve to correct *exactly* all first sums. Its contribution to (15) is at most \(S_{\rm res,i}\le C_{\alpha,B,J}d\le C_{\alpha,B,J}N_i\) by (14) and absolute weights, independent of charges and marks; thus it fits the threshold for every nonzero integer \(K_i\). Add imprimitive roots: their total base half-pressure mass is \(O(1)\), regardless of scalar phases, by the real half-pressure repeat estimate already used in the actual cross-tower proof. This also fits the nonzero threshold; their deletion/renormalization if restricting to least-period d roots is the same harmless \(O(e^{-Pd})\) correction as there.

Consequently the reassigned comparison at each anchor in the stated band obeys the numerical all-charge bound
\[
 \left|\mathbb E_{\nu_{i,d}}\!\left[J_b(X)
                          \prod_{j=i}^J\widehat\xi_j(X)^{k_j}\right]\right|
 \le C_{\alpha,B,J}|K_i|N_i e^{-Pd}
     \exp\!\left\{C_{\alpha,B,J}\frac d{N_i}
                     \sum_{j=i}^J |k_j|41^{-(j-i)}\right\}
             \|J_b\|_{\mathcal A(G_d)} ,\qquad K_i\ne0 .
 \tag{18}
\]
The extension from characters to an arbitrary bare Wiener mark \(J_b\) is linearity with its Wiener norm; (16), (17) and the reserve bounds use this same positive orbit-root weight. To see the stated exponent, \(d/N_i\ge\alpha\) and the finite weights \(41^{-(j-i)}\ge41^{-J}\) bound plain \(\|\mathbf k\|_1\) by a fixed multiple of the weighted charge norm. Bound (18) has the same numerical form as the actual transport bound (5), up to constants depending on the fixed band and J. The extra positive exponent terms in (5) are not required here. It is a probabilistic **existence choice of comparison phases** with a verified numerical bound, not the exact native comb transport.

For every zero charge \(K_i=0\) the actual original mixed phase product is preserved **pointwise** under the reassignment, on all roots including repeats, because the common phase multiplier is \(\eta_\gamma^0=1\). Therefore all actual zero-charge deterministic subprincipal resonance laws, variance corrections and exact triple-level relation from the cross-tower theorem continue to hold, with precisely the same half-pressure measure. Nothing has been dropped from the true subprincipal phases in (15).

### 7.4 Principal-angle harmonics and finite-block coupling

For completeness the actual numerical classical-action discrepancy can be imposed as well. At anchor i let \(\widehat z_i(X)\) be the rephased principal action \(e(N_i S_d(X))\eta_{\gamma(X)}^{41^i}\) for primitive roots (use the repeat exponent otherwise); the true subprincipal remainder is unchanged. For every nonzero integer k, the marked numerator with principal harmonic \(\widehat z_i^k\) has exactly the same independent sum structure and square-range bound as (15), with deterministic actual principal-phase factors and common frequency \(K=k41^i\). Its bulk mean is zero or bounded by \(C_{\alpha,B,J}|k|N_i\) as in (16). In this case choose the sharper threshold \(D_1 |k|N_i\) **without** an exponential charge-size factor. Hoeffding now has failure probability \(\le4\exp[-c_{\alpha,B,J}D_1^2 k^2 d]\). Summing over all nonzero k, all characters and the finite anchors again tends to zero for \(D_1\) large. Intersect these events with those already required at each period. The reserve and imprimitive bounds of absolute weight are \(O_{\alpha,B,J}(N_i)\), so after normalization the comparison satisfies
\[
 |\mathbb E_{\nu_{i,d}} J_b\,\widehat z_i^k|
 \le C_{\alpha,B,J}|k|N_i e^{-Pd}\|J_b\|_{\mathcal A(G_d)} .
\]
Take \(J_b=1\). The audited Fejér/Jackson angular discrepancy argument of TRACE802 (or the elementary Erdős–Turán bound with frequency cutoff of order \(\sqrt{Z_{i,d}/N_i}\)) now gives the same discrepancy \(O_{\alpha,B,J}(\sqrt{N_i}e^{-Pd/2})\) for its principal phase law. In the finite exact-polynomial block the common-action power relation is still exact, and the actual subprincipal fluctuations and uniform errors are unchanged, so the CDF coupling and deterministic power comparison of the cross-tower theorem reproduce its finite-block joint Haar-power law with the same limiting accuracy. No polynomial completion of any additional tower dimensions or infinite global tower is obtained.

The added phase-choice restrictions do not change any exact previous or target first trace: after each simultaneous event the continuous normalized reserve corrects the finite first vector exactly, and its absolute contributions have already been accounted for. Thus they hold together with the exact full individual prefixes, native determinants, marked W17 numerical cap and exact all-period finite polynomial recursion of §§1–6, and vanishing complete canonical energy at every specified finite level. The construction demonstrates that even these numerical same-root cross-charge bounds and coupled phase laws, in a fixed finite coherent block, do not force the native high-band value. It still does not preserve the complex native auxiliary-dimensional transport identity or phase correlations of distinct primitive orbits; those and any exact compatibility across the **whole** infinite tower remain genuine extra information. No actual native BGS conclusion.
