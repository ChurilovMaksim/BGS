# An explicit authentic minus-four sector of the unmarked full primitive W6 interference through literal level 48

At a tested clock \(5N/4\le m\le7N/4\), \(N=41^n\), \(s=N\tau_N\), let \(G=\operatorname{Fix}(L^m)\). Use the actual original root amplitude \(\beta_X\), the bare phase \(\kappa(X)\) of unit modulus, and the original ordered different FULL length-\(m\) primitive orbit pairs of c55e864c, with their actual signed product and no additional weight or projected dynamics. We select such pairs by an entirely prescribed arithmetic test on the displacement \(v=Y-X\).

Write the bare polarization character as \(\Phi(v)(X)=e(N\det((L^m-I)X,v))\). This is a homomorphism \(G\to\widehat G\), with kernel \(K=G[N]\) by TRACE899's perfect pairing. Let \(\mathscr D_m\) be the actual finite raw frequency library in \(\widehat G\): all characters obtained by transporting one of the true 32 Weyl letters from a date to the final period. Equivalently these are the classes of \(T^{m-1-j}d\) for the corresponding raw labels and dates, in a fixed symplectic convention. The set is closed under negation. Let \(S_r\subset G\) be the preimage under \(\Phi\) of all sums of \(\le r\) members of \(\mathscr D_m\), including the empty sum; the choice of opposite symplectic sign has no effect. Denote by \(J^{\rm far}_m\) the signed full-distinct primitive subtotal with \(Y-X\notin S_r\), and \(J^{\rm near}_m\) the complementary subtotal **in the original zero-characteristic interference**, not an inserted charge measurement.

For the literal original \(\tau=10^{-80}\), the explicit choice \(r=\lfloor m/20\rfloor\) gives, at **every** tested clock and every \(33\le n\le48\),
\[
 \boxed{\quad |J^{\rm far}_m+(m-1)|<e^{-.03m},\qquad
       |J^{\rm near}_m-(|\operatorname{Tr}U^m|^2-1)|<e^{-.03m}.\quad}    \tag{1}
\]
Thus the full original signed outside canonical sector is \(-F_N+D_N+O(e^{-.03N})\), i.e. genuinely \(-4+O(1/N)\), using \(F_N=4-(16N-12)/N^3,\ D_N=2F_N/(3N)\). This is substantially **after** the previously isolated arithmetic radical has lost all its order-one mass, not just the bare sign or its pre-transition perturbation. The near library contains \(\le N^2 e^{.374m}\) displacements among \(\asymp e^{1.7627m}\); the complement is the full overwhelmingly larger set. For \(34\le n\le45\) the nonzero radical's full-distinct contribution is \(<10^{-1100}\) by a7cceb79, so the complete complementary **nonradical** near subtotal equals \(V_N-D_N+O(e^{-.03N}+10^{-1100})\). No unknown lower bound on \(V_N\) or positive nonradical sign in those dimensions is assumed. The authentic large negative sector is unconditional.

Along any weak-step family \(s=o(1)\), choose instead \(r=\lceil 8(1.151)m|s|+\log^2(2+m)\rceil=o(m)\). The cardinality of \(S_r\) is then \(e^{o(m)}\), while both per-clock conclusions in (1) hold with \(O_D(N^{-D})\) for every fixed \(D>0\). More generally the fixed choice \(r=\lfloor m/20\rfloor\) and its exponentially small error hold at all sufficiently large \(N\) when \(|s|\le.003\). This is a genuine weak-step signed-sector identification, not a proof of the complete \(V_N\) or of a limit as \(N\to\infty\) at fixed nonzero \(\tau\), for which \(s=N\tau\) eventually grows without bound.

## 1. The actual forced frequency shift at an arbitrary nonradical displacement

Put \(\gamma_X=\overline{\kappa(X)}\beta_X\) and use the unitary finite Fourier basis \(|G|^{-1/2}\xi(X)\) with coefficients \(c_\xi\). By the actual plane affine Weyl-word identity of c55e864c and 358497db §1 each chronological word contributes to just **one** coefficient \(c_\xi\), namely its whole transported net frequency, times its complex scalar of modulus given by the raw Taylor weight. This is just an expansion of the unaltered amplitudes, even when many words interfere in the same class. Zero-coupling common metaplectic phase has modulus one. If the total number of generator letters across all dates is \(h\), the summed absolute word weight is at most \((a m|s|)^h/h!\), \(a=1.151\), by the multinomial identity for the \(m\) Taylor exponentials and the true Wiener bound \(\sum|a_d|<a\). As fixed finite-\(N,m\) exponential series these may be regrouped absolutely.

The exact bare quadratic polarization \(\kappa(X+v)=\kappa(X)\kappa(v)\Phi(v)(X)\) gives the original, not chirp-removed, autocorrelation at *every* \(v\):
\[
 C_m(v):=\sum_X\beta_X\overline{\beta_{X+v}}
      =\overline{\kappa(v)}\sum_{\xi\in\widehat G}
               c_{\xi+\Phi(v)}\,\overline{c_\xi}\,\overline{\xi(v)}.        \tag{2}
\]
Additive notation is used for characters under multiplication. This is the forced nonradical boundary shift. In particular unshifted vacuum correlation for \(v\notin K\) would be the WRONG observable. For any pair of actual words with total number of letters \(h\le r\), their frequency difference is a sum of at most \(r\) library letters since the raw support is symmetric. Such a pair contributes nothing in (2) when \(v\notin S_r\). Each other fixed pair can satisfy its forced shift relation for at most \(|K|\) different \(v\), regardless of whether its difference is attained. Sum first over \(v\), then over the two ordered shore words. This proves
\[
  \sum_{v\notin S_r}|C_m(v)|
              \le |K|\sum_{h>r}\frac{(2a m|s|)^h}{h!}.                    \tag{3}
\]
In particular there is NO factor \(|G|\) or uncontrolled sum over exponentially many outside directions. Absolute values in (3) are taken **after** coherently adding all starting roots at a given displacement, not on the original individual root-pair amplitudes. Finally the elementary multiset bound is
\[
             |S_r|\le |K|{32m+r\choose r}\le N^2{32m+r\choose r}.         \tag{4}
\]
No premise about sparsity of a measured word or a Poisson limit is needed; (1) is independent of 6abe5f99's positive charge measurement.

## 2. Both improper shores and the true same-full diagonal

Let \(P\subset G\) consist of roots of exact period \(m\), \(p_m=\sum_X\beta_X=\operatorname{Tr}U^m\) up to a common unit scalar, and \(r_m=\sum_{X\notin P}\beta_X\). C55e864c's restricted-subgroup quadratic Gauss sum for each genuine affine plane word gives
\[
  |r_m|\le 2Nm^2 e^{a|s|m}\lambda^{-m/4},\qquad
            |\beta_X|^2\le2e^{2a|s|m}\lambda^{-m},\quad\lambda=3+2\sqrt2.
                                                                            \tag{5}
\]
Both hold by the same norm and finite-group argument for the small real \(s\) used here (not by extrapolating a finite decimal from a previous level). Hence the **global signed** contribution with at least one improper shore has absolute value at most \(2N|r_m|+|r_m|^2\), from \(|p_m|^2-|p_m-r_m|^2\) and true unitarity \(|p_m|\le N\). For any fixed \(v\), improper \(X\) or \(X+v\) occur at most \(2m\lambda^{m/2}\) times by the proper divisors. Thus the improper contribution inside \(S_r\) costs at most \(4m|S_r|e^{2a|s|m}\lambda^{-m/2}\), including \(v=0\). Its **outside signed total** is the global minus the inside; no attempt is made to sum absolute improper products over the whole big group.

On the exact full primitive roots, cyclic invariance makes \(\beta_X\) constant on its \(L\)-orbit. The all-directions same-full-orbit sum is exactly \(m\sum_{X\in P}|\beta_X|^2\); its \(v=0\) part is \(\sum_{X\in P}|\beta_X|^2\). For fixed \(v\ne0\) the equation \(X+v=L^jX,\ 1\le j<m\) has in all at most \(m\lambda^{m/2}\) roots, since each toral fibre in \(G\) has kernel \(G_{\gcd(j,m)}\). Consequently all the remaining same-full-orbit sum inside \(S_r\) costs at most \(2m|S_r|e^{2a|s|m}\lambda^{-m/2}\). At these real \(|s|\le.003<1/200\), 88a31de5 (3) at \(v=0\) gives \(|\|\beta\|^2-1|\le8000(.92)^{m-1}\): this uses the analytic disk's stability, not its smaller-radius cubic expansion. Squared mass on proper roots is at most \(2m e^{2a|s|m}\lambda^{-m/2}\). The same-full-orbit contribution **outside** is therefore \(m-1\) up to the displayed exponentially small errors. Subtracting these two exclusions from (3) proves the first assertion of (1). Equally, inside \(S_r\) the complete sum of \(C_m\) is \(|p_m|^2\) up to (3), the improper sum is exponentially small, and only the zero-displacement same-full part supplies \(1+o(1)\). This proves the second assertion without accidentally removing the diagonal twice.

## 3. Uniformity and explicit literal ranges

For \(r=\lfloor m/20\rfloor\), \(|s|\le.003\), put \(x=2a m|s|\). Since \(e x/(r+1)<.38\) and \(x/(r+2)<.14\), the elementary factorial/geometric tail is \(\sum_{h>r}x^h/h!\le1.2(.38)^{m/20}\). The standard binomial upper \({A\choose r}\le(eA/r)^r\), using monotonicity of \(z\log(e(32+z)/z)\), gives \({32m+r\choose r}<e^{.374m}\). Since \((\log\lambda)/2>.88\) and \(2a|s|<.00691\), the inside improper and same-full terms are bounded by \(6m^3e^{-.499m}\). The global proper trace has \(|r_m|\le2m^3e^{-.436m}\). The remaining norm correction after multiplication by \(m\) is at most \(8000m(.92)^{m-1}+2m^2e^{-.873m}\). These bounds, (3)'s \(1.2m^2(.38)^{m/20}\), and \(2N|r_m|+|r_m|^2\) sum to \(<e^{-.03m}\) for \(m\ge10^6\) (the endpoints and monotone exponential envelopes are certified in the finite replay). Every \(N=41^n,\ 33\le n\le48\) has \(m>10^6,\ 0<s=N\,10^{-80}<.003\). For canonical weights \(\sum_mw(m/N)/N^2<3/N\) and \(m\ge5N/4\), giving the asserted canonical errors. No claim is made about \(n=49\) by this bound.

For \(s=o(1)\), the alternative \(r\) is eventually \(<m/20\) and \(e x/(r+1)\le e/4<.68\), making (3) superpolynomially small uniformly in the clocks even after \(|K|\le N^2\). In (4) the entropy bound \(m\,z\log(e(32+z)/z)=o(m)\) for \(z=r/m\to0\) proves the claimed subexponential library. The exclusions remain exponentially small. A crude per-step Wiener bound cannot retain these conclusions when \(N\tau\to\infty\): the number of admitted words and the signed carrier rephasing in (2) would have to be handled differently. There is NO assertion about a universal value of the remaining true near-sector interference in that regime.

**Direct sources.** TRACE899 perfect bare polarization and radical, c55e864c affine winding-word localization and genuine restricted Gauss bound, 358497db explicit character transport, f45cdc7c full primitive and same-orbit counting, 88a31de5 true diagonal stability, a7cceb79 only for the optional 34–45 removal of the small radical. No external scientific contract.
