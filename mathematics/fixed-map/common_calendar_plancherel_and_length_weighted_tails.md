# Common-calendar Plancherel and length-weighted signed tails for native clustered carries

**Registry:** BGS-TRACE-1881. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


Prospective TRACE1881; actual original fixed deterministic model, \(N=41^n\), \(\tau=10^{-80}\), \(L=\left(\begin{smallmatrix}3&-4\\-2&3\end{smallmatrix}\right)\), \(\lambda=3+2\sqrt2\), \(H=\log\lambda\), \(b=13\log10\). All amplitudes and signs below are the original physical ones, not a resampled phase model. This improves the after-root-sum absolute bound and controls high-active-fraction long-run **pattern** sums; it does not estimate the no-long-blank complement, \(V_N\), or BGS.

## 1. Exact objects and imported norm inputs

Let \(G_m=\ker(L^m-I:\mathbb T^2\to\mathbb T^2)\); \(a_j=[L^ja]_c\in[-1/2,1/2)^2\); the cyclic carry digit \(n_j(a)=a_{j+1}-La_j\in\mathbb Z^2\). The original unrestricted rooted correlations are
\[
 C(a)=\sum_{x\in G_m}\beta_m(x+a)\overline{\beta_m(x)}.
\]
Use the complete true invariant-character group \(\widehat G_m\) with probability counting measure. The exact Bloch trace \(F\) satisfies \(C(a)=|\widehat G_m|^{-1}\sum_\chi F(\chi)\overline{\chi(a)}\) in the consistent character convention; \(F=|\operatorname{Tr}U_{N,\chi,m}|^2\) and \(0\le F\le N^2\). No group-size factor is present in finite Plancherel for these coefficients.

The following are exact prior inputs, at the same coupling and in the original cyclic relative time order.

* The single integer-total-jump cutoff \(J=\lfloor.17N\rfloor\) gives \(F^{[J]}\), with \(\|F-F^{[J]}\|_\infty\le E_N=N^2 m\delta(1+\delta)^m\), \(\delta=e^{-3.225N}\). Its true aperture \(P\) is the rectangle \(|l_s|\le.207N,\ |l_u|\le.037N\), so \(R=.244N\); the stable/unstable Green bounds ensure no alias at all projected steps.
* For a **fixed** certificate \(\mathcal E\) of disjoint cyclic zero intervals of the displacement, of total length \(B\) and number \(q'\), insert the same aperture at all vertices at least four edges inside each end. These projected finite traces \(F_{\mathcal E}^{[J]}\) use the original terminal phases. For **every** \(a\ne0\) whose word has that certificate (zeros on all its prescribed edges),
\[
 \widehat{F^{[J]}}(a)=\widehat{F_{\mathcal E}^{[J]}}(a).
\]
Indeed the universally defined integer lift of every cut path at such a coefficient is \(l_j=NJ_s a_j+z_j\), \(z_{j+1}=A z_j+w_j,\ A=L^{-t},\ d(w_j)\le J\); on each retained vertex it lies in that aperture independent of which eligible \(a\) it was. Dropping other paths does not change any coefficient with that certificate, and projection adds none. Inserting a projector at these predetermined dates does not depend on unknown \(a\) within the certificate, on roots, or on \(\chi\). In particular this is one function of \(\chi\) simultaneously for every eligible \(a\), not separately rotated formulae for the coefficients.
* The weighted clean norm on the genuine traceless sector is \(\|Q_{23}TQ_{23}^{-1}\|_{2\to2}\le10^{-13}\); its condition number on the aperture is \((8R)^{46}\). The scalar stays exactly 1 under both the cutoff and all these projections and has no nonzero displacement coefficient. At most eight edges per interval are lost. Consequently
\[
 \|F_{\mathcal E}^{[J]}-1\|_\infty
 \le N^2(8R)^{46q'} e^{-b(B-8q')}(1+\delta)^m=:\mathcal B(q',B).
 \tag{1}
\]
Short intervals can be discarded; if \(B-8q'<0\), (1) is still a valid upper bound. An interval crossing the original time seam is treated in the norm estimate by grouping the already-defined trace product; its terminal conjugation is diagonal and commutes with the aperture and weight. There is no character-dependent rechoice of origin.

Precise sources: the explicit common cutoff and simultaneous path-retention input in BGS-TRACE-1863, `native_positive_density_clustered_carry_cancellation.md` §2, and its sharp rectangle in `native_topological_entropy_clustered_winding_cancellation.md` §2; the strongest clean factor in `native_clean_twenty_three_exact_symbol_dyadic_contraction.md` §§1–4 (fourth-wave recovered source). Applying Plancherel to a common compressed function, as opposed to a common cutoff alone, has prior use in BGS-TRACE-1774 §6 for arbitrary-template tubes; the new assertion here is its quantitative application to clustered certificates, the norm budget and consequences below.

## 2. Certificate-dependent Plancherel, with no union/counting error

For any finite library of \(M\ge1\) specified certificates \(\mathcal E_i\), and any chosen set \(S\subset G_m\setminus\{0\}\) contained in their union, partition \(S\) into groups \(S_i\) by choosing one eligible certificate for each \(a\), using any fixed deterministic rule. Empty groups may be ignored. This is simply partition of **displacement labels**, before Fourier estimation; no projection depends on pair phases or base roots. For \(1\le p\le2\) we claim the exact finite estimate
\[
 \|C|_S\|_{\ell^p}
 \le \left(\sum_i |S_i|^{1-p/2}\,\mathcal B(q_i,B_i)^p\right)^{1/p}
       + |S|^{1/p-1/2} E_N.                                             \tag{2}
\]
For \(p=2\) omit any empty group (thus no \(0^0\)). On each group the cutoff coefficients literally equal the corresponding projected coefficients, with scalar 1 removed. Plancherel on \(\widehat G_m\) bounds their \(\ell^2\) norm by (1), and finite Hölder gives the \(p\)-norm bound after multiplying by \(|S_i|^{1/p-1/2}\). Disjoint groups permit summing their \(p\)-powers. The error between original trace and one common unprojected cutoff is one Fourier vector of \(\ell^2\) norm at most \(E_N\); apply Hölder **once**, then triangle. In particular for uniform budgets \(q_i\le q,\ B_i\ge m-K\), writing \(s=|S|\) and \(M\) for the number of certificates,
\[
 \|C|_S\|_{\ell^2}\le\sqrt M\,\mathcal B(q,m-K)+E_N,\qquad
 \|C|_S\|_{\ell^1}\le\sqrt s\big(\sqrt M\,\mathcal B(q,m-K)+E_N\big).      \tag{3}
\]
The second inequality follows directly from the first. Neither uses the false assertion that the signed sum on arbitrary subsets can be controlled by the signed sum on each member of a cover. The potentially exponential number \(s\) of displacements is charged **half** its entropy in both the first and the cutoff term of the \(\ell^1\) estimate, versus the previous first-term charge \(s\).

## 3. Native entropy budgets and full-alphabet numerical ranges

Let \(S=\{a\in G_m\setminus\{0\}: n_j(a)\text{ vanishes on a union of at most }q\text{ cyclic intervals of total length }\ge m-K\}\). The complementary active calendar permits the full centered alphabet (or a fixed subalphabet of size \(A_0\ge2\) containing zero). By the cyclic transition positions and complement, \(M\le2\sum_{j=0}^q {m\choose 2j}\). For integer \(0\le K<m\), the class is empty if \(q=0\). The topological entropy source proves full native seam-stratum language size \(\le C\lambda^\ell\) on any contiguous \(\ell\)-edge interval, including every half-open boundary word. A complete cyclic word determines the offset uniquely. Thus \(s\le M C^q e^{HK}\) for the full alphabet; for a restricted alphabet use \(s\le M A_0^K\). Put \(H_0=H\) or \(\min(H,\log A_0)\), respectively.

For \(K=\lfloor e m\rfloor,\ 0<e<1\), \(q=\lfloor m/(\log(2N)\log\log(3N))\rfloor\), one has \(\log M=o(m),\log s\le eH_0m+o(m)\); \(q\log(8R)=o(m)\) and, on nonempty clocks, \(\log N=o(m)\). These statements hold uniformly over \(1\le m\le DN\) for any fixed \(D>0\). Hence for **every** fixed \(e<1\) there are \(c,C>0\) such that
\[
 \|C|_S\|_2 \le C(e^{-c m}+e^{-c' N}).
 \tag{4}
\]
In particular, its squared Fourier energy is exponentially small at each nonempty clock, without any entropy restriction on \(e\) other than strictly below one. Summing from the earliest nonempty clock proves the superpolynomial bound \(C\exp[-c''\log(2N)\log\log(3N)]\) for the sum of those squared energies. For the after-root \(\ell^1\) norm, (3) gives the same exponential/superpolynomial conclusions if
\[
             \frac{eH_0}{2}<(1-e)b,\qquad
             \frac{D eH_0}{2}<3.225.                                    \tag{5}
\]
The second strict inequality is independent of the number of clean intervals and is the cost of the true unprojected full-character cutoff. For the full alphabet, using only \(H<1.763,\ b>29.9\), \(e=.970,\ D=3.75\) leaves margins \(>.0419,\ >.0185\), respectively. In particular \(97\%\) of the clock may be arbitrarily active on a union of these intervals, over the complete canonical band and through \(3.75N\), with no parity restriction. This strictly improves the earlier .94 through 3.8N with a somewhat shorter clock ceiling. The main entropy threshold is \(b/(b+H/2)=.9714\ldots\). Positive contrast is genuine: on each macroscopic band the single contiguous active interval already contains \(c\lambda^K\) genuine displacements with more than \(K/4\) nonzero carries, with \(W_m(a)=\sum_x|\beta_m(x+a)\beta_m(x)|\) at least \(c e^{-10^{-68}K}\) per such direction by the prior topological entropy/pressure source. The conclusion is not unsigned suppression inside the original root sum. For these positive-weight comparisons restrict to \(m\le5N\), the stated native pressure input range.

A broader truly dispersed schedule is available at \(aN\le m\le DN\), with any fixed \(a>0\): take \(q=\lfloor\rho m/\log(2N)\rfloor\). Then the certificate count still has \(\log M=o(m)\), but the main exponent now gains \(46\rho m\). Formula (4) holds if \(46\rho<(1-e)b\), and formula (5)'s first strict inequality becomes \(eH_0/2+46\rho<(1-e)b\); the second is unchanged. For example \(e=.970,\ D=3.75,\ \rho=1/2000\) still works for the full alphabet. Thus the number of allowed intervals grows by a \(\log\log N\) factor relative to the preceding standard schedule, and may disperse around the entire cycle. This assertion is for macroscopic clocks; at much earlier clocks the dimension prefactor must be retained.

## 4. A global squared-energy transfer to distinct primitive ground amplitudes

On \(m\le5N\) let \(\alpha_m(x)\) be the actual W6 ground amplitude, with \(\alpha_m(x)=\alpha_{[x]}\) on least-period-\(m\) roots. Denote by \(C^p(a)\) its correlation restricted to distinct geometric primitive orbits. For nonzero \(a\) define the bad parts by exact exclusions. The prior relative remainder and pressure estimates are \(\|\beta_m-\alpha_m\|_2\le C(.175)^m\), \(\|\beta_m\|_2+\|\alpha_m\|_2\le C\), and \(|\beta_m(x)|+|\alpha_m(x)|\le C e^{-(H-\kappa)m/2}\), \(\kappa=3\cdot10^{10}\tau\), as stated in the pressure refinement, based on TRACE1208/1249/1312. This also covers imprimitive roots for the period \(m\) formula.

For counting \(\ell^p\) on \(G_m\), write \(\widetilde v(x)=\overline{v(-x)}\), convolution with unnormalized sum, and \(\mathcal F v(\chi)=\sum_x v(x)\overline{\chi(x)}\) the **unnormalized** root Fourier transform. Every character satisfies \(|\mathcal F\beta_m|\le N\) by the true full Bloch cap. Thus \(\|u*\widetilde\beta_m\|_2\le N\|u\|_2\), since Plancherel for this transform uses \(1/|G_m|\). Also \(\|u*v\|_2\le\|u\|_1\|v\|_2\) by the triangle inequality for translated vectors. Since \(|G_m|\asymp e^{Hm}\),
\[
 \|\beta_m-\alpha_m\|_1\le C e^{(H/2+\log .175)m},
\]
which decays exponentially. Two telescoping terms and Young's bound make the full-to-ground correlation difference globally exponentially small in \(\ell^2\).

Let \(I=\beta_m\,1_{\rm imprimitive}\). There are at most \(Cm e^{Hm/2}\) imprimitive roots (union over proper divisors). Then
\[
 \|I\|_2\le C\sqrt m\, e^{-(H/4-\kappa/2)m},
 \qquad \|I\|_1\le Cm e^{\kappa m/2}.
\]
The same identities for \(I*(\widetilde\beta_m)\), \(\beta_m*\widetilde I\), and \(I*\widetilde I\), appearing with signs \(+,+,-\) in the exact removed population, give exponential global \(\ell^2\) estimates up to polynomial factors in \(N,m\). Ground replacement in the restricted primitive shore likewise uses its difference's \(\ell^1\) and bounded \(\ell^2\), as above.

Finally for the distinct-root, same-geometric-primitive-orbit contribution \(R(a)\) on \(a\ne0\), cyclic equality makes it a sum of \(|\alpha_m(x)|^2\). Hence \(R(a)\ge0\), \(\sum_{a\ne0}R(a)\le(m-1)\sum|\alpha_m|^2=O(m)\). For fixed nonzero \(a\), the number of primitive roots with \(L^jx-x=a\) for a given \(j\not\equiv0\bmod m\) is at most \(|G_{\gcd(j,m)}|\le C e^{Hm/2}\). Summing over \(j\) gives \(\|R\|_\infty\le C m e^{-(H/2-\kappa)m}\); therefore \(\|R\|_2\le(\|R\|_1\|R\|_\infty)^{1/2}\). Combining,
\[
             \|(C-C^p)|_{G_m\setminus\{0\}}\|_2
                 \le C(1+N+m)^C e^{-c m}.                              \tag{6}
\]
This is a global \(\ell^2\) error, not \(\sqrt{|S|}\) times a per-direction modulus bound. It needs no uniform twisting theorem for double repeats. In the nonempty standard loglog schedule the polynomial is absorbed, and in any fixed macroscopic band it is also absorbed. Thus (4) holds for the **distinct primitive ground** correlations at every \(e<1\) under its respective schedules. Formula (6) does not give \(\ell^1\) transfer at \(e=.97\); using Cauchy over exponentially many directions would exhaust its margin. The diagonal \(a=0\) is excluded, as it is removed in \(C^p\).

## 5. Exact length-triggered signed pushforward, including virtually all active time

This provides a different extension to arbitrarily high active fractions, with a precise mark class. Use \(m\le5N\), \(L_N=\lceil C_0\log(2N)\rceil\), a sufficiently large **fixed** constant \(C_0\) (e.g. 100 for all-root estimates below). At each cyclic entrance \(j\) define \(X_j(a)=\ell\) if the digit at \(j-1\) is nonzero and the **maximal** cyclic zero run from \(j\) has length \(\ell\ge L_N\), ending at another nonzero digit. Otherwise \(X_j(a)=0\), and put \(X(0)=0\). The all-zero cyclic word implies \(a=0\); each positive run for any other \(a\) has \(\ell<m\). Define its total recorded blank length \(B(a)=\sum_j X_j(a)\).

For every real \(T>0\), each bounded complex function \(f\) of the full locations-and-lengths vector with \(\|f\|_\infty\le1,\ f(x)=0\) when \(\sum_j x_j<T\), one has uniformly
\[
        \left|\sum_{a\ne0} C(a) f(X(a))\right|
                  \le C e^{-bT/2}+C e^{-2N}.                           \tag{7}
\]
Equivalently the total variation of the complex **pushforward** over patterns with \(B\ge T\) is bounded by the same RHS (take phase of each signed subtotal). Neither (7) nor that equivalent version controls absolute values before the pushforward.

**Boolean accounting and length gain.** For \(I\subset\{0,\ldots,m-1\}\) set \(f_I(x_I)=\sum_{J\subset I}(-1)^{|I|-|J|} f(x_J,0)\), with vector entries omitted set to zero. Extend any given pattern function by zero to unobserved positive patterns if necessary. The exact identity \(f(X)=\sum_I f_I(X_I)\) follows from the Boolean Möbius inversion. The empty term vanishes, and \(f_I\) vanishes if any listed coordinate is zero (pair the subsets differing by that coordinate). Crucially, if \(\sum_{j\in I}x_j<T\), **every** subvector in the alternating sum has total \(<T\); thus \(f_I=0\). Its modulus is at most \(2^{|I|}\). Expand \(f_I(X_I)\) over the positive exact integer lengths \(\ell_j\) at those entrances. A nonempty event with \(q'=|I|\) entails pairwise disjoint zero intervals, precisely because an entrance has a nonzero preceding digit. Its total prescribed blank length \(B=\sum\ell_j\) is at least \(\max(T,q'L_N)\); infeasible events vanish identically. There are at most \(m^{2q'}\) choices of the clocks and exact lengths, in particular no hidden count of individual displacements.

For one fixed event denote its indicator by \(V\). Existing exact full-group Wiener estimates give \(\|V\|_{\mathcal A(G_m)}\le(Cm^{18})^{q'}\): an exact maximal positive length is a prescribed zero-run cylinder and the two endpoint nonzero tests. The one-cylinder norm \(O(m^6)\) is from the actual endpoint-strip equality in the native \(L\) chart and the auxiliary cyclic interval character proof, in the logarithmic-blank source; no product rule for ordinary indicators failing to obey exact wraps is used. Intersections pay multiplication of Wiener norms, valid on the full finite group. The event vanishes at zero. Its projected cut trace is (1), preserving all coefficients of \(V\) on their actual support. Fourier inversion and the **one** original uniform cutoff error yield
\[
 \left|\sum_a V(a) C(a)\right|\le (C m^{18})^{q'}
                           \big[\mathcal B(q',B)+ E_N\big].
\]
This does not follow from bounding a signed sum on a larger cylinder and taking a subset.

Now \(e^{-bB}\le e^{-bT/2}e^{-b q' L_N/2}\). With coefficients \(\le2^{q'}\), the total clean contribution is at most \(N^2(1+\delta)^m e^{-bT/2}\sum_{q'\ge1}[2C m^{20}(8R)^{46}e^{8b}e^{-bL_N/2}]^{q'}\). For \(m\le5N\), \(8R<2N\); for all large \(N\) a fixed \(C_0\ge100\) makes the bracket at most \((2N)^{-4}\), so the sum with \(N^2\) is bounded. The cutoff cost summed over all \(q'\le m/(L_N+1)\) is at most
\[
 E_N\sum_{1\le q'\le m/(L_N+1)}(2C m^{20})^{q'}
     \le E_N(m+1)e^{21m/C_0}.
\]
This is \(O(e^{-2N})\) for \(C_0\ge100\). These estimates also handle the empty early classes (where the sum is zero without a projection) and prove (7).

The older logarithmic-blank source, §6 pattern result, permits arbitrary bounded pattern tests vanishing at zero and arbitrary fixed inverse-power smallness with threshold depending on the target power. We do not claim that Boolean expansion itself anew. The new point is a **length-triggered exponential rate** with one fixed threshold and no entropy charge proportional to the active fraction. It applies for any \(T_N\gg\log N\) (e.g. \(T_N=\log^2 N\)): it removes, in signed pattern total variation, words with even \(1-o(1)\) potentially active dates and with recorded zeros only on \(T_N\) or more edges, dispersed over as many as \(m/(C_0\log(2N))\) separated runs. It can select, for instance, the exact event of total recorded length in any given interval \([T,T']\), or any bounded mark of locations and lengths. Generic dense words with no long zero run are not in its scope. The cutoff error remains one uniform bound multiplied by a justified Wiener mask cost, not an unrestricted cut-path-selector error. There is no claim of \(\ell^1\) over all individual directions in this larger class.

## 6. Sharper positive same-orbit excision and extensive native primitive pattern tails

Use the folded support–rank theorem TRACE1876, scalar one-input case \(M=(1)\). For any complement \(E\) of a fixed union of \(q'\) blank intervals of total length \(B\), and \(g=\gcd(m,j),\ k=m/g\ge2\), the number of allowed offsets in \((L^j-I)G_m\) is at most
\[
 \exp\left[H\{|E|-|\pi_g E|\}+C_f(q'+1)\log(2m)\right].
\]
This follows because \((L^j-I)G_m=\ker P,\ P=\sum_{v=0}^{k-1} L^{vg}\), and the folded rank for that single column at a date is 1 exactly on \(\pi_g E\). Each such offset has at most \(|G_g|\asymp e^{Hg}\) roots solving \(a=(L^j-I)x\). Since \(|\pi_g E|\ge |E|/k\) (each residue has at most \(k\) preimages),
\[
 g+|E|-|\pi_g E|-m\le-(1-1/k)B\le-B/2.
\]
The true product-weight ceiling therefore bounds the absolute same-primitive-orbit nonzero mass on this certificate by \(C m e^{\kappa m-HB/2+C_f(q'+1)\log(2m)}\), with the factor \(m\) for relative lags. Union over standard loglog \(q\)-certificates now proves that its **entire** mass on \(S_m(K,q)\) is
\[
      \le \exp\{[\kappa-H(1-e)/2+o(1)]m\}.                              \tag{8}
\]
This is exponential for every fixed \(e<1-2\kappa/H\), not merely \(e<1/2\). The proof estimates a positive mass and may overcount overlaps; it is not a new inference about the signed root sum.

For any pattern test of §5, to estimate the same-orbit positive mass where \(B(a)\ge T\), union over all possible chosen exact long-run certificates with \(q'\) nonzero runs and total length \(B\ge T\). There are at most \(m^{2q'}\) of them, and \(B\ge q'L_N\). Splitting \(e^{-HB/2}\le e^{-HT/4} e^{-H q' L_N/4}\) absorbs all polynomial losses per run and the front polynomial in \(m\) by increasing the fixed \(C_0=C_0(C_f)\) (take it sufficiently large that the bracket is at most \((2N)^{-C_f-4}\)). This gives the bound \(C e^{\kappa m-HT/4}\).

There is also a signed estimate for the imprimitive endpoints at macroscopic \(a_0N\le m\le5N\), \(a_0>0\), using the prior independently checked theorem `physical_uniform_twist_full_primitive_shadow_20261206.md` §§1–7. It supplies \(\sup_{\chi\in\widehat G_m}|\mathcal F(\beta_m1_{\rm imprimitive})(\chi)|\le C N^C e^{-c_1m}\), for some fixed \(c_1>0\), including true even half-repeat sectors and every true winding character. The signed difference of unrestricted and primitive correlation Fourier-side functions is bounded by \(CN^C e^{-c_1m}\), using precisely the full Bloch cap \(N\), the product identity, and inclusion–exclusion. The previous Möbius/Wiener sum bounds \(\|f(X)\|_{\mathcal A}\le C(m+1)e^{21m/C_0}\). Increase \(C_0\) so \(21/C_0<c_1/2\); the imprimitive error is then \(O(e^{-c_2m})\) on this band. Replacing the native amplitudes by the true W6 ground costs similarly: the unnormalized Fourier transform of their difference has supremum bounded by its decaying \(\ell^1\) from §4 (also on either primitive shore), and the true primitive Fourier cap is at most \(N+CN^Ce^{-c_1m}\). Increasing \(C_0\) absorbs this cost as well. This argument specifically invokes the prior strong **uniform twisting** half-repeat theorem for signed masks, unlike the global \(\ell^2\) transfer of §4.

Thus (7) transfers to true distinct-primitive-ground correlations on this macroscopic band whenever \(T\ge\theta m,\ \theta>4\kappa/H\), with a bound \(C e^{-c(\theta)m}\) on the same pattern total variation. All constants may depend on the fixed model and \(\theta,a_0\), and no uniformity across \(\tau\to0\) is asserted. For \(T=o(m)\) the all-root theorem (7) is still valid, but the displayed pressure-loss ceiling does not give exponential same-orbit control at that vanishing extensive fraction. Nor does the primitive pattern result bound signed arbitrary subsets of individual geometric pairs or the unmonitored residual.

## Verification and novelty boundary

Source locations and reviewed hashes in the integrating local tree prior to this contribution: `native_positive_density_clustered_carry_cancellation.md` SHA256 76cf624ab773b4bba82b3c9f48c61d6e9eccd4308b3cfdb24df2ca6ef9d19c89; `native_topological_entropy_clustered_winding_cancellation.md` c02990dc30bf247b79cf03a99558210c57983818f6ff3e58e4f376724bb5bf04; `native_clean_twenty_three_exact_symbol_dyadic_contraction.md` 2295a8be2e16b0ac116a187e4d9ba4dc9e34d2d15665c9c7127cb164ac6baf84; `native-arbitrary-calendar-convex-tube-winding.md` 3b3b03558703abc076527f5e6a8392ed0dbe78d2ec87f15862b2374612676377; `physical_logarithmic_blank_winding_suppression_2026-12-04.md` f3f4870985fe703c802cb058916b4874cf2f3f578e3d1296a8d862df623b98b4; `physical_uniform_twist_full_primitive_shadow_20261206.md` ed829b4b6b47197eb08b2f7fca55ddb51b96547432eed0eccbb54c0687650014. For folded entropy §6 uses the previous wave's TRACE1876 proof, with its precise one-column theorem; not a new phase space or potential. Finite tests exercise the Fourier normalization, grouped partition, seam/zero scalar, Boolean Möbius threshold, exact mixed period counts and strict rational margins; Lean formalization is finite/algebraic only. Inherited analytic pressure, cut and clean-step inputs and the full asymptotic transfer are not implied by those tests.
