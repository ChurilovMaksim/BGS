# Exact arithmetic independence of complete canonical energies across the literal tower

**Registry:** BGS-TRACE-1295.

**Theorem.** Put \(p=41\), \(n_j=2^j-1\), \(N_j=p^{n_j}\), for \(j\ge1\). For the actual fixed-strength zero-boundary propagators \(U_N=e^{i\tau N A_N}M_N\), \(\tau=10^{-80}\), the complete unmarked canonical energies
\[
 V_{N_j}=N_j^{-2}\sum_{m\ge1}w_0(m/N_j)|\operatorname{Tr}U_{N_j}^m|^2,
 \qquad w_0(t)=16(1-4|t-3/2|)_+^2,
\]
are algebraically independent over \(\overline{\mathbb Q}\). More generally, at each selected level one may replace \(V_{N_j}\) by any nonzero finite algebraic linear combination of distinct **positive**-clock squared trace intensities at that level, with an optional added algebraic constant. The resulting one quantity per level is likewise algebraically independent. The same conclusion holds for any increasing sequence \(n_j\ge1\) with \(n_{j+1}>2n_j\).

This is an exact cross-dimension statement about the *full* scalar trace energies, not just a selected marked or Pell contribution. In particular no nonzero finite polynomial with algebraic coefficients ties them across those levels. It does not assert a lower bound on such polynomial values, statistical independence, or convergence/nonconvergence. Algebraically independent positive real numbers may converge to the CUE value.

## 1. A literal cubic generator invariant of increasing cyclotomic conductor

Use the exact raw modular Weyl convention \(T_N(a,b)\) of the fixed-map model, with Fourier labels \((a,b)=(l,k)\) for \(e^{2\pi i(kq+lp)}\). Write \(\zeta_N=e^{2\pi i/N}\), \(\eta_N=\zeta_N^{2^{-1}}\), a primitive \(N\)-th root, where \(2^{-1}\) denotes the modular inverse. If \(u=(a,b),v=(c,d)\), exactly
\[
 T_N(u)T_N(v)=\eta_N^{ad-bc} T_N(u+v).
\]
For the triple trace on normalized matrix trace \(\operatorname{tr}_N=N^{-1}\operatorname{Tr}\), the result vanishes unless the sum of the three labels is zero modulo \(N\). If it is zero, the result equals \(\eta_N^{ad-bc}\) (the second symplectic phase, between \(u+v\) and \(-(u+v)\), is zero). Opposite symplectic conventions only exchange \(\eta_N\) and \(\eta_N^{-1}\) below.

The literal 32 Fourier modes are obtained directly from the stated symbol. For \(r(q)=(1-\cos14\pi q)(1+\cos2\pi q)\), its Fourier coefficients are
\[
 r_0=1,\quad r_{\pm1}=1/2,\quad r_{\pm6}=r_{\pm8}=-1/4,\quad
 r_{\pm7}=-1/2
\]
and are zero at all remaining indices. The actual centered coefficients \(c_{a,b}\) of \(A_N\) are
\[
 c_{0,b}=\tfrac12{\bf1}_{|b|=7}+r_b/10+
   (r_{b-1}-r_{b+1})/(200i)-\tfrac1{10}{\bf1}_{b=0},\qquad
 c_{\pm1,b}=r_b e^{\mp i\alpha_0}/200,\quad e^{i\alpha_0}=(-3+4i)/5 .
\]
Thus \(c_{0,0}=0\), \(|a|\le1, |b|\le9\), and coefficients belong to \(\mathbb Q(i)\). At every \(N=41^n\), \(n\ge1\), a sum of three such labels can be zero modulo \(N\) only when zero as integer labels, since \(27<N\).

The exact cubic trace is a Laurent polynomial \(P(\eta_N)\) with coefficients in \(\mathbb Q(i)\). Only two types of triples contribute. Triples entirely in \(a=0\) have zero area and contribute a constant. All other triples have precisely one leg in each of \(a=1,-1,0\). Choose the first two legs \((1,b_1),(-1,b_2)\); then the third is \((0,-b_1-b_2)\), and the symplectic exponent of the ordered triple is \(h=b_1+b_2\). Three cyclic orientations give \(h\), the other three give \(-h\), with the same coefficient product. Consequently the support is in \([-9,9]\), and for \(h>0\) the coefficient of \(x^h\), identical to that of \(x^{-h}\), is
\[
 [x^h]P(x)=\frac{3}{40000} (r*r)_h\big(c_{0,h}+c_{0,-h}\big).
\]
In particular \((r*r)_8=r_0r_8+r_1r_7+r_7r_1+r_8r_0=-1\), while \(c_{0,8}+c_{0,-8}=-1/20\). Therefore the coefficient of each of \(x^8,x^{-8}\) is precisely \(3/800000>0\). No other kind of triple can create these powers. This already proves nonconstancy, and a degree bound \(18\) after multiplication by \(x^9\). In fact the possible \(h=9\) coefficients vanish because \(c_{0,9}+c_{0,-9}=0\); \(P\) has Laurent support in \([-8,8]\).

An independent exact finite replay in rational complex arithmetic, enumerating the 32 coefficients and all pairs of labels with closing third label, gives the full expression
\[
 P(x)=-273/20000 + \frac{9}{800000}(x+x^{-1})
 +\frac{3}{800000}(x^6+x^{-6})
 -\frac{81}{800000}(x^7+x^{-7})
 +\frac{3}{800000}(x^8+x^{-8}).
\]
Only the analytically derived nonzero coefficient and degree bound are needed in the following proof. The normalization is crucial: the trace of the zero-label product is one, not \(N\), in this expression. Both the nonconstant Laurent coefficients and the trace-zero centering derive from the literal symbol, without an approximation.

Put \(E_n=\mathbb Q(i,\zeta_{41^n})\). We first note \([E_n:\mathbb Q(i,P(\eta_N))]\le18\), since \(\eta_N\) solves the nonzero polynomial \(x^9(P(x)-P(\eta_N))\) of degree at most 18 over the latter field, and \(\eta_N\) generates the same cyclotomic field as \(\zeta_N\). Thus the degree of the cubic trace grows at least as \(\varphi(41^n)/18\) over \(\mathbb Q(i)\). Here \([E_n:\mathbb Q(i)]=\varphi(41^n)\) by the coprimality of 4 and \(41^n\). More importantly, for \(n>m\ge1\),
\[
 E_m(P(\eta_{41^n}))=E_n.
\]
Indeed the degree from the rightmost field to the left is bounded by 18 by the same polynomial, and divides \([E_n:E_m]=41^{n-m}\). It must be one since \(18<41\).

## 2. A new generator direction at each lacunary level

Let earlier levels have exponents \(n_i\le m\), with maximum \(m\), and let \(F\) be the splitting field over \(E_m\) of the characteristic polynomials of all earlier literal generators \(A_{41^{n_i}}\). Their entries lie in \(E_m\), since the Weyl phases are in the indicated cyclotomic subfields and all Fourier coefficients are in \(\mathbb Q(i)\). The Galois group of the finite normal extension \(F/E_m\) embeds faithfully into the product of the permutation groups on the earlier root sets, thus into \(\prod_i S_{41^{n_i}}\). Every element in this product has order whose 41-primary part is at most \(41^m\): in a permutation it is the maximum 41-power dividing the individual cycle lengths, and every cycle length is at most the dimension of that factor.

If \(n>2m\), then \(E_n\) cannot be contained in \(F\). Otherwise the restriction homomorphism from \(\operatorname{Gal}(F/E_m)\) would surject onto \(\operatorname{Gal}(E_n/E_m)\), cyclic of order \(41^{n-m}>41^m\). The latter group is the kernel of cyclotomic reduction modulo \(41^m\); the element \(1+41^m\) has order \(41^{n-m}\) by the odd-prime binomial valuation \(v_{41}((1+41^m)^{41^k}-1)=m+k\). A lift of its generator must have order divisible by \(41^{n-m}\), a contradiction.

In consequence not all eigenvalues \(a_{n,r}\) of \(A_{41^n}\) can belong to \(F\). If they did, their normalized cubic sum \(P(\eta_{41^n})\) would belong to \(F\), forcing \(E_n=E_m(P(\eta_{41^n}))\subset F\), already excluded. In particular the real algebraic span over \(\mathbb Q\) of the new generator eigenvalues is not contained in the rational span of the old ones, since the latter span lies inside \(F\). Multiplication at each level by its nonzero rational \(\tau N\) leaves this span argument unchanged.

## 3. Newton polytope of the full trace-weighted energy

For any finite list of levels, choose a rational basis of the real algebraic span of all frequencies \(\tau N a_{n,r}\), adapted to the increasing chain of spans obtained by including levels one at a time. By dividing basis vectors by a common positive integer, arrange that the frequencies have integer coordinate vectors \(\nu_{N,r}\) in this basis. If the basis is \(b=(b_1,\ldots,b_d)\), the actual exponential coordinates are \(X^*_k=e^{ib_k}\), algebraically independent over \(\overline{\mathbb Q}\): a monomial \((X^*)^u\) evaluates to \(e^{i\,u\cdot b}\), and distinct integer monomials have distinct algebraic exponents by rational independence of the basis. The Lindemann–Weierstrass theorem forbids any nonzero polynomial relation. Because these variables are nonzero, the same holds for Laurent polynomials.

Each literal operator is represented, in an algebraic orthonormal generator eigenbasis, by
\[
 U_N(X)=\operatorname{diag}(X^{\nu_{N,r}})\,\widetilde{M}_N ,
\]
where \(\widetilde{M}_N\) has algebraic entries. Such an eigenbasis exists by solving the algebraic linear eigenvector equations and normalizing by positive algebraic norm. The symmetric trace intensities at the actual unitary evaluation are the evaluations of the Laurent polynomials
\[
 F_{N,h}(X)=\operatorname{Tr}U_N(X)^h\;\operatorname{Tr}U_N(X)^{-h}\qquad(h\ge1).
\]
This analytic extension of the absolute square keeps the *inverse*, not an antiholomorphic conjugate, away from the physical evaluation point. In particular it is an exact Laurent polynomial, since \(U_N(X)^{-1}=\widetilde M_N^{-1}\operatorname{diag}(X^{-\nu_{N,r}})\). All coefficients are algebraic.

Let \(\mathcal P_N=\operatorname{conv}\{\nu_{N,r}\}\). For any finite polynomial \(G_N=c_0+\sum_{h=1}^{H}c_h F_{N,h}\) with algebraic coefficients and \(c_H\ne0\), its Newton polytope is **exactly**
\[
 \operatorname{Newt}(G_N)=H(\mathcal P_N-\mathcal P_N). \qquad (A)
\]
For inclusion, every trace monomial at power \(h\) has exponent a sum of \(h\) of the \(\nu_{N,r}\), and each inverse trace monomial a negative such sum. Their product is supported in \(h(\mathcal P_N-\mathcal P_N)\), contained in the convex body on the right of (A) because it contains zero. The constant term is also contained.

To prove equality, take a generic real linear functional \(w\) on the exponent space, so the weights \(s_r=w\cdot\nu_{N,r}\) are distinct. The generator has simple spectrum and all principal minors of \(\widetilde M_N\) are nonzero by FM-008 (all these dimensions are odd and not divisible by 7). Indeed that source proves all square minors nonzero in every generator eigenbasis. Reorder the distinct weights as \(s_1>\cdots>s_N\); put \(b_k\) equal to the leading \(k\)-row principal minor in this ordering, with \(b_0=1\). Along the real toric ray \(X_ell=t^{w_ell}\), \(t\to+\infty\), the degree-\(k\) elementary secular coefficient equals
\[
 b_k t^{s_1+\cdots+s_k}(1+o(1)).
\]
The leading subset is unique. In the characteristic polynomial at \(z=t^{s_r}y\), exactly the adjacent coefficient terms \(k=r-1,r\) have highest common order; all other terms decay relative to them. On a small fixed circle about \(y=b_r/b_{r-1}\ne0\), Rouché's theorem gives the unique root
\[
 \lambda_r(t)=(b_r/b_{r-1})t^{s_r}(1+o(1)).
\]
Its modulus order is distinct for each \(r\), and these roots exhaust the polynomial. This is precisely the elementary generic-weight version of the previously proved imaginary-time secular root separation, with no extra monodromy hypothesis.

Thus at power \(h>0\) the forward trace is dominated by its largest-weight root and the inverse trace by the smallest-weight root's inverse. Their product has asymptotic
\[
 F_{N,h}(t^w)= (b_1 b_{N-1}/b_N)^h
     t^{h(s_1-s_N)}(1+o(1)).
\]
The leading coefficient is nonzero. In the weighted sum \(G_N\), the term of largest clock \(H\) alone has largest growth order, since \(s_1-s_N>0\) for generic \(w\). The observed growth order is \(H(s_1-s_N)\), equal to the support-function value for the right side of (A). The support upper inclusion already proved implies equality of support functions at this generic \(w\), and generic functionals form a dense open set. Continuity of support functions proves (A) for **all** real functionals, including those with tied generator weights.

In particular the original canonical \(V_N\) is such a Laurent polynomial: the largest sampled positive clock is \(H=\lfloor7N/4\rfloor\), since \(N\) is odd, and this clock lies strictly inside the positive tent interval \((5N/4,7N/4)\). Its coefficient \(N^{-2}w_0(H/N)\) is nonzero rational. The argument retains every forward/inverse trace product at every sampled clock; no selected sector or probabilistic decorrelation enters.

## 4. Algebraic independence across the explicit tower

For each finite initial segment of the lacunary tower choose the adapted basis as above. All exponent vectors at earlier levels lie in the corresponding earlier coordinate space. At a new level the rational span of generator frequencies strictly grows by Section 2. Moreover the sum of its generator exponent vectors is zero, since the literal centering makes \(\operatorname{Tr}A_N=0\). Thus their images in the quotient by the earlier coordinate space cannot all coincide: such a common image would have zero as its sum multiplied by \(N\), hence itself be zero, contradicting strict span growth.

There is therefore a real linear functional \(w\) supported on the new coordinates (vanishing on the old span) for which the new generator weights are not all equal. Formula (A) gives
\[
 \max_{u\in\operatorname{supp}(G_N)}w\cdot u
   =H\left(\max_r w\cdot\nu_{N,r}-\min_r w\cdot\nu_{N,r}\right)>0 .
\]
This is why the absolute-square normalization cannot eliminate the newly identified exponent direction. With the old variables treated as coefficients in the rational field \(K=\overline{\mathbb Q}(X_1,\ldots,X_{d_{\rm old}})\), the same Laurent polynomial has positive highest degree under this real weight. Grouping terms of equal new exponent cannot annihilate a nonzero coefficient because the old distinct Laurent monomials remain independent over \(\overline{\mathbb Q}\). The leading homogeneous part is nonzero, and leading weighted degrees add under Laurent polynomial multiplication over the field \(K\). Consequently \(G_N\) is transcendental over \(K\): in any putative nonzero polynomial equation with coefficients in \(K\), the highest nonzero power of \(G_N\) alone has maximal positive weighted order, so cannot cancel. Evaluating independent exponential variables is an injective identification of the rational function field with the physical field, so this statement holds at the actual pin.

The first level is treated with empty old span: generator simplicity and its zero trace give nontrivial difference polytope, and hence the same positive-degree argument. By induction every chosen new one-per-level energy is transcendental over the rational function field containing all earlier ones. This proves algebraic independence of any finite initial segment over \(\overline{\mathbb Q}\), and therefore of the infinite sequence. For \(n_j=2^j-1\), indeed \(n_{j+1}=2n_j+1>2n_j\). Subsets of the lacunary sequence remain algebraically independent.

## Scope and limiting boundary

The complete exact Newton polytope (A) gives the full generator difference-span carried by any nonzero finite signed trace-energy aggregate. The cyclotomic cubic invariant shows a genuinely new exponent direction at the explicit cross-scale levels, even though lower oldform embedding is an exact symmetry of the bare metaplectic problem. The literal nonlinear generator prevents an exact algebraic recurrence or polynomial reconstruction of the full coherent energies across those levels. This is separate from one-step deck scattering (TRACE-1064), nonnative coherent recurrence diagnostics (TRACE-1072), and the already established within-dimension algebraic linear independence of positive-clock intensities (TRACE-1163). Nothing about a uniform coefficient, a numerical distance from zero of a relation, asymptotic randomness, the sign of \(V_N-8/3\), or the BGS limit follows from algebraic independence. This is an exact qualitative arithmetic restriction, not a solution of the canonical Heisenberg problem.


::: corollary
[]{#cor:native-lacunary-inertia label="cor:native-lacunary-inertia"} In Theorem [\[thm:native-lacunary-energy-independence\]](#thm:native-lacunary-energy-independence){reference-type="ref" reference="thm:native-lacunary-energy-independence"} the lacunary condition can be weakened to $n_{j+1}\ge 2n_j$. In particular the exponents $n_j=2^{j-1}$, that is, $1,2,4,8,\ldots$, give algebraic independence of the full canonical energies, and of the more general one-per-level signed aggregates.
:::

::: proof
*Proof.* We strengthen only the field-separation step of the earlier proof. At a place over $p=41$ of $E_n=\mathbb Q(i,\zeta_{41^n})$, write $\pi_n=\zeta_{41^n}-1$ and $N=41^n$. The residue field is $\mathbb F_{41}$: $i$ splits at $41$ (already $9^2=-1$ in the residue field), and the prime-power cyclotomic extension is totally ramified. The binomial expansion through second order, also valid for negative integers $u$, gives $$\frac{\zeta_N^u+\zeta_N^{-u}}2
   =1+\frac{u^2}2\pi_n^2+O(\pi_n^3),
 \qquad
 \frac{\zeta_N^u-\zeta_N^{-u}}{2i}=O(\pi_n).$$ The denominators in the literal symbol are units at $41$. The normalized actual matrix $$B_N=(A_N-\tfrac9{10}I)/\pi_n^2$$ therefore has integral entries at this place. Its reduction has three cyclic matrix diagonals, with coordinates interpreted in $\mathbb F_{41}$: $$\begin{split}
 (\bar B_N)_{x,x}&=d x^2,\
 (\bar B_N)_{x,x+1}&=b_+(x+1/2)^2,\
 (\bar B_N)_{x,x-1}&=b_-(x-1/2)^2,
 \end{split}$$ where $$d=98/5\equiv36,\qquad
 b_\pm=-49e^{\mp i\alpha_0}/200,\qquad b_+b_-\equiv37
 \pmod {41}.$$ These coefficients follow directly from the literal symbol. At $q=x/N$ the cosine of frequency seven equals $1+(49/2)x^2\pi_n^2+O(\pi_n^3)$ and $r(q)=-49x^2\pi_n^2+O(\pi_n^3)$. The sine product has order at least three. Thus the centered diagonal constant is $9/10$ and its second-order coefficient is $49/2-49/10=98/5$. In the off-diagonal Weyl terms the exact midpoint is evaluated at $x\pm2^{-1}$, whose reduction is $x\pm1/2$. This yields the displayed $b_\pm$; indeed $-49/200\equiv18$ and $18^2\equiv37$ modulo $41$, while the two phase factors cancel in the product.

Both orientations of a nearest-neighbor bond vanish exactly when $x=-1/2$ modulo $41$, where a forward bond is indexed by its initial coordinate $x$. Thus the reduced matrix is the direct sum of $N/41$ identical blocks of length $41$. Let $C$ be one of these residue blocks, with coordinates in $\mathbb F_{41}$ and the one zero bond on its cyclic seam.

The exact characteristic polynomial of this residue block can be found by a simple gauge and polynomial filtration. The only deleted bond makes the block a path. Because $b_+b_-\equiv37
\equiv23^2$ modulo $41$, conjugate by a diagonal gauge with successive ratio $23/b_+$ along the path. This changes both nearest-neighbor constants to $23$: the forward constant is $b_+\cdot23/b_+$ and the backward one is $b_-b_+/23=23$. There is no cyclic gauge constraint across the deleted bond. After conjugation the operator on functions on $\mathbb F_{41}$ is $$C_g f(x)=36x^2 f(x)
       +23(x+1/2)^2f(x+1)+23(x-1/2)^2f(x-1).$$ At the deleted bond its zero coefficient enforces the cut. Represent functions by their unique polynomial representatives of degree at most 40, over the residue field or its algebraic closure. Applying $C_g$ to $x^k$, the degree $k+2$ coefficient vanishes by $36+2\cdot23=0$ modulo $41$, and the degree $k+1$ coefficient vanishes by reflection of the two shifts. Binomial expansion of the two shifted terms gives the degree $k$ coefficient $$23(k^2+k+1/2)=16+23(k+1/2)^2\quad\text{in }\mathbb F_{41}.$$ The cancellation is formal before any reduction modulo $x^{41}-x$, including for $k=39,40$. Thus the operator preserves each polynomial degree filtration, and its monomial matrix is triangular. The exact characteristic polynomial is $$\prod_{k=0}^{40}\big(z-16-23(k+1/2)^2\big).$$ As $k+1/2$ runs over $\mathbb F_{41}$, the root $16$ occurs once, corresponding to the zero square, and the 20 distinct other roots each occur twice. In particular every residue-root multiplicity is at most two.

As a separate exact check, the trace of the twentieth power can be computed by closed walks on the residue block. Every length-20 closed walk modulo $41$ has zero integer displacement; if it has $r$ positive and $r$ negative steps, its product is a polynomial of degree at most 40 in the starting coordinate, with leading coefficient $36^{20-2r}37^r$. Summation over the field kills all degrees below 40 and multiplies the top coefficient by $-1$. This gives $$\operatorname{Tr} C^{20}
   =-\sum_{r=0}^{10}\frac{20!}{r!^2(20-2r)!}
                     36^{20-2r}37^r=-1
      \quad\text{in }\mathbb F_{41},$$ in agreement with the exact characteristic polynomial.

Return now to the splitting field $F/E_m$ of all earlier generators, as in the proof of the theorem, where $m$ is the largest earlier exponent. Fix a place of $F$ over $41$ and let $I$ be its inertia group over the designated place of $E_m$. For each earlier level $N_i=41^{n_i}$, the root permutation action on its generator is equivalently the root action on $B_{N_i}$, since the translating and rescaling constants $9/10$ and $\pi_{n_i}^2$ belong to $E_m$. The characteristic polynomial of this normalized matrix is monic integral, so all of its roots are integral. Reduction of the product of its linear factors shows that the reductions of the roots, with multiplicities, are precisely the roots of its reduced characteristic polynomial. As the latter comes from $41^{n_i-1}$ copies of $C$, each single residue-root class has size at most $$2\cdot41^{n_i-1}<41^{n_i}.$$ An inertia element fixes the residue field pointwise and hence permutes roots only within each residue-root class. Its order on this root set thus has $41$-primary part at most $41^{n_i-1}$. Faithfulness of the product of the root permutation actions gives the bound $41^{m-1}$ on the primary part of the order of every element of $I$.

Suppose that $E_n\subset F$ with $n>m$. The extension $E_n/E_m$ is totally ramified at the designated prime: in local cyclotomic coordinates the cyclotomic polynomial $\Phi_{41^n}(1+x)$ is Eisenstein at 41 (its constant coefficient is 41 and its reduction is $x^{40\cdot41^{n-1}}$), and $i$ lies in $\mathbb Q_{41}$. Thus the local cyclotomic subextension has the full degree $41^{n-m}$ of the global extension. The inertia group of the completion of $F$ over that of $E_m$ must restrict surjectively onto its Galois group. Indeed the inertia-fixed field is the maximal unramified subextension of the completion; its intersection with the totally ramified cyclotomic subextension is just the base. The latter Galois group is cyclic of order $41^{n-m}$, so an inertia element lifting a generator must have order with primary part at least $41^{n-m}$. This is impossible when $n\ge2m$, because then $41^{n-m}>41^{m-1}$.

The exact cubic invariant and [\[eq:native-lacunary-field\]](#eq:native-lacunary-field){reference-type="eqref" reference="eq:native-lacunary-field"} again imply a new rational generator direction at every such level. The Newton polytope identity and the algebraic-independence induction of the theorem are unchanged, proving the sharper lacunary assertion. ◻
:::

This improvement uses a specific reduction of the literal nonlinear generator rather than a generic permutation bound. It still does not show phase-field growth at every consecutive level, give a quantitative separation of the complete energies, or imply a value or nonconvergence of the canonical limit.
