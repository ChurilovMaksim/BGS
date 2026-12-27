# Explicit long-orbit four-leg coercivity for the physical two-copy return, n=34–36

**Reconstruction of a finite packet, 27 December 2026.** This is an independently derived argument, not an assertion that the unavailable original calculation used it. The finite-group and four-leg parts below are independent of the earlier neutral graph decision. The analytic implication uses the explicit full-cover small-residual Schur estimates stated in §1 (companions F6, F7). This does **not** close the literal growing-kick asymptotic or the pinned zero-characteristic problem.

## 1. Precise objective and Schur interface

Put \(p=41,N=p^n,\beta=N10^{-80}\), \(T=\left(\begin{smallmatrix}3&2\\4&3\end{smallmatrix}\right)\), \(D=\mathscr R(M_N)\), where \(\mathscr R(U)X=U^{\otimes2}X(U^{\otimes2})^*\) acts on normalized-HS \(\mathcal K=\mathrm{End}((\mathbb C^N)^{\otimes2})\). The actual balanced common-cover transfer, removed Haar constant summand, weighted base space, and exact deckwise partial trace are those in F6 §§1–3,5. Write \(w=(7,0)\), \(J_v=W_v\otimes I+I\otimes W_v\), \({\cal C}_v X=[J_v,X]\). Let \(I(g)=\sum_{b\ {\rm singleton}} |a_b|^2\|{\cal C}_bg\|_2^2\) be the actual singleton-orbit score on the base-constant fibre (TRACE525/527); \(a_b\) denotes the **native** Fourier coefficient. We use \(\delta=\|Dg-\zeta g\|_2\), \(|\zeta|=1\).

The sharpened explicit Schur estimate used for this finite result is: if a unit vector in the complement of the reducing constant-Haar subspace has residual at most \(\epsilon=10^{-6}c\beta^2\) for \(z-\mathscr L_\beta\), with \(|z|\ge1-c\beta^2\), then there is a unit \(g\in\mathcal K\) orthogonal to \(I,\mathrm{Swap}\), with the following simultaneous bounds:
\[
\begin{array}{c|c|c|c|c}
 n&c& I(g)\le &\delta/\beta^2\le & L\\\hline
 34& .046& .092001&.901&3\cdot10^{44}\\
 35,36& .001& .002001&.133&10^{43}.
\end{array}\tag{1}
\]
The bounds concern an approximate mode, not only an eigenvector; \(D\) is the bare unitary conjugation on the full base-constant fibre. They follow directly from the companion **F7_haar2_finite_schur_budget.md**, (D) and (E): \(\delta<4.2\beta^2\sqrt c\) and \(I(g)\le2.00002c\). Only lag 1 survives in the relative Taylor Schur expansion, with paired coefficients of modulus \(1/400\); \(g\) is the transported normalized constant projection of the putative residual vector. The dimension, deck and total are unrestricted. No numerical claim follows merely from the non-explicit-log F6 bound alone.

We show that no g satisfying each row exists. The sole physical observation used besides (1) is the dominant seed. TRACE1066's coefficient numerator at \((b,0)\), denominator 4000, is \(2000\,1_{|b|=7}+100R_b-400\,1_{b=0}+5i(R_{b+1}-R_{b-1})\), with \(R_{\pm7}=-2,R_{\pm6}=R_{\pm8}=-1\). Thus \(a_{\pm w}=9/20\); these are actual singleton *integer T-orbits* (the only non-singletons are the four \((\pm1,\pm1)\)). The two commutator norms are equal since \({\cal C}_{-w}={\cal C}_w^*\) and \({\cal C}_w\) is normal: \(J_w\) is normal, and simultaneous left/right actions of its diagonalization diagonalize the derivation. Consequently
\[
 \|{\cal C}_w g\|\le\sqrt{I(g)/.405},\qquad
 {1\over L}\sum_{j=0}^{L-1}\|{\cal C}_{T^j w}g\|^2
       \le(\sqrt{I(g)/.405}+4L\delta)^2 .\tag{2}
\]
Indeed \(D^j{\cal C}_wD^{-j}={\cal C}_{T^j w}\) for the ordinary unreduced Weyls; any modular-half representative rephases an entire derivation, so not its norm. Unitary telescoping gives \(\|D^{-j}g-\zeta^{-j}g\|\le j\delta\), and \(\|{\cal C}_w\|\le4\).

## 2. Split orbit, complete characters, incomplete window

Put \(H_s=5p^{s-1}\). The root \(\sqrt2=17\bmod41\) lifts to 58 modulo \(41^2\), and then uniquely by changing each next digit since \(2\sqrt2\) is a unit. Thus \(\mu=3+2\sqrt2\) reduces to 37 modulo p, of exact order 5, with \(119^5\equiv83=1+2p\bmod p^2\); binomial expansion of \((1+a p^k)^p\) shows order exactly \(H_s\) modulo \(p^s\) (TRACE1449). Let \(G_s=\langle\mu\bmod p^s\rangle\); its reduction to \(G_1\) has all principal units in its kernel. The split basis \((1,\sqrt2),(1,-\sqrt2)\) is invertible, and both coordinates of \(w\) are the unit \(7/2\). Hence \(T^jw\) has split coordinates proportional to \((\mu^j,\mu^{-j})\). For any label \(a\in(\mathbb Z/N)^2\) of additive conductor \(p^s\), the conjugation phase \(e_N([T^j w,a])\) is \(e_{p^s}(Au+B/u)\), \(u=\mu^j\bmod p^s\), with at least one of A,B a unit. Here \(e_q(x)=\exp(2\pi i x/q)\), \([\ ,\,]\) is the ordinary alternating form. A common sign change is immaterial.

Define \(h(a)=L^{-1}\sum_{j<L}\Re e_N([T^jw,a])\). Then \(h(0)=1\) and
\[
 h(a)\le .838\quad(1\le s\le3),\qquad
 |h(a)|\le b={2\over205}+{3p^{2\lceil n/3\rceil}(2+\log H_n)\over L}
 \quad(s\ge4).\tag{3}
\]

**Plain complete sum.** For \(s\ge2\) take \(t=\lceil s/2\rceil\) and sum over cosets \(u(1+p^t k)\). Summing k by ordinary orthogonality leaves only units satisfying \(Au^2=B\bmod p^{\lfloor s/2\rfloor}\). If just one coefficient is a unit there are none; if both are units, there are at most two residue roots, because p is odd and the unit square roots lift uniquely. Thus the absolute complete mean is \(\le2/H_{\lfloor s/2\rfloor}\): at most .4 at s=2,3 and \(\le2/205\) at s≥4. At s=1, enumerate the 1680 nonzero pairs \((A,B)\bmod41\), \(G_1=\{1,37,16,18,10\}\). For a rigorous upper cosine replace \(\cos x\) for \(0\le x\le\pi\) by its upper alternating Taylor polynomial through degree 8; in its negative terms use \(\pi_-=314159/100000\) and in its positive terms use \(\pi_+=314160/100000\), with \(x=2\pi\min(r,41-r)/41\). The rational maximum of these upper five-term means equals
\[
 {4703760435850686122199819569372472277018686647\over
  5614400551725703125000000000000000000000000000}<.837803 .
\]
The remainder of the Taylor series is negative from degree 10 onwards by alternating-decreasing terms there; the rational pi bracket also follows from the elementary alternating Machin arctangent series as replayed. Full periods plus the last partial period change a real mean by at most \(2H_s/L\), easily absorbed in .838 for \(s\le3\).

**All character twists.** For \(s\ge4\), every group character \(\chi:G_s\to S^1\) satisfies
\[
 \left|\sum_{u\in G_s}\chi(u)e_{p^s}(Au+B/u)\right|
 \le3p^{2r},\qquad r=\lceil s/3\rceil .\tag{4}
\]
To prove it set \(\ell=s-2r\) (\(0\le\ell\le r\)) and split into cosets of principal units \(1+p^r t\), \(t\bmod p^{s-r}\). Because \(3r\ge s\) and 2 is a unit, \(p^rt\mapsto p^rt-p^{2r}t^2/2\bmod p^s\) is the logarithm isomorphism of this group onto the additive ideal (direct expansion; inverse \(y\mapsto y+y^2/2\)). Hence the restriction of \(\chi\) equals \(e_{p^s}(c(p^rt-p^{2r}t^2/2))\) for a single integer c independent of the coset representative u. Removing the constant phase, the inner sum is
\[
 \sum_{t\bmod p^{s-r}}e_{p^{s-r}}(Ct+p^r Ft^2),\quad
 C=Au-B/u+c,\quad F=B/u-c/2 .
\]
Let \(P(u)=u C=Au^2+cu-B\), so \(P'(u)=2(C+F)\). If \(v=\operatorname{ord}_p F<\ell\), linear congruence orthogonality requires \(p^{r+v}\mid C\); otherwise the inner sum is zero. When it holds, the quadratic Gauss sum has absolute value \(p^{(s+v)/2}\): divide the coefficients by \(p^{r+v}\), complete a square, and square its modulus, using that \((x-y,x+y)\) is an invertible linear change modulo each odd prime power. At these surviving classes \(\operatorname{ord}_pP'=v<r\).
If A is a unit, \(P'(u)^2-(c^2+4AB)=4AP(u)\) forces the discriminant valuation to be exactly \(2v\), since \(2v<r+v\). In particular only **one** v can occur. The square congruence mod \(p^{r+v}\) has at most \(2p^v\) solutions (divide by \(p^{2v}\) and lift the unit square roots); the map \(u\mapsto2Au+c\) is bijective. Each surviving class u mod \(p^r\) contributes \(p^v\) distinct such lifts, since \(p^{r+v}\mid P(u)\), \(p^v\mid P'(u)\) and \(2r\ge r+v\). Hence there are at most two cosets, together contributing at most \(2p^{2r}\). If A is nonunit, B is unit, and \(P(u)=0\bmod p\) forces c to be a unit; thus \(P'\) is a unit and only \(v=0\) occurs. The linear residue root lifts uniquely, giving at most one class, which is an even better bound.

When \(\operatorname{ord}_p F\ge\ell\), the inner sum is zero unless \(p^{s-r}\mid C\), then at most \(p^{s-r}\). If \(\ell>0\), \(P'(u)=0\bmod p^\ell\) selects at most \(p^{r-\ell}\) classes modulo \(p^r\) for A unit; for A nonunit and B unit the preceding simple-root argument forbids such u. For \(\ell=0\) the trivial \(p^r\) bound suffices. Thus the degenerate branch contributes at most \(p^{s-r+r-\ell}=p^{2r}\). This proves (4).

Split \(0\le j<L\) into full \(H_s\)-periods and a final interval. By finite Fourier expansion on the cyclic j-group, that interval has absolute contribution at most \((2+\log H_s)\) times the largest complete twisted sum: at Fourier frequency \(1\le k\le H_s/2\) the geometric sum divided by \(H_s\) is bounded by \(1/(2k)\), and \(k=0\) contributes at most one. Bound the full periods by their plain mean and use (4) increasing the numerator to its n value. This proves (3). In particular there is no square-root estimate being assumed for imprimitive or coalescent stationary phases.

## 3. Restricted additive energy and the same-side Weyl average

All three windows satisfy \(L<H_n\). The points \(\Gamma=\{(u,u^{-1}):u=\mu^j,\ 0\le j<L\}\bmod N\) are distinct. Their ordered additive energy (equality of two ordered differences) obeys
\[
 E^+(\Gamma)\le 2L^2+{p\over5N}(1+16n)L^3 .\tag{5}
\]
Indeed for two parameters s,t with s≠t (used just in this paragraph as *units*, not the conductor), write \(d=s-t\). Any matching ordered parameters x,y satisfy \(x-y=d\) and \(d(xy-st)=0\bmod N\) by the reciprocal equality. Therefore \(d(x-s)(x+t)=0\bmod N\). The residues \(x,t\bmod41\) lie in a subgroup of odd order 5, so \(x+t\) is a unit. With \(v=\operatorname{ord}_p(d)<n\), the only possible first parameters x obey \(x=s\bmod p^{n-v}\). The exponent period modulo this modulus is \(H_{n-v}\); at most \(1+L/H_{n-v}=1+(p/5)Lp^v/N\) originals x are possible and each determines the companion y uniquely, whether or not y belongs to the arc. Zero differences contribute \(L^2\). For unequal exponents \(i,j\), expand \(p^{v}=1+\sum_{a=1}^{v}(p-1)p^{a-1}\). The number with \(p^a\mid\mu^i-\mu^j\) is at most \(2L^2/H_a\) (sum over the nonzero multiples of \(H_a\) which are possible gaps). Summing the layers gives \(\sum_{i\ne j}p^v\le(1+16n)L^2\), which yields (5).

For any N-dimensional Weyl representation and any unit scalar phases \(\eta_j\), the normalized Weyl sum \(V=L^{-1}\sum_{j<L}\eta_j W_{S T^j w}\) has
\[
 \|V\|\le b_{\mathrm{mix}}=
  \left[{N\over L^4}\left(2L^2+{p\over5N}(1+16n)L^3\right)\right]^{1/4}
 \tag{6}
\]
whenever S is an invertible additive coordinate change. Indeed \(\|V\|^4\le\mathrm{Tr}((V^*V)^2)\). Products with nonzero total Weyl label have zero trace; the other products have trace modulus N. Additive energy is preserved by S and the invertible diagonal change carrying the native orbit onto \(\Gamma\). This estimate applies to \(L^{-1}\sum W_{T^jw}^*\otimes W_{T^jw}\) without a wasteful dimension \(N^2\): in a position basis its invariant subspaces are indexed by \(x+y\bmod N\). On each, with \(z=(y-x)/2\), for \(v=(a,b)\) the relative position translates by a and the modulation has frequency \(2b\), up to a scalar of modulus one (or simultaneous sign by convention). The coordinate map \((a,b)\mapsto(a,2b)\) is invertible. This proves (6) on each block and hence on the direct sum. The corresponding right-multiplication average has the same bound.

## 4. The two opposite-pair charts on four legs

For arbitrary normalized \(g\perp I,\mathrm{Swap}\), set \(\mathcal E_L(g)=L^{-1}\sum_{j<L}\|{\cal C}_{T^jw}g\|_2^2\). In left/right multiplication notation put
\(U_1=L_{W_v\otimes I}, U_2=L_{I\otimes W_v}, U_3=R_{W_v\otimes I}, U_4=R_{I\otimes W_v}\). They are all unitary for HS, and \({\cal C}_v=U_1+U_2-U_3-U_4\). Its squared norm has diagonal contribution 4. The two same-side terms \(2\Re U_1^*U_2,2\Re U_3^*U_4\) have combined lower bound \(-4b_{\mathrm{mix}}\) after averaging, by (6).

Opposite pairs \((1,3),(2,4)\) are pure Weyl conjugations on the individual slots. Their averaged real parts sum to the potential \(h(a)+h(d-a)\) on standard HS basis
\[
 {\cal B}_d=\{W_a\otimes W_{d-a}:a\in(\mathbb Z/N)^2\}.
\]
Opposite pairs \((1,4),(2,3)\) give the same diagonal potential in the crossed basis \({\cal B}'_d={\cal B}_d\,\mathrm{Swap}\), because multiplication through Swap exchanges the two right Weyls. Pure conjugation phases do not depend on the modular-half choice. These are orthonormal bases for the same total label space d, and their mutual overlaps all have modulus \(1/N\): \(\mathrm{Tr}[(A\otimes B)\mathrm{Swap}]=\mathrm{Tr}(AB)\) gives zero between different totals, and absolute normalized trace \(1/N\) at equal totals. (Normalizing is by \(N^2\) here.)

Put \(K=V[p^3]=\{a:p^3a=0\}\), \(|K|=p^6\), and \(E_d=K\cup(d-K)\). Off \(E_d\) each chart potential is at most \(2b\). On \(E_d\) at nonzero d at most one of a and d−a is 0, and all nonzero labels have \(h\le .838\) (our high b is smaller). Thus the chart potential there is at most \(B=1+.838\). At d=0 the same bound applies to each chart **in expectation for our g**: the a=0 vector is respectively \(I\) or Swap, with coefficient zero by hypothesis, and on the rest \(h(a)+h(-a)\le2(.838)\). Let P,Q be the two chart projections onto \(E_d\). The overlap bound gives \(\|PQ\|\le |E_d|/N\le2p^6/N\) by the Hilbert–Schmidt norm of the restricted overlap matrix. Since \(\|P+Q\|\le1+\|PQ\|\) (take the norm of the two-projection row stacking map and square), the sum of the two averaged opposite-pair potentials in the d component is at most
\[
 4b+(B-2b)(1+2p^6/N)\le B+2b+10^{-6}.
\]
This handles every d and hence arbitrary vectors, without asking g to lie in the neutral subspace or to be invariant in one single sector. Restoring the minus sign and factor 2 gives the **unconditional observation inequality**
\[
 \boxed{\quad\mathcal E_L(g)\ge
  4-2(1+.838+2b+10^{-6})-4b_{\mathrm{mix}}
  \quad(g\perp I,\mathrm{Swap},\ \|g\|_2=1).\quad}\tag{7}
\]
The Haar orthogonality and two crossed charts are essential; the unprojected Haar vectors themselves are counterexamples to any positive lower bound. On a singleton arc one cannot deduce (7) by replacing its arithmetic bounds by the full-period bounds.

## 5. Exact numerical margins

The replay uses integers and rational arithmetic rather than trusting numerical transcendental functions. For \(n\le36\), \(\log H_n<135\) follows from \(e>8/3\), \((8/3)^{135}>H_{36}\). Thus one may replace \(2+\log H_n\) by 137 in (3). At n34 this gives \(b<.01046\), and at n35–36 \(b<.03069\). Equation (6) gives \(b_{\mathrm{mix}}<2\cdot10^{-7}\) in all cases. With these conservative bounds the lower bound (7) is strictly \(>.28\) at n34 and \(>.20\) at n35,36. The plausible near-modes (1) yield from (2) strictly \(<.228,.006,.020\), respectively. For scale, \(L\beta^2=1.400953\cdot10^{-6},7.850006\cdot10^{-5},.13195860\) to displayed rounding. The comparisons are strict with room for independently checking the small Schur remainders. There is no vector g satisfying a row of (1). In particular the entire weighted-space residual is larger than \(\epsilon\) outside radius \(1-c\beta^2\).

## 6. Consequence and limits

By the trace-class partial-trace identity and the Cauchy resolvent bound in F6, at each actual compatible deck h, for \(m\ge5N/4\) an explicit error upper bound (for \(\epsilon=10^{-6}c\beta^2\)) is
\[
 \left\|\,\mathfrak M^{(2)}_{h,m}-\Pi_{\mathrm{Haar}}\right\|_1
 \le (3.4\cdot10^9/c)N^4\beta^{-2}\exp(-c\beta^2(m-1)).\tag{8}
\]
The coefficient is the elementary bound from one weighted trace-class factor \(<3400 N^4\), a resolvent inverse at most \(10^6/(c\beta^2)\), and the ratio \((1-c\beta^2)^{m-1}\le e^{-c\beta^2(m-1)}\); the sharp factor is unnecessary. The implicit observation arc L is not an extra restriction on m. The base fibre average is of the actual same word in the same return chart, not two independent draws or a deck average. With \(\beta=N10^{-80}\), base-10 logarithms of the RHS at the lower clock bound are below \(-516,-10^6,-8\cdot10^{10}\), respectively; the replay certifies the uniform weaker \(<10^{-500}\) with rational bounds. This includes \(|\mathbb E|\mathrm{Tr}\,U|^4-2|<10^{-500}\), but it does not identify a fixed characteristic, any sixth moment, or a full measure in total variation. None of the large dimensions was numerically diagonalized.

**Dependency / novelty.** TRACE1066, TRACE1449 and the F6 referenced native chart, FGR/partial-trace identities have the scopes stated. Here the effective finite proof uses the dominant actual singleton, a long-order sampled twisted-sum estimate with degenerate stationary points controlled, a partial-orbit restricted additive-energy estimate, and two mutually unbiased four-leg pairing charts. The literal finite result is not obtained by evaluating the earlier polylog theorem at any of the three n. This draft separately derives these estimates; it is not evidence that an earlier unpublished implementation used this argument. Exact replay validates fixed arithmetic gates, not the functional-analytic and stationary arguments in a proof assistant; independent review and correctly scoped Lean status are required before promotion.
