# Primitive distinct-orbit deletion in exponentially large native coarse cosets

**Companion to BGS-TRACE-1900.** Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


Companion synthesis of the fifth-wave raw distinct-orbit and quotient-coset cancellations (the precise inputs are the two preceding mathematical notes, not an independence approximation). Fix the literal native map at odd \(N=41^n\), its unchanged W6 primitive root amplitudes, fixed macroscopic band, and the same fixed no-zero-column scalar integer matrix \(C_0\) of size \(r\times s\) with two disjoint unimodular bases \(B_1,B_2\). Put \(q=s-2r\) and use the exact clock rule and threshold of the quotient-coset theorem,
\[
 \delta=\frac{a_0(H-\kappa)}{4H(s-1)(q+1)},\qquad
 I=\{j:\gcd(m_j,m_u)<\delta N\ \forall u\ne j\}.
\]
Take any hidden set \(F\subset I\setminus(B_1\cup B_2)\) with \(I\setminus F\ne\varnothing\) if \(I\ne\varnothing\), and let \(K=\sum_{\ell\in F}c_\ell G_{m_\ell}\le G_M^r\). For arbitrary offset \(\eta\in G_M^r\), signs and clock tuple define \(S_K\) to be the genuine signed sum constrained by \(C_0x\in\eta+K\), and \(S_{K,\mathrm{dist}}\) the same sum additionally requiring all primitive geometric L-orbits distinct. Then
\[
 \boxed{N^{-s}\sum_{\boldsymbol m}|S_{K,\mathrm{dist}}-S_K|
 \le C\bigl(N^{\lfloor s/2\rfloor-2r}+N^{2s}e^{-cN}\bigr)}. \tag{1}
\]
Consequently the previously established full-root primitive coarse-coset estimate extends to the distinct-orbit primitive score with the same power. If \(q>0\), all but \(O(N^{s-1})\) clock tuples admit hiding all \(q\) nonbasis slots so the coset can collect exponentially many accessible distinct fine offsets in the original root constraints, as established in the quotient-coset note. We strengthen its signed cancellation despite exact geometric-orbit exclusion. We do not assert that every such fine offset still contains a tuple with all geometric orbits distinct or that the unmarked union over all cosets is small.

## Proof

The actual W6 inputs are the same as in both preceding notes, in particular \(H=\log(3+2\sqrt2)\), \(\kappa=3\cdot10^{10}\tau\) with the literal \(\tau=10^{-80}\), hence \(3\kappa<H\). Use the exact partition lattice of primitive geometric-orbit equalities, with distinctness indicator \(\sum_{\pi}\mu(\hat0,\pi)1_{\{\pi\le\sigma\}}\) for actual coincidence partition \(\sigma\). All roots in each block must have the same least period, allowing exactly one reroot lag per root relative to a chosen anchor (modulo that period). In a compatible partition, **each original isolated slot is a singleton**, since equal periods of two coordinates would give gcd at least \(a_0N>\delta N\). Thus every hidden root stays a singleton; furthermore no fused nonsingleton anchor contains a hidden slot. This feature is crucial to preserve the hidden intersection argument. At a fixed shift choice let the fused map \(F_B y=\sum_{v\in B} c_vL^{t_v}y\), amplitude \(g_B=\prod_{v\in B}f_v\circ L^{t_v}\), and quotient projection \(Q:G_M^r\to G_M^r/K\). The exact fused coset score is the normalized uniform dual average on \(\widehat{G_M^r/K}=K^\perp\) of the product \(\widehat g_B((QF_B)^*\gamma)\) times the unit offset character. In particular no sum over fine offsets is taken separately. All triplets or larger groups cost exponentially small absolute transform sup, while every singleton has its O(N) character cap and every pair has bounded L1. Thus partitions with a larger block cost at most \(C N^{2s}e^{-cN}\) after all lag/clock sums, as before.

**Noncollapsed pair on the quotient.** Let B be a pair with nonzero scalar-matrix fused column in the sense of the raw distinct proof: either its reroot lag is nonzero modulo m, or the lag is zero and original columns are not opposite. On the full carrier the shortest representative of the lag gives \(|\ker F_B|\le C e^{Hm/2}\), by the determinant of one nonzero row \(aI+bL^d\) with \(|d|\le m/2\). For the quotient, the exact finite homomorphism identity is
\[
 |\ker(QF_B)|=|\ker F_B|\,|K\cap\operatorname{im} F_B|. \tag{2}
\]
For every element of the intersection write \(F_By=\sum_{\ell\in F}c_\ell x_\ell\), with \(y\in G_m\), \(x_\ell\in G_{m_\ell}\). For each hidden slot \(\ell\) choose a row with nonzero coefficient on it and multiply this row equality by the original commuting product \(\prod_{u\ne\ell}(L^{m_u}-I)\). It kills all the other hidden roots; it also kills \(F_By\), since the paired anchor period m occurs among these other original slots and the fused map commutes with L. The gcd replacement from the quotient-coset proof therefore pins each \(x_\ell\) in a kernel of size at most \(C e^{H(s-1)\delta N}\). Counting representing hidden tuples gives
\[
 |K\cap\operatorname{im}F_B|\le C e^{H(s-1)\delta N|F|}. \tag{3}
\]
The finite pushforward Parseval inequality on the quotient and the fused pair's actual squared root energy then imply
\[
 \mathbb E_{K^\perp}|\widehat g_B((QF_B)^*\gamma)|
 \le \sqrt{|\ker(QF_B)|}\,\|g_B\|_2
 \le C \exp\big[-(H/4-\kappa/2)m+H(s-1)\delta N|F|/2\big].
\]
Since \(m\ge a_0N\), \(|F|\le q\) and \(H(s-1)\delta q\le a_0(H-\kappa)/4\), the final expression is at most \(C e^{-a_0(H-3\kappa)N/8}\). This makes **every noncollapsed pair exponentially small even on the huge coset**, uniformly in all other shifts and actual signed amplitudes. Take sup on all other blocks and pay the polynomial lag and clock count (at most \(C N^{2s}\) after normalization). This uses neither phase independence nor the positive absolute half-density pressure of singleton roots.

**Collapsed pairs.** Every remaining nonsingleton block is one exact zero-lag opposite-column pair. Its column is identically zero, its g-factor bounded by the actual quadratic energy, and it has no lag multiplicity. For a partition with p such pairs and u=s−2p singletons, keep the partial original bases \(B'_\nu=B_\nu\cap\{\text{singletons}\}\) and \(g=|B'_1|+|B'_2|\ge2r-2p\). For \(F=\varnothing\), this is exactly the raw distinct proof: the partial-basis estimate plus gcd locking on singleton clocks alone gives normalized order \(O(N^{\lfloor u/2\rfloor-p-g})\) and exponentially small error. In particular the exponent is \(\le\lfloor s/2\rfloor-2r\).

For \(F\ne\varnothing\), run the quotient argument on the singleton variables only. The rule leaves one visible original isolated slot j, also necessarily singleton. The original constraint now depends only on singleton roots and hidden coset term; the earlier all-other-original-slot product still kills every unwanted term. The same gcd replacement fixes one affine fibre for \(x_j\) of size \(C e^{H(s-1)\delta N}\). Restriction to it reduces both L2 and sup of the actual singleton amplitude to at most \(C e^{H(s-1)\delta N-(H-\kappa)a_0N/2}\). Each projected partial-basis character system is the full product character system on its partial original basis-carrier subgroup restricted to the annihilator of its intersection with K: its index is \(|K\cap\mathscr A_{B'_\nu}|\), at most the original-basis intersection estimate \(C e^{H(s-1)\delta N|F|}\). The partial column maps are injective by their inclusion in original unimodular bases, and the character-extension argument applies to these partial carriers verbatim. Cauchy between these partial-basis products and the sup bounds on the rest, with the exponentially improved j factor regardless of basis membership, now gives per-clock bound
\[
  C N^{u-g}\exp[H(s-1)\delta N(|F|+1)-(H-\kappa)a_0N/2]
  \le C N^{u-g}e^{-a_0(H-\kappa)N/4}.
\]
There is no need to count singleton locks in this nonempty hidden case, since every such tuple contains a retained visible isolate. The polynomial number of all clocks is harmless. Summing the finitely many partition terms proves (1). The previously established bound on S_K and the triangle inequality give the same total raw bound on S_{K,dist}. Exact common-sum stars and paired sparse Kirchhoff graphs satisfy the same condition \(\lfloor s/2\rfloor<2r\); the original bounded factorial-test weights and signed time sum-zero restriction are permitted.

The proof also permits arbitrary **additional fixed affine homomorphism equalities**, chosen from the clock tuple, if desired: Fourier-invert their deltas first and fix their dual characters. This translates each fused factor's restricted Fourier argument by a fixed character of its original carrier, equivalently multiplies its amplitude by a modulus-one character. Formula (2), every fibre size, L1/L2 estimate and the partial-basis index bound are unchanged. The singleton sup bound, including after fibre restriction, is unchanged by a character translation. Average back after the uniform estimates. This last assertion concerns the signed bound only; extra constraints may make an otherwise accessible offset infeasible.

**Exact source dependency:** `primitive_distinct_orbit_raw_network_cancellation.md` (fifth-wave ordinary scalar C theorem, §§2–4); `native_quotient_offset_network_cancellation.md` (fifth-wave quotient theorem, §§1–3). The new synthesis uses (2) and (3), and the elementary exponent margin. It is an actual marked primitive distinct signed deletion on an exponentially large coset, not a proof of the complete unmarked BGS conjecture.
