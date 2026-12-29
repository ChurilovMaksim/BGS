# Actual all-clock W6 cancellation for exponentially many affine offsets in a coarse coset

**Registry:** BGS-TRACE-1900. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Coarse-coset extension of TRACE1897.** This enlarges the exact affine-root graph selection to a genuine partition into much larger affine cosets. A selected coset can collect exponentially many accessible distinct exact offsets, without individually bounding and adding that many offset scores. The result remains a marked sector deletion, not a bound for the union of all cosets, all distinct-root subtractions, or the full unmarked factorial statistic.

## 1. Quotient two-basis inequality on the actual heterogeneous carrier

Use the original literal physical map and W6 trace amplitude on the macroscopic band \(a_0N\le m_j\le b_0N\le5N\), with all hypotheses of the general raw-clock network theorem TRACE1897. In particular \(G_{m}=\ker(L^m-I)\), \(D_m=|G_m|\asymp e^{Hm}\), \(H=\log(3+2\sqrt2)\), for full or primitive restricted actual (possibly conjugated) W6 amplitude \(f_j\) we have
\[
 \|f_j\|_2\le C,\quad \|\widehat f_j\|_\infty\le N+C,\quad
 |f_j(x)|\le C e^{-(H-\kappa)m_j/2},\qquad \kappa=3\cdot10^{10}\tau<H.
\]
All root \(\ell^p\) norms are unnormalized counting norms; Fourier transforms are unnormalized and their dual averages have probability normalization. Let \(C\in\mathbb Z^{r\times s}\) have no zero column and two disjoint unimodular \(r\)-column bases \(B_1,B_2\). Write each column as \(c_j\in\mathbb Z^r\), put \(G=G_M\) for \(M=\operatorname{lcm}_j m_j\), and
\[
 \mathscr A_B=\sum_{j\in B} c_j G_{m_j}\ \le G^r.
\]
Because \(C_B\) is unimodular, \(\mathscr A_B\) is exactly isomorphic to the direct product of these \(r\) subgroups via its stated column map, even at unequal periods.

For **any** subgroup \(K\le G^r\) and any offset \(\eta\in G^r\), define the actual signed coset score
\[
  S_K(\eta)=\sum_{Cx\in\eta+K}\prod_{j=1}^s f_j(x_j)
           =\sum_{\eta'\in\eta+K}\sum_{Cx=\eta'}\prod_j f_j(x_j).
\]
Then the sharper carrier-sensitive estimate is
\[
 |S_K(\eta)|\le
 \sqrt{|K\cap\mathscr A_{B_1}|\,|K\cap\mathscr A_{B_2}|}
       \prod_{j\in B_1\cup B_2}\|f_j\|_2
       \prod_{j\notin B_1\cup B_2}\|\widehat f_j\|_\infty .           \tag{1}
\]
The same inequality applies to arbitrary amplitudes on the specified subgroups. Notice the prefactor is **not** \(|K|\).

Indeed, the exact coset delta identity uses the normalized uniform dual average on \(K^\perp\le\widehat{G^r}\), with an offset phase of modulus one. Restrict its dual character to \(\mathscr A_B\). The restriction image is precisely the characters trivial on \(K\cap\mathscr A_B\): any such character extends to \(\mathscr A_B+K\) by being trivial on K, and then to \(G^r\) by finite abelian character extension. Uniform sampling restricts uniformly to that image. Its index in \(\widehat{\mathscr A_B}\) is \(|K\cap\mathscr A_B|\). Thus for the nonnegative squared modulus of the B-basis product its mean over the restricted image is bounded by the index times its mean over the full product dual. The latter is exactly the product \(\prod_{j\in B}\|f_j\|_2^2\) by independence of full product coordinates and normalized Plancherel. Cauchy--Schwarz between the two basis products and the sup bounds on the remaining factors proves (1). There is no lcm determinant loss; no independence on the smaller restricted image is presumed.

## 2. A concrete clock-adapted large-coset family

Write \(q=s-2r\) and choose
\[
 \delta=\frac{a_0(H-\kappa)}{4H(s-1)(q+1)}>0.
\]
As in TRACE1897, call a slot isolated if its period gcd with **every other** slot is less than \(\delta N\). Let \(I\) be the isolated set. At each tuple choose any hidden-slot set \(F\subset I\setminus(B_1\cup B_2)\), with \(I\setminus F\ne\varnothing\) whenever \(I\ne\varnothing\). If \(I=\varnothing\), take F empty. In particular, when every slot is isolated, one can take all q nonbasis slots as F. Put
\[
       K_F=\sum_{\ell\in F}c_\ell G_{m_\ell}\ \le G^r.                 \tag{2}
\]
Choosing a coset of this subgroup leaves every hidden root slot entirely unrestricted by the projected constraint; the "hidden" slot still uses its actual W6 coefficient, not a replacement probability. The resulting scores form an exact finite partition indexed by the quotient \(G^r/K_F\). For any one offset per clock (arbitrary dependence on clocks and N), and any such choice of F, we claim
\[
 N^{-s}\sum_{\mathbf m}|S_{K_F}(\eta(\mathbf m,N))|
     \le C\Big(N^{\lfloor s/2\rfloor-2r}+N^{s-2r}e^{-cN}\Big).         \tag{3}
\]
The constants and fixed graph order hypotheses match the earlier raw network theorem; (3) is a new enlargement from one fine offset to one coarse coset.

**Intersection bounds.** Fix B equal to one of the chosen bases and \(z\in K_F\cap\mathscr A_B\). Write
\[
 z=\sum_{\ell\in F}c_\ell x_\ell=\sum_{i\in B}c_i y_i,\qquad
 x_\ell\in G_{m_\ell},\ y_i\in G_{m_i}.
\]
The hidden and basis slots are disjoint. For each hidden \(\ell\), choose a row with nonzero integer coefficient \(c_{a\ell}\). Multiply the row relation by the commuting endomorphism \(\mathcal B_\ell=\prod_{u\ne\ell}(L^{m_u}-I)\), over **all** other original slots. It kills every other root on either side. As in TRACE1897, the exact integer polynomial Euclidean algorithm gives on \(x_\ell\in G_{m_\ell}\) the replacement
\[
 \mathcal B'_\ell x_\ell=\Big(\prod_{u\ne\ell}Q_{\ell u}(L)\Big)\mathcal B_\ell x_\ell,
 \qquad \mathcal B'_\ell=\prod_{u\ne\ell}(L^{\gcd(m_\ell,m_u)}-I),
\]
where \(t^{\gcd(a,b)}-1=P(t)(t^a-1)+Q(t)(t^b-1)\) with integer polynomials (monomial subtraction Euclidean algorithm). Thus \(c_{a\ell}\mathcal B'_\ell x_\ell=0\). The toral kernel size is \(|c_{a\ell}|^2\prod_{u\ne\ell} D_{\gcd(m_\ell,m_u)}\); since each hidden slot is isolated, it is at most \(C_C e^{H(s-1)\delta N}\). Each such z has a representing hidden tuple with each coordinate in this bounded kernel. Counting those tuples, even when representations are nonunique, proves
\[
  |K_F\cap\mathscr A_B|\le C_C^{|F|}e^{H(s-1)\delta N |F|}.             \tag{4}
\]
The empty F case means K_F trivial and the bound is 1.

**Exponential cancellation on isolated tuples.** If the tuple has any isolated slot, the rule for F leaves a visible isolated slot j. In one nonzero row its balance now reads
\[
 c_{aj}x_j=\eta_a-\sum_{u\ne j}c_{au}x_u+k_a,\qquad k\in K_F.
\]
Multiplying by \(\mathcal B_j\) kills all other original roots AND every row coordinate of k, because k is itself a sum of the hidden-slot roots with periods different from the slot j index, each a factor of \(\mathcal B_j\). Thus \(c_{aj}\mathcal B_j x_j\) is fixed, independent of both k and the other roots. The same gcd replacement fixes \(c_{aj}\mathcal B'_j x_j\). As before, its affine fibre is empty or a single coset of a finite toral kernel of size at most \(C_C e^{H(s-1)\delta N}\). Restricting f_j to this fibre preserves the score exactly. Its L1 mass, hence root L2 norm and transform sup, is at most
\[
   C e^{H(s-1)\delta N-(H-\kappa)a_0N/2} .
\]
If j lies in one chosen basis use its L2 bound in (1), otherwise its transform sup. All other basis L2s are bounded and nonbasis transforms O(N). The two intersection costs in (4) yield factor at most \(C e^{H(s-1)\delta N|F|}\). Therefore on each isolated tuple the entire coset score is bounded by
\[
   C N^q \exp\big([H(s-1)\delta(|F|+1)-(H-\kappa)a_0/2]N\big)
         \le C N^q e^{-a_0(H-\kappa)N/4}.                            \tag{5}
\]
This is the actual signed sum over all fine offsets in the coset *without* paying their number. It used the pointwise upper bound on the absolute root amplitudes only for the remaining isolated slot and exact harmonic L2 on the original fixed bases. There is no claim of absolute root sum suppression for other slots.

**Remaining clocks.** If no isolated slot, F is empty, the coset is one fine offset, and the original raw bound \(C N^q\) applies. The large-gcd graph on s vertices then has at most \(\lfloor s/2\rfloor\) components; each edge pins a rational ratio from a fixed finite list, hence a spanning tree per component fixes all clocks given one, for \(O(N^{\lfloor s/2\rfloor})\) total tuples. Apply (5) elsewhere, sum and divide by \(N^s\). This proves (3), with no dependence on the giant lcm carrier, arbitrary affine representative, or clock-dependent hidden set obeying the rule.

## 3. The coset enlargement is exponentially large on generic clock tuples

When q>0, all but \(O(N^{s-1})\) clock tuples have every slot isolated: for each edge event its rational period ratio is from a fixed finite list, leaving O(N^{s-1}) choices; union over finitely many pairs. For those generic tuples let F be all q nonbasis slots (each basis contributes visible isolated slots). The map
\[
 \Phi_F:\prod_{\ell\in F}G_{m_\ell}\to G^r,\qquad (x_\ell)\mapsto\sum_{\ell\in F}c_\ell x_\ell
\]
has image exactly K_F. Its kernel tuples satisfy the same row-annihilation argument as (4), now with right-hand side zero; hence \(|\ker\Phi_F|\le C e^{H(s-1)\delta N|F|}\). The source size is \(\prod_{\ell\in F}D_{m_\ell}\ge C^{-1}e^{Ha_0N|F|}\). Thus
\[
      |K_F|\ge C^{-1}e^{H(a_0-(s-1)\delta)N|F|}.                        \tag{6}
\]
So the coarse cosets combine exponentially many fine offsets, including when the lcm has many components. This is not merely formal offsets outside the actual support: if a coset has one feasible tuple, fix its visible slots; every choice of hidden roots stays in that coset and produces fine-offset image with at least \(\prod |P_{m_\ell}|/|\ker\Phi_F|\) distinct values even for primitive restriction. Since \(|P_m|\asymp D_m\) in this macroscopic band, the same exponential lower scale holds for the number of accessible exact offsets. This is a count of nonempty feasible root selections, not a claim that each such offset has nonzero signed subtotal.

## 4. Placement and limitations

When \(\lfloor s/2\rfloor<2r\), (3) deletes at genuine microscopic normalization the marked coarse-coset sector of the singleton trace product, by the original TRACE001–003 exact Fourier/Möbius bridge (bounded compact macroscopic frequency weights, optionally restrict sum-zero signed times). For example the two-slot common-sum star with b shores has s=2b,r=b−1 and q=2, so b≥3 permits hiding both free slots on generic clocks and yields O(N^{2−b}). This does not impose an arbitrary distinct-geometric-orbit condition inside the raw sector. The partition into cosets is genuine; any fixed or polynomially bounded number of selected cosets may be combined with its explicit cardinality cost. The bound is **not** an estimate of the sum of absolute values over all quotient cosets. Summing all cosets without restriction is precisely the original product of actual trace amplitudes. Nothing here forces that residual down to the BGS scale. Additional cancellation across many remaining coarse cosets or a new estimate of their sum is required.

All external mathematical inputs are already present in TRACE1897 (finite abelian character extension, toral kernel cardinality and actual pressure/character caps); new work is the subgroup-coset Fourier restriction with exact intersection indices, the clock-adapted hidden group construction and its joint isolation bound, plus reachable-offset cardinality. No new physical model or randomness. No assertion concerning large-dimensional graph-size growth, native count moments, or unresolved full BGS result.
