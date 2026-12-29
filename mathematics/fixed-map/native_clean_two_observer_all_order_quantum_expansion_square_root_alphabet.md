# The clean two-observer quantum gap at all fixed tensor orders: no adjacent branch above a square-root alphabet threshold

**Theorem.** For the literal native one-body map \(U_N=e^{iN\tau A_N}M_N\), \(\tau=10^{-80}\), odd \(N\), let \(Z=T_N(0,1)\). Take only the **original two chronological tests**
\[
 h=N/K,\quad D=Z^h,\quad E=(U_N Z^{b_0})^*D(U_N Z^{b_0})
\]
with \(K\mid N\) odd and \(b_0\) any integer. For nonnegative \(p,q\) with \(p+q\ge1\) held fixed write \(R(V)=V^{\otimes p}\otimes\bar V^{\otimes q}\). For arbitrary independent residues \(c_0,c_1\bmod K\), let \(P_D,P_E\) be the character-weighted orthogonal cyclic projections in \(R\). There exist constants \(C_{p,q}<\infty,\ c_{p,q}>0,\ N_0(p,q)\) such that whenever \(N\ge N_0\) and \(K\ge C_{p,q}\sqrt N\),
\[
 \left\|\frac{P_D+P_E}{2}\right\|\le1-c_{p,q}.
\]
For \(p=q\) restrict to the orthogonal complement of the physical permutation span; if either residue is nonzero the whole-space bound also holds, after decreasing \(c_{p,q}\), since on that span the norm is the fraction of zero residues. For \(p\ne q\) there is no restriction. Equivalently a uniform positive two-date product loss holds. No added test \(Z^{-1}EZ\), low-offset bit, adjustable coupling, or third chronology is involved. In particular every tower sequence \(K/\sqrt N\to\infty\), including \(K=N\), is covered at all fixed orders. No claim concerns the unaugmented pair at fixed \(K=41\) as \(N\to\infty\), a universal degree-independent constant, or deterministic unmarked BGS.

The classical input is the companion two-continuous-observer off-diagonal rigidity theorem. The quantum input for possible balanced microscopic collisions is the previously proved *mixed one-pair sublinear chord lemma for the actual two grids* (two-grid density/self-copy theorem §2, using TRACE2049/2056). We do not infer a quantum gap from a classical gap alone. Earlier augmented fixed grid results and analyses with three original dates have different hypotheses. Here the endogenous bounded symbol comes from a word solely in the original pair.

## 1. A genuine weak high-frequency probe with a smooth output

Conjugating all tests by \(Z^{b_0}\) removes \(b_0\) exactly. Work in the same adapted \((p_0,q_0)\) torus coordinates as the companion (the indices \(p,q\) above denote tensor degrees). The native classical groups are \(A_t(z)=z+t a,\ B_s(z)=H(H^{-1}z+s b)\), \(a=(-3,4), b=(-1,0)\), \(H=\exp(\tau X)\), and \(Z=\operatorname{Op}_N e(d\cdot z)\), \(d=(4,3)\), \(e(v)=\exp(2\pi i v)\). The determinant-one change gives \(d\cdot b=-4\). We use the conjugation orientation of TRACE2043 §2; a common time sign reversal just replaces \(s\) by \(-s\) via the opposite available powers.

First suppose \(N_i\to\infty,\ h_i/\sqrt{N_i}\to0\); thus \(K_i\to\infty\) and \(h_i/K_i=h_i^2/N_i\to0\). Fix \(\alpha=1/(128(1+p+q))>0\). Choose \(m\) the nearest integer to \(\alpha K/h\), \(s=m/K\). Then \(m\ge1\) eventually and \(hs\to\alpha\); in particular \(\alpha/2\le hs\le2\alpha\) and \(s<1/4\) eventually, including if \(h\) stays bounded. The true commutator
\[
                 Q=D^{-1} E^m D E^{-m}
\]
has zero exponent sum in each generator, and all its factors are allowed high-group powers. Set
\[
                 \psi_N(z)=h\, d\cdot(B_s(z)-z)
\]
using the flow lift. We claim \(\|Q-\operatorname{Op}_N e(\psi_N)\|=o(1)\). The smooth seminorms of \(\psi_N\) are uniformly bounded at every fixed order: indeed \(B_s(z)-z=\int_0^s DH(H^{-1}z+u b)b\,du\), with all derivatives fixed smooth bounds times \(|s|\). This is why the calibrated small time is taken in \(E^m\) itself, not only in a final translation of an already oscillatory symbol.

**High-input comparison with an explicit scale.** Conjugating \(\operatorname{Op}_Ne_{hd}\) by \(E^m\) gives \(\operatorname{Op}_N[e(h\,d\cdot B_s(z))]\) to operator error \(O(N^{-2}(1+h)^4)\), uniformly in \(m/K\). To check the dependence on \(h\), use the fixed-kick Duhamel argument of TRACE1932 and TRACE2043: the classical-bracket/ordinary Weyl commutator discrepancy for one kick on a symbol \(u\) is bounded by
\[
 C N^{-2}\sum_\ell |\ell|^3 |\widehat h_0(\ell)|
                   \sum_k |k|^3|\widehat u(k)|.
\]
This follows termwise from the cubic sine remainder, valid at every integer frequency before raw/ordinary modular aliases, followed by the operator bound by sum of absolute coefficients. Native translations and metaplectic relabelings are exact; a uniformly bounded number of fixed smooth kick factors and their smooth intermediate times occur, regardless of \(m,K\). The transported input at any intermediate time is the original character composed with a member of a bounded smooth family of maps, so \(\|u\|_{H^j}\le C_j(1+h)^j\) for \(j=3,5\). For \(|k|\le1+h\) Cauchy and the two-dimensional \(O((1+h)^2)\) lattice count give weighted Fourier mass \(O((1+h)^4)\). On dyadic shells \(R\le |k|<2R,\ R\ge1+h\), the bound is \(C R^{1+3-5}\|u\|_{H^5}\le C R^{-1}(1+h)^5\). Sum geometrically to get the same fourth power, with **no endpoint Sobolev loss**. The resulting operator error is \(o(1)\) since \(h=o(\sqrt N)\).

There is no invalid multiplication estimate for two uncontrolled high-frequency symbols. Left multiplication by the single exact Weyl character \(D^{-1}\) is *exactly* a character multiplier and a torus shift of the other symbol by \(\xi=\pm hJd/(2N)\) in ordinary Weyl conventions, by the Weyl product on each integral Fourier mode. Periodization/alias signs are inherited from that identity. Either sign has \(d\cdot\xi=0\). Consequently the resulting symbol is exactly
\[
 e(-h\,d\cdot z)\,e(h\,d\cdot B_s(z+\xi))
                        =e(\psi_N(z+\xi)).
\]
Replacing by \(e(\psi_N(z))\) costs \(O(h/N)\) in operator norm by smooth uniform seminorms, ordinary Fourier summability and \(|\xi|=O(h/N)\). This proves the claimed endogenous probe. Its adjoints and its fixed tensor copies may be compared in the true mixed representation; the incoming physical test is the conjugate, so its angle enters with a **minus**, not a plus.

## 2. Nonconstant limit, no phase wrapping, and actual balanced class matching

The mean of \(\psi_N\) is exactly \(-4hs\). In fact \(H(z)=z+\eta(z)\) in its identity lift, and by area preservation after changing \(z=H(w)\), the two periodic terms in \(\int(H(w+sb)-H(w))\,dw=sb\) cancel. Since \(\|DH\|<2\), we have \(\|\psi_N\|_\infty\le10 hs\). Thus \((p+q)\|\psi_N\|_\infty<1/2\) eventually. This also handles arbitrarily large, **fixed**, tensor order by choosing \(\alpha\) for that order; no universal smallness of \((p+q)\tau\) is assumed.

Every smooth subsequential limit \(\psi\) of \(\psi_N\) is nonconstant. To verify the actual quantitative point, write
\[
 B_s(z)=z+sb+\tau[X(z+sb)-X(z)]+\mathcal E_s(z).
\]
Here \(\mathcal E_0=0\) and \(\sup_{s,z}|\partial_s\mathcal E_s(z)|\le10^{19}\tau^2\): differentiate \(H(H^{-1}z+sb)\) in \(s\), use \(DH=I+\tau DX+O(20M^2\tau^2)\), \(M=10^8\) from the companion, and \(|DX(H^{-1}z+sb)-DX(z+sb)|\le3M^2|\tau|\). Therefore \(\|h\mathcal E_s\|_\infty\le10^{19}hs\tau^2\); the **factor \(s\)** in this bound is crucial. At \(l=(1,0)\), \(|d\cdot Jl|=3,\ |\widehat h_0(l)|=1/200\). The magnitude of this coefficient of \(h d\cdot[X(\cdot+sb)-X]\) is \(3h|e(-s)-1|/200\ge 12hs/200\). After multiplying by \(\tau\), the error is at most \(5\cdot10^{19}hs\tau^2\); hence \(|\widehat\psi_N(l)|\ge .05hs|\tau|\), uniformly. This gives a positive limit variance, without silently taking the actual coupling to zero.

For a countersequence of unit vectors with average affine projection defect tending to zero, every individual full group power moves the vector by \(o(1)\) up to its appropriate phase, *uniformly in the power*, from the elementary cyclic projection bound. All affine phases cancel on \(Q\); thus \(R(Q)\) fixes the vector up to \(o(1)\). Take a convergent physical Husimi marginal subsequence \(\nu\) on the \(p+q\) endpoint tori and a \(C^\infty\) limit of the uniformly smooth \(\psi_N\). Tensor fixed-symbol correspondence from TRACE1932/1939 and the comparison above give
\[
   \int e\left(\sum_{j=1}^{p+q} n_j\psi(z_j)\right)d\nu=1,
       \qquad n_j=+1\ \hbox{outgoing},\quad n_j=-1\ \hbox{incoming}.
\]
The integrand has modulus one, and our real sum is strictly within half a turn, so the real signed sum is zero almost surely. The same full-power approximate invariance for \(D,E\), after removing phases on the density, passes on **fixed smooth** tests to invariance of \(\nu\) under \(A_t,B_s\) for every fixed \(t,s\): approximate each time by grid times since \(K_i\to\infty\); then use smooth parameter convergence and ordinary Egorov. This step is **not** valid for a fixed alphabet.

Condition \(\nu\) on any exact equality pattern of positive mass. These finitely many Borel strata are invariant for both diagonal group actions. Each representative has Haar marginal, and every two *distinct* representatives have product Haar marginal, by the two-observer off-diagonal measure-rigidity companion. This applies to possibly singular multileg laws without assuming mutual independence. If \(m_C=\sum_{j\in C}n_j\) is the class charge, the variance of the signed sum on this stratum is therefore exactly \(\operatorname{Var}_{\rm Haar}(\psi)\sum_C m_C^2\). It must vanish, and the first factor is strictly positive. All class charges balance almost surely. When \(p\ne q\) this is impossible, proving absence of an unbalanced countersequence. When \(p=q\) the measure is supported on the finite union of genuine opposite-endpoint equality matchings. No individual vector has yet been replaced by a permutation.

## 3. The microscopic step and uniform constants

For each \(r=p=q\ge1\), on a putative countersequence orthogonal to the physical permutation span, some fixed opposite-endpoint pair has positive coincidence mass in the limit by the finite union just proved. Its actual one-pair reduced density is positive, trace one and approximately invariant in trace norm under both original grids: affine phases disappear, and partial trace of the full rank-one density cannot increase the error. The mixed sublinear-chord lemma of the two-grid self-copy theorem §2 applies to this *mixed* pair density for all \(K_i\ge9\). Its exact content is that the coincidence atom equals the subsequential weight of \(N_i^{-1/2}\operatorname{vec}(I)\) in that pair, because fixed nonzero bounded modes and mass on escaping sublinear Weyl radii are excluded. Its hypotheses come from the actual two-grid steering gap and angular calculus; the one-body smooth-test QUE consequence alone would not justify this step.

Let \(J_{ab}\) insert this normalized identity in the selected outgoing/incoming slots. Along a further subsequence \(\|J_{ab}^*x_i\|\) is bounded below. For \(r=1\) that directly contradicts identity-orthogonality. For \(r>1\), normalize \(J_{ab}^*x_i\): the exact intertwining \(R_{r,r}(V)J_{ab}=J_{ab}R_{r-1,r-1}(V)\) holds for each physical unitary. The vector therefore retains vanishing affine defects with the same residues for the two tests. It is orthogonal to the lower-degree permutation span because inserting a matched identity into an actual lower matching is an actual upper matching. Induction excludes it. This is the pair-stripping mechanism of TRACE2056, invoked after the new pure two-observer class matching; the mixed lemma is not claimed to be newly formalized here.

We have thus excluded every bad sequence with \(h_i/\sqrt{N_i}\to0\). If no \(C,c,N_0\) as in the theorem existed, for each \(i\) choose a violating dimension \(N_i\ge i\), alphabet \(K_i\ge i\sqrt{N_i}\), and a unit vector in the specified complement with averaged defect \(<1/i\). This would give exactly such a sequence. Hence **some** sufficiently large fixed \(C_{p,q}\) and uniform \(c_{p,q}>0,N_0\) exist. We do not deduce the result for every proposed constant \(C\), for bounded \(K\), or uniformly across tensor degrees.

## 4. A genuinely bit-free marked pulse, including exact attainable gauge closure

Use the usual chronological marked native product with fixed prescribed integer offsets \(b_j^0\) and **only** independent uniform high marks \(u_j\bmod K\), actual \(b_j=b_j^0+h u_j\); no independent adjacent low bits. Arbitrary high Fourier characters at every date are allowed. Factoring off the two terminal unitaries leaves, for each two-date block, a product of the two affine orthogonal projections for \(D,E\) in the true common frame (the usual direct chronology, TRACE2046 §2 with its bit fixed, not averaged). If the two-step squared loss on a unit vector is \(L_2\), its squared distance to the first range is at most \(L_2\), to the second at most \(2L_2\) by triangle and Cauchy through the two projection losses. The positive-average gap forces \(L_2\ge 2c_{p,q}/3\). All physical terminal unitaries preserve the balanced permutation span and its complement. Thus every such weighted open product on the required space has norm at most \(C'e^{-c' t}\) after \(t\) dates, uniformly in the high-character calendar and offsets.

The native gauge recurrence is \(a_{j+1}=C a_j+b_jv_0\bmod N\), with the unchanged native cat label matrix \(C\); let \(a_t^0\) be its deterministic endpoint using only the offsets. At \(t\ge2\) and **exactly** with these unaugmented marks, the endpoint law is uniform on the single coset \(a_t^0+h(\mathbb Z/K)^2\); other targets are unattainable. Indeed \(v_0,Cv_0\) generate the two-dimensional module at every odd modulus (determinant has absolute value a power of two in the native conventions), so the last two independent high marks alone are surjective uniform modulo \(K\). For each attainable target \(\Pr(a_t=y)=K^{-2}\) with no mixing-time assumption. Exact character expansion over this residual mod-\(K\) module, with the balanced invariant span handled separately by pointwise invariance, gives
\[
      \|\mathbb E[R(\text{marked product})\mid a_t=y]-\Pi_{p,q}\|
                   \le C' K^2 e^{-c't}.
\]
Here \(\Pi_{p,q}\) is the Haar fixed-tensor projection (zero for unequal fixed degrees at large dimension). This supplies any chosen inverse-polynomial accuracy with a sufficiently large constant times \(\log N\), or superpolynomial accuracy when \(t/\log N\to\infty\), on this alphabet range. With zero low offsets and zero initial gauge, zero closing is attainable; at such exact closing the usual scalar gauge cancels in balanced moments. These are averages over physically marked paths, not a result for the designated deterministic zero word. No full-modulus mixing outside the support coset, microscopic Sine-two asymptotic, or signed \(-4/3\) cancellation is inferred.
