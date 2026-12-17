# Deterministic hard \(J=200\) antecedent for the first-period bound

This note supplies the finite deterministic constants used in the companion theorem on the full \(U^T\). The original zero-character map, scaling, and normalized Schatten norms are those of [TRACE-813](physical_native_41_n33_full_M_orbit_local_trace.md). Nothing in this antecedent is a spectral measurement or a partial-trace substitute. All energy cutoffs below are cyclic until a common seam \(q\) is opened. \(\Pi_\nu\) is the corresponding bare-\(M\) adjoint mode projection, \(V_\nu=sT\Pi_\nu A\), and \(a=1.151\), \(\sigma_*=(66033+4)/160000\). We write \(v_p\) for the p-adic valuation of nonzero labels. The raw covariance is \(6603300/4000^2\). Apart from identical marks, the only same-orbit ordered raw coincidences are \((-1,-1)\to(1,-1)\) at lag \(-1\), \((-1,1)\to(1,1)\) at lag \(+1\), and their reverses. Each has real covariance \(-28/4000^2\); hence the exact zero-mode mass coefficient is \(\sigma_0=6603188/4000^2\). The four extra ordered inverse counterparts each have weight \(100/4000^2\), so the inverse-pair weight used in the regular/inverse split is exactly \(\sigma_*=6603700/4000^2\).

## A. Signed modal bound for the intermediate gauges

With \(1024\le J<L\le2^{80}\), let \(V=sT A_{\le L}\), \(V_l=V_{\le J}\), and \(K_j=-V_j/(2\pi j)\) for \(J<|j|\le L\), zero otherwise. For both actual \(C=[V,K]\) and \(C_l=[V_l,K]\), at every centered output \(|\nu|\le2L\),
\[
 \|\widehat C_\nu\|_2,\ \|\widehat {C_l}_\nu\|_2
 \le (s^2T/\sqrt J)c_\nu,\quad
 c_0=5,\quad c_\nu=.69+.264\sqrt{1+8v_p(\nu)}\quad(\nu\ne0).
 \tag{1}
\]
All Schatten norms normalized. Compare the earlier unsigned constants up to 220 and 23. The arithmetic proof is in cyclic coordinates and does not assume any choice of seam.

For both commutators, the exact lag coefficient (up to an overall sign) in output \(\nu\) is
\[
  F_{\nu,\ell}=\sum_{\substack{J<|j|\le L\\\nu-j\in I}}
                 e_T(-j\ell)/(2\pi j),
\]
with \(I=[-L,L]\) or \([-J,J]\), respectively. The formula follows by expanding the two bare Fourier multipliers, setting \(\ell=\ell_1-\ell_2\), and projecting output by the remaining \(\ell_2\)-sum. The raw overall factor is \(s^2T c_a c_b\), and the \(\nu\)-projection acts on the Weyl commutator with lagged first label, as in the actual earlier localized cutoff.

### Regular primitive orbit fibres: signed harmonic restriction + diagonal Parseval

Use the splitting of the unit Cartan orbits in TRACE-813; the primitive norm equation is the sum of a multiple of the Cartan unit and a multiple of its reciprocal. For a regular pair, tangent depth \(t\le16\) has at most two branches, each a full progression \(\ell_0+T_{33-t}k\bmod T\), \(k\bmod p^t\). The deeper family \(t\ge17\) uses the single progression with effective depth 16. For \(t\ge1\) and a regular pair, both output split coordinates are units. Put \(g=\lambda^{\ell_0}u/x\bmod p^t\) for the first coordinate of the lagged summand divided by that of the other label. \(g+1\) is a unit (the inverse alignment case is separated). The lag shift multiplies the first output coordinate by \(1+p^{33-t}\eta\theta k\bmod N\), with \(\theta=g/(g+1)\bmod p^t\). Equality of output norms and the first-coordinate ratio then identify the new full output label exactly as \(S^{T_{33-t}\theta k}\) of the initial label. Its \(\nu\)-projection picks up \(e_{p^t}(\nu\theta k)\), by shifting the orbit projection variable. Together with the exact Weyl phases \(e_{p^t}(\pm\rho_t k)\) obtained directly from the midpoint Weyl product, complete \(k\)-summation restricts the input \(j\) exactly to \(j\equiv\nu\theta\pm\rho_t\bmod p^t\). The tangent residue fixes \(\theta,\rho_t\) at depth \(t\), and identical statements hold for the effective 16-deep group. The small-depth replay now checks the output orbit offsets as well as Weyl slopes directly.

For each signed residue, Parseval after extending to the full tangent progression mod \(T_t\) is exactly diagonal, as \(T/T_t\ge p^{17}>2L\). The at most two branches and two commutator signs give squared Cauchy factor 4; summing representative magnitudes over each entire progression contributes the same \(p^t\) normalization from dividing the count of full lag progressions by their length. Therefore the depth-\(t\) contribution squared per pair is bounded by
\[
 \frac{4p}5\sum_{\pm}\sum_{j\equiv\nu\theta\pm\rho_t\bmod p^t}(2\pi j)^{-2}
 \le \frac{4p}{5\pi^2}(J^{-2}+p^{-t}/J).
\]
The right estimate splits positive/negative real \(j\) and uses the first term plus integral; throwing away any filter intersection is harmless. Depth zero contributes at most \(4/(\pi^2J)\). Add over \(1,\ldots,16\), grouping depth 16 and the deeper family together as disjoint orbit fibres with the same frequency restriction at depth 16, and use \(J\ge1024\): per regular pair the modal norm is \(<.75/\sqrt J\) before \(s^2T c_a c_b\). No auxiliary exclusion of large tangent depth or narrow frequency window is needed.

### Inverse pairs: periodicity forbids dangerous aliases at every nonzero output

On an inverse pair, a nonprimitive output label of valuation \(e\) has exact Weyl orbit period \(T/p^e\). Its projected \(\nu\)-mode is zero unless \(p^e\mid\nu\). If \(\nu\ne0\), every surviving layer thus has \(p^e\le|\nu|\le2L\), and its progression Fourier modulus \(q_0=T/T_e=N/p^e\) exceeds \(2L\) since \(4L^2<N\). Consequently progression Parseval on \(\ell=\ell_*\bmod T_e\) is exact diagonal, **for either kernel \(I\) above**, even without the odd symmetry needed at mode zero. The squared normalization per Weyl orbit is \(p^{e_\ell}/T\), at most two lags per orbit (the reduced inverse output roots), and Weyl commutator magnitude at most 2. Hence the squared per-pair norm is bounded by
\[
 \frac8T\sum_\ell p^{e_\ell}|F_{\nu,\ell}|^2\,1_{\{e_\ell\le v_p(\nu)\}}
 \ \le\ \frac{8(1+8v_p(\nu))}{2\pi^2 J}.
\]
In the weight layer expansion use \((p^e-p^{e-1})(T/T_e)/T=8\), and for each layer \(\sum_j (2\pi j)^{-2}\le1/(2\pi^2J)\). At mode zero \(C_l\) vanishes by disjoint supports. For \(C\), use the signed progression argument below on each inverse progression; it applies for all \(L\le2^{80}\), as the shift \(\ell_*=\pm1\) alteration in its residue Euclidean norm is at most \(4L/T<10^{-26}\), whereas the reference upper envelope \(1/\sqrt{2\pi^2J}\) is \(>10^{-13}\). This yields the same \(10.3/\sqrt J\) bound across 32 layers. In (1), combine the regular pair weight \(<1.151^2-\sigma_*\) with the inverse raw amplitude sum \(\sigma_*=66037/160000\). The constants follow from \(.75(1.151^2-\sigma_*)<.69\), \(2\sigma_*/\pi<.264\), and \(.75(1.151^2-\sigma_*)+10.3\sigma_*<5\).



For clarity, the signed progression rule at zero used in A is as follows. On an inverse-aligned progression \(\ell=\ell_*\bmod T_e\) with \(q=p^{33-e}\), Parseval replaces the weighted sum by \(q\) times the squared Euclidean norm of the alias vector with entries \(\sum_{j\equiv r\bmod q}e_T(-j\ell_*)/(2\pi j)\). At \(\ell_*=0\), for each residue the positive and negative absolute indices interlace in increasing order and their signs alternate. Hence the absolute signed sum for one residue is bounded by the reciprocal of its smallest retained absolute index, including the factor \(1/(2\pi)\). A given magnitude supplies at most two residues. The resulting total square is at most \(1/(2\pi^2J)\). If aliasing is possible, changing to \(\ell_*=\pm1\) costs Euclidean norm at most \((2L/\sqrt q+2\sqrt q)/T\le4L/T\); if there is no alias the phase change preserves the Euclidean norm exactly. The layer coefficient is 8. This yields the stated zero-mode cap after 32 layers and the base.

## B. Specialization to J=200 and cumulative gauge cost

Start from the exact seam-aware Stark bridge of TRACE-813, Sections 5 and 7. Perform its Section 9 first gauge stage from \(3\cdot10^{30}\) to \(2^{80}\), bounding its whole time-14 error by .0008706 (initial flat correction profile retained). Then take width exponents \(80,75,\ldots,35,30,25,20\), followed by \(32768,2000,200\). The first stage uses the general signed commutator envelope of TRACE-813 Section 8, not the small-width hypothesis of A. All cut-error terms are added as nonnegative functions of the same seam; only the total is minimized. The other estimates are uniform in that seam.

At a stage \(L\to J,\ 1\le J<L\le2^{80}\), the prior exact Fourier identities, primitive tangent-branch Parseval, and inverse odd harmonic pairing are unchanged: they did not need \(J\ge1024\) except for simplifying the numerical profile. In the regular pair estimate keep
\[
 r_J=\left[\frac4{\pi^2}+\frac{4p}{5\pi^2}
             \left(\frac{16}{J}+\frac1{40}\right)\right]^{1/2}.
\]
The first term is the depth-zero orbit bound. The two signed harmonic filters at each of the 16 depth layers cost \(J^{-2}+p^{-t}/J\); sum and use \(\sum p^{-t}<1/40\). The deepest grouped progression is already part of the audited layer-16 argument. For an inverse pair the signed zero-mode constant \(10.3\) is unchanged: the alternating-progression reciprocal bound holds for every positive \(J\), and the existing tiny alias phase error uses the largest possible \(J\), not the smallest. For nonzero output the same periodic compatibility \(p^e\mid\nu\) and \(4L^2<N\) give the bound \((2/\pi)\sqrt{1+8v_p(\nu)}\) under scale \(s^2T/\sqrt J\). Thus for \(C=[V,K]\) and \(C_l=[V_l,K]\), each actual output norm is bounded under that scale by
\[
 c_0(J)=r_J(a^2-\sigma_*)+10.3\sigma_*,\quad
 c_\nu(J)=r_J(a^2-\sigma_*)+.264\sqrt{1+8v_p(\nu)}\quad(\nu\ne0).
\]
No new bound on the spectrum is imported; only the exact existing phase arithmetic with an unsimplified \(J\)-dependent constant is used.

Track three accumulated coefficients \(b_0,b_r,b_i\) separately, plus initial flat \(u\). The inherited profile is \(u+b_0\) at zero and \(u+b_r+b_i\sqrt{1+8v_p(\nu)}\) elsewhere. For cutoff \(A\), its total normalized HS bound is
\[
 \mathcal G_A(u+b_0,u+b_r,b_i)
 =\sqrt{(u+b_0)^2+2A(u+b_r+b_i\sqrt{1+8/40})^2}.
\]
This is RMS Jensen with the elementary sum of valuations; it handles zero separately rather than adding a flat constant to all modes. For an output energy-denominator tail starting beyond \(J\), use
\[
 \|G\|_2\le
 \frac{u+b_r+b_i\left(1+8J\sum_{h=1}^{32}
  p^{-2h}/(\lfloor J/p^h\rfloor+1/2)\right)^{1/2}}{\pi\sqrt{2J}}.
\]
Indeed \(\sum_{n>\lfloor J/p^h\rfloor}n^{-2}\le 1/(\lfloor J/p^h\rfloor+1/2)\) by the convex midpoint integral, and the ordinary tail is at most \(1/J\). All actual valuations in a late-stage band are covered. These estimates apply to the full operator.

For each exact stage put \(\alpha=s^2T/\sqrt J\), let \(v,v_l,k,b_v,b_k\) be the maintained linear amplitude, denominator, and seam bounds. Set \(Z=(C+C_l)/2\) and accumulate the profile \(b_{\mathrm{next}}=b+\alpha c(J)\) before truncating outputs. The same integrated gauge bound at time 13 uses the cost
\[
 13\{2(kb_v+vb_k)+b_z+k\alpha\mathcal G_{2L}(c_0,c_r,c_i)
    +2k\mathcal G_L(u+b_0,u+b_r,b_i)
    +k_2[2v_l+3\mathcal G_{2L}(u+b'_0,u+b'_r,b'_i)]\},
\]
where \(b_z\) is the usual common-seam average using the maximum profile in that stage and \(k_2\) the last displayed weighted tail of the updated profile. The original proof applies unchanged: replace cross-seam commutators inside their unitary adjoints before nested HS; subtract high outputs via the second skew gauge; average all nonnegative seam charges for one common seam at all stages. The gauge/nuclear comparison is uniform in integer physical clocks and scales with \(m/T\); the displayed budgets in this section are quoted at \(m=13T\).

Exact Fraction upward-square-root receipt gives full retained-correction trace errors \(<.039672\) at \(J=200\), \(<.061120\) at \(J=100\), \(<.074646\) at \(J=75\), and \(<.100352\) at \(J=50\). For \(J=200\) the last cutoffs are \(2^{20},32768,2000,200\), after the common early path. Only the radius J=200 is used here.



At each stage use the amplitude/denominator and seam quantities \(v,v_l,k,b_v,b_k\) of TRACE-813 §9 with its explicit mode weights; use maximum \(2L\)-mode profile to form the crossing nuclear norm \(b_z\). The final exact arithmetic guard gives .039671003280304755 at time 13. (Displayed decimals are outward-guarded below the actual stipulated cutoff.)

## C. Short output, long input halo and uniform HS correction

Keep correction output \(M=5\), and denote the freshly generated static correction by its sum of \(Z(L,J)=\tfrac12[V_{\le L}+V_{\le J},K_{(J,L]}]\) across the path. Remove its high outputs by the same exact open energy gauge, paying \(13\|G\|_2(2\|V_{\le200}\|_2+3\|B\|_2)\); no high correction is dropped without accounting. The open mask of any fixed \(\nu\) acts simply by a right projection onto source energy blocks for which the destination remains on the same side of the opened seam. Hence it contracts that mode's nuclear norm, and it contracts the full HS norm.

Combine successive stored stage terms at \(|\nu|\le5\). Across a stage cut \(S\), the difference from a direct stage is the sum of opposite-sign pairs \(a+b=\nu,\ |a|\le S<|b|\), \(|a|>200\), at most \(|\nu|\) per mode. Swapping the two commutator factors gives exact coefficient \(-\nu/(4\pi ab)\) on \([V_a,V_b]\). At zero output it vanishes. The nuclear allowance per cut is bounded by \((s^2T\sigma_*/(2\pi(S-5)^2))\sum_{|\nu|\le5}\nu^2\). This telescopes over all cutoffs used; add the initial flat correction separately over the 11 low outputs. Cut off the inverse-denominator input at \(K=2^{40}\); on \(|\nu|\le5\) this permits precisely the input band \(K+5\) for the direct first factor. The omitted input tail from \(K\) upward cannot contribute with the low commutator factor (its widths are disjoint); use half the signed modal bound at \(K\), by A and its valuation-dependent variant in B. The antecedent is consequently \(D_q+V'_{\le200,q}+E'_q\), where
\[
E={1\over2}\Pi_{|\nu|\le5}[V_{\le2^{40}+5}+V_{\le200},K_{(200,2^{40}]}].
\]
The complete time-13 tolerance is .088435357016086 by the exact arithmetic script. Since all preceding unitary/nuclear estimates are charges at physical time \(m/T\) (original 14-period bridge charged at 13/14), the one-period tolerance is less than .006804. This time scaling does not assume any estimate of a rare trace at time 13.

Refine the uniform bound of Section A by summing the finite input harmonic squares, keeping all 316 native regular tangent catalog branches, and using the actual triangle strip \(\lvert\nu-j\rvert\le200\) for the second commutator (empty at \(\nu=0\)). In each commutator define \(\mathcal I_\nu\) as its exact input set within signed \([201,K]\). The primitive regular squared cap is \(8\sum_{j\in\mathcal I_\nu}(2\pi j)^{-2}\) plus the earlier exact tangent-sieve bounds
\[
 \frac{4p}{5}\sum_{h=1}^{16}\sum_{\pm}\ \sum_{\substack{j\in\mathcal I_\nu\\ j\equiv \nu\theta\pm\rho\bmod p^h}}(2\pi j)^{-2}
\]
when the pair has a regular tangent. The depth-16 bound groups the deeper fibers as in the earlier proof. The multipliers \(\theta,\rho\) are the exact Hensel reduction of the raw pair, not fit to the data. Distinct depths are orthogonal. Triangle SUM across pairs with raw modulus weights (and across the two commutators); then sum the final modal SQUARES across distinct \(\nu\).

For the 36 inverse pairs, sharpen the prior orbit multiplicity bound from two to one. If the inverse alignment lag is \(\ell_*=0,\pm1\), with the first raw mark aligned to the negative of the other, reduce the output norm after factoring its valuation. At each nonzero output valuation the only candidate lags with the same reduced norm are \(\ell_*+\delta\) and \(\ell_*-\delta\) (the quadratic and the simple \(y\)-root computation in the prior proof); this also holds for primitive inverse output via the unit quadratic with reciprocal roots. The two actual output labels are related by minus the action \(S^{-\delta}\) on the initial output. They are therefore in different reduced Weyl orbits: the unit split dilation has odd order modulo every surviving \(41^m\), hence cannot take a nonzero reduced label to its negative. The exact center output commutes. Thus the prefactor in the inverse squared orbit bound is 4 instead of 8. At \(\nu\in\{\pm1,\ldots,\pm5\}\) only primitive inverse output survives, with square at most \(4\sum_{j\in\mathcal I_\nu}(2\pi j)^{-2}\). At zero mode, expand the weighting by \(p^e\) over the 32 nested congruence layers exactly. A layer has Parseval weight factor 8, with residues \(j\bmod p^{33-e}\). Only \(q=p,p^2\) can alias in the explicit head of width 2000. Larger moduli may alias in the full analytical halo; their centered signed sums are bounded by the first magnitude in each residue because signs alternate in increasing absolute index. For the two smaller moduli apply exact signed residue grouping in the head and the tail rule below; taking \(\ell_*=\pm1\) instead of zero changes their Euclidean norm by at most \((2K/\sqrt q+2\sqrt q)/T\le 4K/T\). The squared first-magnitude bound over the other layers is no larger than their diagonal Parseval envelope; use the same alignment-shift error.
For the analytical cutoff \(K=2^{40}\) only an explicit finite head of 2000 is needed in the exact computation of the HS bound used by the theorem. Primitive generic missing harmonic square sum is bounded by \(2/2000\) before the factor \((2\pi)^{-2}\). In a regular tangent sieve of modulus \(q=41^h\), a residue \(r\) has first tail magnitudes \(a=2001+(r-2001\bmod q)\) and \(b=2001+(-r-2001\bmod q)\); their squared sum is bounded by \(a^{-2}+b^{-2}+(qa)^{-1}+(qb)^{-1}\). The second commutator has no such tails. For inverse zero-output aliasing with \(q=p,p^2\), retain the exact head signed sum and bound the rest Euclidean norm before \(2\pi\) by \(\sqrt q/2000\). For all other moduli use the alternating unaliased upper square and alignment error \(4K/T\) when aliasing is possible. The grouped modal calculation gives an exact outward cap .0090222065380875, hence \(\|E'_q\|_{2,N}\le\|E\|_{2,N}<.0091\) uniformly over all seams. No gigantic input modes are evaluated.

## D. Tight signed B0 and mixed cubic used by the final two gauges

Define \(Q_0=\Pi_0[V_{\mathrm{off}},K]/2\), where \(K_j=-V_j/(2\pi j)\) for \(0<|j|\le200\). Its cyclic Weyl lag kernel is \(F_\ell=\sum_{0<|j|\le200}e_T(-j\ell)/(2\pi j)\). Use the signed progression formula above and the primitive norm-fibre analysis before taking absolute values. The actual 32 rails produce 36 inverse ordered pairs and 316 regular tangent pairs. For inverse aligner l_*∈{0,±1}, use C=uv for one (identical norm) rail, z=λ^(l−l_*). The squared commutator magnitude is 2−2 cos(2pi C(z−z^-1)/N). The inverse reduced output orbit multiplicity equals one: reciprocal lag roots are related by a minus times a Cartan rotation and the odd-order unit subgroup never identifies their nonzero divisibly reduced labels.

Expand p^v(l) = 1+Σ_e (p^e−p^{e−1})1_{l=l_* mod T_e}, e=1..32. Each added progression weight after Parseval is exactly 8. For e=2..30, use uniform shift by T/p³ within the progression. It changes λ^(l−l_*) by the multiplicative factor 1+p^30 η modulo N; the commutator cosine gets the two frequency shifts ±η C(z+z^-1) mod p³. On e≥2, z+z^-1≡2 mod p³. For every actual native rail, ±2η C mod p³ is outside the entire harmonic-difference support |j−j'|≤400. Hence the complete weighted cosine is exactly zero on each such progression, even for l_*=±1: the kernel uses its exact same-support Fourier frequencies throughout. At e=1 use this with modulus p² (since z+z^-1≡2 mod p²). This kills the weighted cosine except 12 designated ordered raw inverse pairs; use magnitude bound 4 for their e1 layer.

At e=31 or32 the phase itself is a linear exponential in the progression coordinate, with characters ±2η C mod q=p^(33−e). At center l_*=0 use the exact finite harmonic alias a_r=Σ_{j≡r mod q, 0<|j|≤200}1/(2pi j); squared sine weighted mass per progression /length equals Σ_r |a_r−a_{r+2η C}|². For aligner ±1 the omitted character e_T(−j l_*) changes the alias-vector norm by at most (2J/sqrt q+2sqrt q)/T, and the final bound includes a conservative 10^-49 on the squared difference. For the unweighted base of the ordinary inverse mass use 4 times unrestricted Parseval S=Σ(2pi j)^−2. When estimating only divided outputs that base is restricted to v≥1, progression l=l_* mod T_1: its weight proportion 1/5 and no alias since p^32>400, yielding (4/5)S.

Regular tangent layers are bounded as before using full signed orbit projection and residue ±η(u y z+x v/z)/2; exact finite census gives 6188 signed hits at depth1, 296 at depth2, zero at depth3, hence none deeper. Use depth-zero cap 8S on each regular rail. Combine raw amplitudes by triangle within the primitive output and within the divided inverse output; these two complete output spaces are orthogonal in normalized HS. The included signed-Born replay gives \(\|Q_0\|_{2,N}<.081166\). This is a cyclic coefficient bound; the main proof separately charges the open-seam comparison.

The mixed cubic cyclic inner product Tr_N(V0 Q0) is negligible independently: to pair Q0 orbit vectors with V0 only primitive outputs matching an actual raw orbit survive, and Δ orbit norm fixes the two possible small-depth branches. Regular branches at depth≥3 vanish by signed support, so at most 2p² surviving lags per raw triple. Inverse only primitive e0 can pair. |F_l|≤H_200/pi<2, commutator modulus≤2, and the raw normalized V0 pairing coefficients are exactly s per individual output Weyl label. Thus |tr_N(V0 Q0)|≤4p² a³ s³T ≪10^-21.



## Verification

Run the deterministic physical short-band, relaxed HS and signed-Born antecedent replays listed in the companion evidence note, as well as the final two-gauge verifier. Their scopes differ: the first is a normalized nuclear comparison, the second is a uniform HS correction bound, the third is a cyclic signed Fourier coefficient bound. They are combined only through the exact gauge and sphere estimates of the main result.
