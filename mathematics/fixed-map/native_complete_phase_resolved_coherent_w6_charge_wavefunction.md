# Phase-resolved coherent law of the whole true W6 winding vector in every measurement basis

Let \(N=41^n\), \(5N/4\le m\le7N/4\), \(s=N\tau_N\) real, \(b=Ns^2\), and use the exact true unmarked root vector \(\beta_X\) and bare unit-phase chirp \(\kappa(X)\) of c55e864c, \(\kappa(0)=1\). Let \(c_\xi\) be the coefficients of \(\overline{\kappa}\beta\) in the unitary Fourier basis of the entire \(G=\operatorname{Fix}(L^m)\). The positive output law of 6abe5f99 identified \(|c_\xi|^2\), not their phases. We now construct an explicit complex vector \(\psi\) such that, uniformly on the tested clocks,
\[
      (1+b)^3\log(2+N)=o(N)\quad\Longrightarrow\quad
 \boxed{\quad\|c/\|c\|_2-\psi/\|\psi\|_2\|_{\ell^2(\widehat G)}\to0.\quad}        \tag{1}
\]
There is **no** minimization over an unknown phase, either per output or for the whole state. The same norm approximation holds in the original root basis after restoring the true bare chirp. Hence every bounded quadratic observable transfers, including complex two-shore coherences; the total variation bound on output probabilities is simultaneous for **every** orthonormal measurement basis. In particular it applies to the actual Fourier basis of the original undephased root amplitudes (the heat-free true compatible-twist trace intensities with their full normalization), not just the specially dechirped basis. A pointwise physical pin multiplied by \(|G|\), and an operator observable whose norm diverges, are not covered by this argument.

Use the actual integer-orbit representatives \(d_\mathcal O\) and \(A_\mathcal O=\sum_{d\in\mathcal O} a_d\), \(c_\mathcal O=|A_\mathcal O|^2\), \(\nu=\sum c_\mathcal O\) as in 6abe5f99. Omit zero-rate types. Each remaining \(|A_\mathcal O|\ge1/4000\), since the individual coefficients are Gaussian integers divided by 4000, and their sum is nonzero. Put \(\mu=\nu m s^2,\ K=\lceil 6\mu+\log(2+N)\rceil,\ G_*=\lceil4000(K+1)\log(2+N)\rceil\). A good unordered catalog \(L\) has at most \(K\) jumps of types \(\mathcal O\) at distinct cyclic dates; all successive cyclic spacings exceed \(G_*\) (the empty list is allowed; a one-element list has spacing \(m\)). At each chosen date put the **unit** plane Weyl \(E_{d_\mathcal O}\) immediately after the bare step, and put the bare step alone elsewhere. The resulting reference word has winding vector
\[
             \beta_X^{L}=q_L\kappa(X)\xi_L(X)/\sqrt{|G|}.
\]
Here \(\xi_L\) is its transported net frequency and the explicit unit scalar \(q_L=\sqrt{|G|}\beta_0^L\) is the phase of this specified **bare affine plane word**, calculated by multiplying its Weyls and one bare metaplectic return, not from the unknown kicked state. In particular it preserves the Weyl commutation phases, repeated calendar reference, and metaplectic convention. This reference fixes the precise one-step cyclic offset of dates in 6abe5f99; the Poisson law is unchanged by that common offset. All distinct good lists have different net charges by the closed-integer argument of 6abe5f99 §3 when \(m>2K(H_K+1)\), \(H_K=\lceil2\log(100(K+1))\rceil\); the asymptotic and literal levels below satisfy this inequality and \(G_*\gg2K(H_K+1)\).

Define, for these good lists,
\[
      \psi_{\xi_L}=q_L\, e^{-\nu m s^2/2}\,(is)^{|L|}\prod_{(j,\mathcal O)\in L} A_\mathcal O,\qquad
                       \psi_\xi=0\text{ otherwise}.                         \tag{2}
\]
For \(|s|<1/N\) it suffices to retain the bare vacuum alone, \(\psi_0=q_\varnothing\). This normalized exceptional definition avoids taking \(\log(1/|s|)\) when the kick is smaller than every dimension power. The squared modulus of (2) is exactly the Poisson probability of its individual good unordered distinct-date catalog, with no extra factorial. These are aggregate net-occupation amplitudes, not unobserved independent physical trajectories. This state need not have product phases: \(q_L\) is essential.

For the literal original \(\tau=10^{-80}\), the normalized complex-state distance in (1), and hence the all-basis total variation distance, are \(<2\cdot10^{-10},\,3\cdot10^{-7},\,5\cdot10^{-4}\), respectively, at \(33,34,35\), at **every** tested clock. Thus in particular the true quantum vector at 35 admits a phase-resolved coherent calendar approximation with typical occupation count above a billion, not merely a comparison of its positive diagonal. No assertion of an infinite fixed-nonzero-\(\tau\) limit or a Sine eigenphase law is made.

## 1. One analytic transfer, exact finite-date calibration of the charge phase

At each unmarked date the left matrix follows the actual kick \(B=e^{isA}\) and the right follows the bare metaplectic. On the weighted integer cover of 88a31de5 put \(F(s)=\widehat{\mathscr L_B}\widehat{\mathcal T}\); at a date marked with a reference Weyl on the right, the exact mixed step is \(\widehat{\mathscr R_{E_{-d}}}\,F(s)\). Opposite-side multiplication commutes before this decomposition. True character rebasing (TRACE690 B4–B6, as in 0e4e8c35 and 88a31de5 with polynomial truncation) identifies the chronological product trace with
\[
                \langle\beta,\beta^L\rangle=\overline{q_L}\,c_{\xi_L}.
                                                                            \tag{3}
\]
The inner product here is linear on the left. Thus (3) recovers the complex charge amplitude, not \(|c_{\xi_L}|\); no free rephasing is possible.

Write \(F_0=P_0+S,\ \|S\|<.841\), supported on the vacuum complement. On \(|s|\le\sigma=1/200\), \(\|F-F_0\|\le e^{3.6\sigma}-1<.019,\ \|F\|_1<1.019(7441)\). On the circle of radius .05 about 1 the bare resolvent norm is \(\le20\) by the direct sum structure and \(\|S\|<.841\), so the Neumann series yields a holomorphic contour projection \(P(s)\) with \(\|P(s)\|<2\). It has rank one by continuous deformation of \(P_0\), and is trace class with \(\|P(s)\|_1=\|P(s)\|<2\). Let \(z(s)\) be its eigenvalue, \(|z-1|<.05\). The remainder of the spectrum is inside \(|\zeta|<.9\): outside the two indicated components the bare resolvent is controlled by \(\max(1/|\zeta-1|,1/(|\zeta|-.841))\) and the same perturbation. On \(|\zeta|=.9\) the perturbed resolvent norm is \(\le25\), since \(.9-.841-.019=.040\). Functional calculus gives, for \(g\ge1\),
\[
 \left\|F^g/z^g-P\right\|_1\le 200000(18/19)^g.                          \tag{4}
\]
For example first bound \(\|F^{g-1}(I-P)\|\le22.5(.9)^{g-1}\) on this circle, then use \(\|F\|_1\) and \(|z|\ge.95\). The same bound in ordinary norm follows immediately. No direction-dependent or dimension-dependent spectral gap is assumed.

For a marked type set \(M_d(s)=\operatorname{Tr}(P(s)\widehat{\mathscr R_{E_{-d}}})\). All \(\|\widehat{\mathscr R_{E_{-d}}}\|<3.1\), hence \(|M_d|<6.2\). Its exact derivative and that of the unmarked eigenvalue are
\[
 M_d(0)=0,\quad M'_d(0)=iA_\mathcal O,\qquad
                    \log z(s)=-\nu s^2/2+O(832000|s|^3).                 \tag{5}
\]
For the last identity, center the bare A and differentiate the right vacuum line as in 88a31de5 with the right field now ZERO. The second coefficient is \(-\mathrm t(A^2)/2-\sum_{\ell\ge1}\mathrm t(A\mathcal T^\ell A)=-\nu/2\), pairing integer labels on the same true raw orbit. The complex log has \(|\log z|\le-\log(.95)<.052\) on the disk, giving the stated Cauchy bound for \(|s|\le\sigma/2\). For the first derivative of the projector, write \(f'=iH A\) for the weighted source column and \(e'w=i\,\mathrm t(A\mathcal T H^{-1}w)\) for the vacuum row (\(H\) is multiplication by the weight on finite labels). The two offdiagonal blocks of \(P'(0)\) are \((I-S)^{-1}f'\) and \(e'(I-S)^{-1}\), by the resolvent identity or by differentiating \(FP=PF,\ P^2=P\). Tracing their product with right multiplication at \(-d\) gives
\[
 i\sum_{\ell\ge0}a_{T^{-\ell}d}
               + i\sum_{\ell\ge1}a_{T^\ell d}=iA_\mathcal O .
\]
The weights cancel at matched labels; the Weyl product phase is one at opposite frequencies. This includes both earlier and later members of a raw orbit, so replacing \(A_\mathcal O\) by just the coefficient at its chosen representative is in general wrong. Cauchy gives \(|M_d-isA_\mathcal O|\le 496000|s|^2\) by \(2(6.2)\sigma^{-2}\), uniformly in \(d,N\).

## 2. Controlled relative error for every good charge, before aggregation

For a good catalog of \(k\ge1\) split its chronological mixed trace (3) into \(k\) right Weyls with intervening free powers of lengths \(g_j\), \(\sum g_j=m,\ \min g_j>G_*\). Factor \(z^m\) and use (4). Since a rank-one idempotent obeys \(PXP=\operatorname{Tr}(PX)P,\ \operatorname{Tr}P=1\), the all-\(P\) term is exactly \(\prod M_d(s)\), including its complex phase. For \(\mathfrak e=200000(18/19)^{G_*}<1\), the difference from this product is bounded in absolute value by \(k\, 12^k\mathfrak e\) by telescoping: put one replaced factor in trace norm, other projections or normalized free segments in norm \(\le3\), and the \(k\) right Weyls in norm \(<3.1\). At \(k=0\), direct comparison \(\operatorname{Tr}F^m/z^m=1+O(200000(18/19)^m)\) follows from the same trace bound.

For \(1/N\le|s|\le\sigma/2\), the first-order product has modulus at least \((|s|/4000)^k\). Thus the *relative* propagation error divided by it is at most \(\mathfrak e K(48000/|s|)^K\), which is at most \(N^{-5}\) for all sufficiently large \(N\) when \(K=O(N)\); for \(k=0\) the separate error is smaller. Indeed \(\log(19/18)>.05\), and \(G_*\ge4000(K+1)\log(2+N)\), enough even if \(|s|=1/N\). Equations (3)–(5) then give on every good charge
\[
 \left|{c_{\xi_L}\over\psi_{\xi_L}}-1\right|
 \le e^{832000m|s|^3+(2\cdot10^9)K|s|}-1
                + e^{832000m|s|^3}N^{-5} =:\delta .                    \tag{6}
\]
Here \((496000)(4000)<2\cdot10^9\), and a complex product of factors \(1+e_i\) differs from 1 by at most \(e^{\sum|e_i|}-1\). Under (1)'s assumption both exponent budgets tend to zero uniformly: \(K=O(1+b+\log N)\) and \(m|s|^3=O(b^{3/2}/\sqrt N)\).

## 3. Full Hilbert-norm assembly, quantifiers and finite numbers

By the Poisson Chernoff/factorial upper (or the elementary consecutive mass ratio), \(\mathbb P(J>K)\le 2(e/6)^{K+1}\) for \(K\ge6\mu\). For \(\le K\) independent uniform dates, the chance of any gap of size at most \(G_*\) (including a repeated date) is at most \(K^2(2G_*+1)/m\) when \(m>G_*\). Use
\[
 p_{\rm bad}=\min(1,\,2(e/6)^{K+1}+K^2(2G_*+1)/m).
\]
Our hypothesis gives \(K^3\log(2+N)/m=o(1)\). Distinct good charges and their exact norm weights imply \(1-p_{\rm bad}\le\|\psi\|^2\le1\); no cardinality multiplier for the exponentially large output is present. For the normalized true state, 6abe5f99 (2) bounds the probability on the complement of the good charge set by \(p_{\rm bad}+d_{\rm TV}\) (bad Poisson catalogs may even hit good charges, which only helps). Hence for unnormalized vectors,
\[
 \|c-\psi\|_2\le \delta+
       \sqrt{(1+\epsilon_m)(p_{\rm bad}+d_{\rm TV})},\qquad
             |\|c\|^2-1|\le\epsilon_m .
\]
Normalizing costs at most \(\epsilon_m+p_{\rm bad}\) additionally for small errors, since the norm changes by at most the corresponding squared-norm deficit. Alternatively, \(\|c/\|c\|-\psi/\|\psi\|\|\le2\|c-\psi\|/\|c\|\). For the small-\(|s|\) vacuum-only case, (3)–(5) at \(L=\varnothing\) give \(c_0/q_\varnothing=1+o(1)\) since \(ms^2=O(N^{-1})\); using the true total norm yields (1). Finally for any orthonormal basis the total variation between squared moduli of normalized vectors is at most their Hilbert distance by Cauchy–Schwarz applied to \((|u_i|-|v_i|)(|u_i|+|v_i|)\). This proves the claimed all-basis transfer without attributing physical meaning to an exponentially amplified scalar.

For the stated literal values use the exact upper budgets \(m\le7N/4,\ \mu\le (7/4)\nu N^3 10^{-160},\ |s|=N10^{-80}\), the actual charge TV bounds \(3\cdot10^{-21},6\cdot10^{-15},1.5\cdot10^{-8}\) from 6abe5f99, and \(\log(2+N)\le160\) at these levels. For \(33\le n\le35\) one may overbound \(K\) using that 160 in positive error terms and use \(K\ge\log(2+N)>120\) or \(K\ge6\mu\) in the tail. The elementary inequalities \(e^y-1\le y/(1-y)\) and \((e/6)^{K+1}\le(46/100)^{K+1}\), together with (6) and the normalization change, give the declared three outward bounds. No diagonalization or comparison of arbitrary matrices is used to infer those literal assertions.

**Direct sources.** c55e864c full affine word and its scalar, TRACE690 true return-fibre rebase, 0e4e8c35 multiple original chronology, TRACE980 raw coefficient census, 88a31de5 escape trace ideal and analytic vacuum line, 358497db cyclic quadratic coefficient, 6abe5f99 true charge TV plus unique separated catalogs. New items are the fixed complex reference-word phase, its two-sided spectral projection derivative, the uniform product approximation and the norm-level coherent quantum state. No new external scientific contract.
