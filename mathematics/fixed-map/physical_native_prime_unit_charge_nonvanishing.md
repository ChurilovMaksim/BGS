# Prime-dimensional arithmetic obstruction to exact cancellation of the native unit-charge sum

**BGS-TRACE-461 (scoped).**

Fix the original [native map](fixed_map_path_model.md) in dimension an odd prime \(p\), in its prescribed coordinate basis. Write \(U(\alpha)=e^{i\alpha A_p}M_p\), where the **physical** parameter is \(\alpha=p10^{-80}\). Use rooted cyclic words of length \(m\) and the true products \(a_U(x)=\prod_{i\bmod m} U_{x_i,x_{i+1}}\). For a collection \(\mathcal D\) of ordered pairs of such words define
\[
 S_{\mathcal D}(\alpha)=p^m\sum_{(x,y)\in\mathcal D}a_{U(\alpha)}(x)\overline{a_{U(\alpha)}(y)}.
\]
Dividing by \(p^m\) gives precisely this **coherent subtotal in the original** \(|\operatorname{Tr}U^m|^2\), not its squared Fourier power. No phase average, graph replacement or coupling limit is used.

**Maximal discrepancy.** Both words visit \(m\) different sites, and the two used-site sets are disjoint. If \(2\le m<p/2\), put \(H_m=\sum_{j=1}^m1/j\in\mathbb F_p\). Then
\[
             H_m\ne1\quad\Longrightarrow\quad S_{\max}(p10^{-80})\ne0.                 \tag{1}
\]
In each interval of \(L\) admissible clocks, at most \(O(L^{2/3})\) are not certified. In particular at the Heisenberg scale \(ap\le m\le bp\), \(0<a<b<1/2\), the actual maximal sector is provably nonzero at all but \(O_{a,b}(p^{2/3})\) clocks as the primes grow. No adjacent clocks both fail this test. If \(m>p/2\), the maximal sector is empty. The certificate is sufficient, not necessary. It proves exact **nonannihilation**, not a lower bound uniform in dimension at the physical kick; values tending to zero, or of any magnitude relative to the ramp, remain compatible. Cancellation between different sectors remains open.

**All-unit slices with common visits permitted.** Given \(h\ge1\), let \(\mathcal D_{m,h}\) consist of **all** pairs for which the charge \(n(x)-n(y)\) has exactly \(h\) entries \(+1\), \(h\) entries \(-1\), and zeros elsewhere. Arbitrary common visits and repetitions, even at charged sites, are included. Put \(r=m-h\ge0\), and assume \(2h<p,\ m<p\). For \(J(t)=\sum_{n\ge0}t^n/(n!)^2\), let \(P_r(X)=[t^r](J'(t)/J(t))^X\), using the binomial expansion around constant term one. If
\[
                  (H_h-1) P_r(2h)\ne0\quad\text{in }\mathbb F_p,                         \tag{2}
\]
then \(S_{\mathcal D_{m,h}}(p10^{-80})\ne0\). Here \(P_0=1\); for \(r\ge1\) the polynomial has degree \(r\) in \(X\), leading coefficient \((-1/2)^r/r!\), with valid reduction since \(r+1\le m<p\). Thus for **each** admissible defect \(r\), in any eligible interval of \(L\) charges \(h\), at most \(O(L^{2/3})+r\) are not certified. This applies also to \(r=o(L)\) depending on the prime: it is not restricted to fixed defects. This sign-neutral statement does not assert a similar density across arbitrary pairs of changing \((m,h)\).

## Exact translation orbit filter

Use the native bare kernel \(p^{-1/2}\zeta^{-\bar8(3x^2-2xy+3y^2)}\), \(\zeta=e^{2\pi i/p}\), and let \(Q(x)\) be the sum of its edge exponents. A simultaneous spatial translation of a word by \(u\) sends \(Q(x)\) to \(Q(x)-u\sum_i x_i-mu^2/2\). For a pair its net exponent therefore changes by \(-u\Delta\) with \(\Delta=\sum_i x_i-\sum_i y_i\). If \(\mathcal D\) is invariant under simultaneous translations, the translation action is free on rooted pairs of nonempty words. Orbit summation gives the **exact** identity
\[
 S_{\mathcal D}(0)/p=\sum_{[(x,y)]\in\mathcal D_0/\mathbb F_p}\zeta^{Q(x)-Q(y)},\qquad
 \mathcal D_0=\{(x,y)\in\mathcal D:\Delta=0\}.
\]
Consequently \(S_{\mathcal D}(0)/p\in\mathbb Z[\zeta]\) reduces modulo \((1-\zeta)\) to \(\#\mathcal D_0/p\in\mathbb F_p\). This prime ideal has quotient \(\mathbb F_p\) by \(\Phi_p(1)=p\). This reduction counts **ordered, rooted pairs**, not unlabeled amplitudes. For \(h=1\) and only one positive/negative unit, \(\Delta\) is the difference of two distinct sites: the entire bare subtotal is exactly zero for any repetitions. This vanishing does **not** transfer to nonzero coupling.

## Residue for a distinct set of positive and negative charges

Let \(C_{p,h}\) count ordered \(2h\)-tuples of distinct residues with equal sums in the first and last \(h\) slots. Root-of-unity filtering gives
\[
 C_{p,h}=\frac{T_0+(p-1)T_1}{p},\qquad T_0=(p)_{2h},\qquad
 T_1=(-1)^h h!\,p\prod_{j=h+1}^{2h-1}(p-j),                                         \tag{3}
\]
where \((p)_k\) is falling. Indeed the count with a nontrivial additive character is independent of that character by joint rescaling; it is \((h!)^2[u^hv^h]\prod_{j\bmod p}(1+u\zeta^j+v\zeta^{-j})\). Through total degree \(2h<p\), the logarithm of this product is \(-p\sum_{a\ge1}\binom{2a}a(uv)^a/(2a)\): all other monomials have nonzero residue difference and vanish in the sum of logarithms. Exponentiating gives \(((1+\sqrt{1-4uv})/2)^p\) through this degree, by formal differentiation and the constant term. To read the coefficient put \(s=uv\), \(w=(1-\sqrt{1-4s})/2=s/(1-w)\); Lagrange inversion yields \([s^h](1-w)^p=-(p/h)[v^{h-1}](1-v)^{p-h-1}=(-1)^h(p/h)\binom{p-h-1}{h-1}\), exactly (3).

Let \(K=(2h-1)!\). Expanded in \(\mathbb Z_{(p)}\),
\[
 T_0/p\equiv -K(1-pH_{2h-1}),\qquad T_1/p\equiv-K[1-p(H_{2h-1}-H_h)]\pmod {p^2}.
\]
Since \(C_{p,h}\) is divisible by \(p\) by free translation,
\[
                C_{p,h}/p\equiv (2h-1)!(H_h-1)\pmod p.                                \tag{4}
\]
For disjoint simple words \(h=m\) there are no other choices: \(C_{p,m}=\#\mathcal D_0\). This proves the claimed bare nonzero residue in (1). At a fixed exact equality pattern on \(t<p\) blocks with exactly \(2h\) unit-charged blocks and \(s=t-2h\) neutral blocks, one can assign the latter in \((p-2h)_s\) ways after choosing the charged labels. Its residue is therefore \((-1)^s(t-1)!(H_h-1)\), **independent of how the time slots are arranged**. In particular the sector of two *simple* words sharing exactly \(s\) sites has this residue multiplied by \(\binom ms^2s!\), with \(h=m-s\), \(t=2m-s\). No such simplicity assumption is needed for (2).

## Repeated-occupation coefficient and nonvanishing at the genuine kick

For fixed disjoint sets of \(h\) positive and \(h\) negative charges, the number of ordered word pairs realizing that charge is independent of the labels and equals
\[
 D_{p,m,h}=(m!)^2[t^{m-h}](J'(t))^{2h}J(t)^{p-2h}.
\]
At a neutral site use equal visits \((a,a)\) of weight \((a!)^{-2}\); at a charged site use \((a+1,a)\) or its reverse, of weight \(((a+1)!a!)^{-1}\), the coefficient of \(J'\). The two multinomial numerators are \((m!)^2\). These factorials also account exactly for repeated words and distinguished time origins. The number of balanced-charge choices is \(C_{p,h}/(h!)^2\). Since \(J(t)^p=1\pmod{p,t^{r+1}}\) with coefficients truncated at degree \(r\), the reduction of \(S_{\mathcal D_{m,h}}(0)/p\) is precisely
\[
      \frac{(2h-1)!}{(h!)^2}(H_h-1)(m!)^2 P_r(2h).                                    \tag{5}
\]
All required coefficients of \(J'\) use only factorials \(\le(r+1)!\). Because \(J'/J=1-t/2+O(t^2)\), the binomial expansion proves the leading term of \(P_r\) stated above. For fixed positive integral \(X\) its signed coefficient \((-1)^rP_r(X)\) is strictly positive in \(\mathbb Q\): setting \(J'/J=\sum(-1)^n b_nt^n\), the equation \(tJ''+J'=J\) gives \(b_0=1\) and \((n+1)b_n=\sum_{i+j=n-1}b_i b_j\). This rational sign does not assert the sign of the physical subtotal.

For **any fixed pair collection** the finite spectral-projector expansion of the Hermitian, algebraic-entry matrix \(A_p\) gives \(S_{\mathcal D}(\alpha)=\sum_{\gamma}a_\gamma e^{i\alpha\gamma}\) for real \(\alpha\), with algebraic coefficients and *distinct real algebraic* frequencies after grouping. Indeed the projector at an eigenvalue is a polynomial in \(A_p\) with algebraic coefficients even in case of multiplicity, and conjugation reverses the exponential sign. If \(S_{\mathcal D}(0)\ne0\), at least one \(a_\gamma\ne0\); for any real nonzero algebraic \(\alpha\), the registered [FM-008 Lindemann–Weierstrass transfer](frozen_algebraic_spectral_simplicity.md#4-fixed-algebraic-times-and-spectral-consequences) ([primary proof, Theorem 3.2](https://arxiv.org/pdf/2306.14352); [formal theorem statement](https://leanprover-community.github.io/mathlib4_docs/Mathlib/NumberTheory/Transcendental/Lindemann/Basic.html)) gives \(S_{\mathcal D}(\alpha)\ne0\). No eigenvalue simplicity or linear independence of generators is assumed. The literal \(p10^{-80}\) qualifies for every prime, including the scalar-generator exception \(p=7\). The argument is one-way concerning the bare value and provides **no quantitative physical magnitude**.

For clarity the density estimate is elementary. If both \(h,h+d\) are exceptional harmonic indices, then \(\sum_{j=1}^d(h+j)^{-1}=0\), or \(G'_d(h)=0\) for \(G_d(X)=\prod_{j=1}^d(X+j)\). For \(1\le d<p\) this is a nonzero polynomial of degree \(d-1\), and all denominators here are units. In an interval of \(L\) clocks the ordered consecutive gaps of exceptional indices sum to at most \(L-1\). There are at most \(d-1\) of each gap \(d\); hence the number of exceptions is at most \(1+(R-1)(R-2)/2+(L-1)/R\) for \(2\le R<p\). Take \(R\asymp L^{1/3}\), adjusting a fixed constant for small intervals. The polynomial \(P_r(2h)\) adds at most \(r\) roots. This argument concerns only **admissible** interval clocks; for the maximal slice \(h=m\) it does not extend past half filling.

## Arbitrary fixed charge pattern: two-block zero-sum geometry

For any given equality pattern having \(t\ge2\) distinct blocks with integer net charges \(e_1,\ldots,e_t\) of total zero, let \(C(e)\) count injective assignments of residues \(z_i\) to blocks with \(\sum e_i z_i=0\). For each coarsening \(\pi\) the unrestricted common-label assignments number \(p^{|\pi|}\) when all coarsened block charges are zero mod \(p\), and \(p^{|\pi|-1}\) otherwise. Inclusion–exclusion on set partitions uses \(\mu(\pi)=\prod_{B\in\pi}(-1)^{|B|-1}(|B|-1)!\) (the cyclic permutation count, equivalently the Stirling inversion). Divide by the translation factor \(p\) and reduce modulo \(p\). Only the unique one-block term and nonbalanced two-block terms survive. Thus
\[
 \frac{C(e)}p\equiv(-1)^{t-1}(t-1)!+(-1)^{t-2}
 \sum_{\substack{B\mid B^c\text{ unordered, nonempty}\\\sum_{i\in B}e_i\ne0\bmod p}}
                (|B|-1)!(t-|B|-1)!\pmod p.                                               \tag{6}
\]
A nonzero value certifies this exact original path subtotal is nonzero at every algebraic nonzero kick. For a minimal zero-sum collection (no nontrivial zero subcollection mod \(p\)), and \(t\le p\), (6) becomes \((-1)^{t-1}(t-1)!(1-H_{t-1})\), using \(\frac12\sum_{j=1}^{t-1}\binom tj(j-1)!(t-j-1)!=(t-1)!H_{t-1}\). Spatial translations here apply to the bare test, not to the kicked map. The argument does not assert exact cancellation when the residue vanishes.

## Additional bare magnitude information only

For the all-unit and maximal sectors (not necessarily an individual pattern lacking sign-exchange symmetry), multiplication of all labels by \(u\ne0\) multiplies the action difference by \(u^2\); swapping words reverses its sign. Let \(n_0,n_R,n_D\) denote the orbit counts per individual exponent \(0\), nonzero quadratic residue, and nonresidue on the balanced translation quotient. When \(p\equiv3\pmod4\), the swap identifies the latter two, so \(S(0)/p=n_0-n_R\in\mathbb Z\); (4)/(5), when nonzero, imply the unscaled bare subtotal is at least \(p^{1-m}\) in modulus. When \(p\equiv1\pmod4\), \(S(0)/p=n_0-(n_R+n_D)/2+(n_R-n_D)\sqrt p/2\). A nonzero algebraic integer here has nonzero integral norm, and its conjugate is bounded by the total orbit count \(C_0=\#\mathcal D_0/p\). Thus the bare subtotal is at least \(p^{1-m}/C_0\) in modulus when certified. Neither bound transfers through Lindemann–Weierstrass. For contrast, for any *specified* square-free site set \(A\) at \(m<p\), \(p^{m/2}T_A(0)\equiv m!\pmod{1-\zeta}\) as it counts bijections of labeled time slots to \(A\). Each individual maximal \(F_m(e)=T_{e_+}\overline{T_{e_-}}\) is thus nonzero at algebraic nonzero kick: (1) controls the much less immediate sum of these complex coefficients.
