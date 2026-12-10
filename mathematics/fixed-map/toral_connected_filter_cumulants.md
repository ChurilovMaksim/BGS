# Summed connected cumulants and full polyspectra for discounted toral Fourier filters

**BGS-TRACE-404 (scoped).**

Let \(A\in GL_d(\mathbb Z)\) be the dual action of an ergodic toral automorphism \(T=A^{\mathsf T}\), and use normalized Haar measure. Thus \(A\) has no root-of-unity eigenvalue; hyperbolicity is not required. Let the basic fields be finite linear combinations of
\[
  \sum_{j\ge0}a\,\rho^j e_{A^jv}
       +\sum_{j<0}b\,\rho^{-j}e_{A^jv},
   \quad v\in\mathbb Z^d\setminus\{0\},\quad e_u(x)=e^{2\pi i u\cdot x},
   \quad 0<\rho<1,
\]
with finitely many native labels and coefficients in a conjugation-stable subfield \(F\) of \(\mathbb C\). Take \(r\ge2\) real polynomial observables \(f_g\) of degrees at most \(p_g\ge1\) in these fields, with coefficients in \(F\) independent of the discount. Centering is optional since joint cumulants of order at least two vanish if one slot is constant. Put \(n=\sum_g p_g,\ M=\operatorname{lcm}(1,\ldots,n)\) and
\[
 D=\min\{\lfloor n/2\rfloor+r-1,n\}.
\]
With \(k_1=0\),
\[
 \sum_{k_2,\ldots,k_r\in\mathbb Z}
       \operatorname{cum}(f_1\circ T^{k_1},\ldots,f_r\circ T^{k_r})
       =\frac{P(\rho)}{(1-\rho^M)^D},
       \qquad  P\in(F\cap\mathbb R)[\rho].                              \tag{1}
\]
The lag series converges absolutely for each \(\rho\). The displayed denominator is common, not generally reduced. Its **pole order at \(+1\)** is universally optimal for every degree list, in the sense explained below. The entire multivariate lag Fourier transform is also rational, including for independent discounts on distinct filters and their arms. This is a result on classical Haar toral observables, not on eigenphase cumulants of the fixed quantum map.

## 1. Primitive character cumulants are finitely supported modulo translation

The elementary minimal-relation bound from [the all-degree covariance calculation](toral_all_degree_filter_rationality.md) applies to any fixed length and finite set of signed native labels. In a minimal integer relation \(\sum A^{t_i}v_i=0\) the relative clocks all belong to a fixed finite interval. Briefly, every nonzero integer vector has nonzero expanding projection: otherwise its rational cyclic space is integral unimodular with all eigenvalues of modulus at most one, hence all of modulus one and roots of unity by the bounded characteristic polynomials of its powers. In the expanding subspace \(A^{-j}\to0\). Project after multiplying a zero relation by \(A^{-\max t_i}\); this bounds the last adjacent sorted gap. Merge the final two terms, giving one of finitely many nonzero new native labels when more than two terms remain. Minimality is preserved and induction bounds all gaps, including Jordan and neutral cases. Let \(D_n\) bound the diameters for all minimal raw relations of lengths at most \(n\).

Fix a labeled set \(B\) of \(m\le n\) primitive variables \(Y_i=e_{A^{t_i}v_i}\). A raw subcollection moment is exactly 0 or 1 according as its frequency sum is nonzero or zero. Build, **for that clock assignment**, the hypergraph on \(B\) containing all minimal zero subsets as edges. If this hypergraph has two disjoint components, every subcollection moment factors across its components: every zero sum can be partitioned into minimal zero subsets, each lying in one component, and the converse follows by addition. Thus the raw joint cumulant vanishes. For example, in the algebra with commuting square-zero indeterminates \(z_i^2=0\), the polynomial \(\mathbb E\prod_i(1+z_iY_i)\) factors over these components. Its logarithm is their sum, with no full mixed coefficient; that coefficient is the multilinear cumulant. No independence of the full random-variable algebras is asserted. An isolated singleton also has zero first cumulant because \(v_i\ne0\).

Consequently a nonzero raw cumulant requires a **connected** hypergraph. Each edge has time diameter at most \(D_n\); a path of at most \(m-1\) overlapping edges bounds the full spread by \((m-1)D_n\). Hence for each fixed labeled \(B\) the primitive cumulant
\[
 \Gamma_B((t_i)_{i\in B})
\]
is an *integer finite table modulo common integer translation*. Choose a distinguished occurrence as anchor. All nonzero entries can be enumerated over the finitely many relative offsets \(\delta_i=t_i-t_{\rm anchor}\), then computed by the finite moment–cumulant partition formula. This uses every valid minimal zero subset to test connectedness, not a purported unique minimal decomposition.

## 2. A connected product formula and absolutely convergent chambers

Expand the \(f_g\)'s into monomials. Nonconstant slots have actual degrees \(p'_g\ge1\); write \(n'=\sum p'_g\le n\). Label the \(n'\) occurrences, partitioned into observation groups \(G_1,\ldots,G_r\). For any raw variables the product-cumulant identity is
\[
 \operatorname{cum}\left(\prod_{i\in G_1}Y_i,\ldots,\prod_{i\in G_r}Y_i\right)
   =\sum_{\pi:\,\pi\vee\{G_g\}=\mathbf1}\prod_{B\in\pi}
          \operatorname{cum}(Y_i:i\in B).                              \tag{2}
\]
This is the classical [Leonov–Shiryaev formula](https://doi.org/10.1137/1104031). Directly expand each moment in the outer partition formula into products of primitive cumulants: the coefficient of a raw partition \(\pi\) is the sum of the partition-lattice Möbius weights over observation partitions coarser than the components it connects. This is 1 if there is one component, 0 otherwise.

In each contribution of (2) choose native labels and a nonzero primitive table entry for every block. Let \(b=|\pi|\), \(s_B\) the absolute anchor clock, and \(t_i=s_{B(i)}+\delta_i\). The bare filter clock in group \(g\) is \(j_i=t_i-k_g\). The bipartite incidence multigraph has block and observation vertices and one edge per raw occurrence. It is connected by (2). Every block has degree at least two, so
\[
 b\le\lfloor n'/2\rfloor,\quad b+r-1\le n',\qquad b+r-1\le D.          \tag{3}
\]
For fixed lags use absolute filter convergence to exchange the moment–cumulant expansions. The remaining graph terms have constant primitive-table factor and weight
\[
       \prod_{i=1}^{n'}c_i(\operatorname{arm}(j_i))
                     \rho^{|s_{B(i)}-k_{g(i)}+\delta_i|},               \tag{4}
\]
where the nonnegative arm includes zero.

Sort the \(b+r\) *labeled* integer vertex clocks \(s_B,k_g\), including the fixed \(k_1=0\), using a predetermined tie break. Each consecutive gap is nonnegative, or has lower bound one when equality would violate the tie break. Choose \(D_0\ge\max_i|\delta_i|\). Finitely partition the sorted cone by prescribing each gap to one allowed value at most \(D_0\), or declaring it large (\(\ge D_0+1\)). The sorted coordinates are recovered from their gaps uniquely because \(k_1=0\). On a cell all arms in (4) are fixed. An edge spanning a large gap has its sign forced by the order, regardless of \(\delta_i\); for every other edge the relevant gaps are fixed. Increasing one large gap by one raises the total exponent by the number \(h\) of occurrence-edges crossing that cut, with \(1\le h\le n'\) by connectedness. Start all large gaps at \(D_0+1\). Their geometric summation gives a polynomial monomial \(\rho^{E_0}\), \(E_0\ge0\), times at most \(b+r-1\) factors \(1/(1-\rho^h)\). This proves *absolute* summability for each diagram, even with absolute values of its coefficients, not a cancellation of divergent lag sums. The finite diagram sum yields (1); smaller monomial degrees are absorbed by the same denominator. Real coefficients of the resulting numerator follow from real values for an interval of real \(\rho\).

**Polyspectrum and unequal discounts.** Multiply the lag sum by \(\prod_{g\ge2}z_g^{k_g}\). For a large gap take the side excluding \(k_1\); it translates by \(\eta=+1\) if it is the upper side and by \(\eta=-1\) if it is the lower side. Write \(v_g=\eta\) for shifted observation vertices, zero otherwise. Even allowing individual discounts \(q_{i,\pm}\), identified as necessary for repeated copies of a common field, the factor for this gap is exactly
\[
     \left(1-z^v\prod_{i\ {\rm crossing}}q_{i,\operatorname{arm}(j_i)}\right)^{-1}.
\]
The finite prefactor is polynomial in the discounts and Laurent in \(z\). Thus the full cumulant polyspectrum is rational, absolutely convergent on the frequency torus, and holomorphic on a neighborhood of it for fixed discounts of modulus \(<1\). Absolute convergence persists with a small exponential weight in the sum of absolute lags: each extra gap translates at most \(r-1\) observation vertices and costs a discount of modulus at most \(q_*<1\). For example take \((r-1)c<-\log q_*\) for the extra weight \(\exp(c\sum_{g\ge2}|k_g|)\) when \(0<q_*<1\). This is a diagram proof, not an independence assumption.

At \(z=1\) with common real discount, the top coefficient of \((1-\rho)^{-D}\) is computable without differentiating a large rational function. Keep only diagrams with \(b+r-1=D\) and vertex orderings in which *all* gaps were declared large. For each ordering multiply its primitive-table weights and signed arm coefficients by \(\prod_{\rm cuts}h^{-1}\), then sum. Indeed \((1-\rho)/(1-\rho^h)\to1/h\), the finite prefactor tends to one apart from coefficients, and prescribing a small gap lowers the pole order. This expression may vanish for particular data.

## 3. Sharp real pole for every degree list

It suffices for universal sharpness to exhibit one allowed system and real one-sided field for each degree list. Fix \(n,r\). Take a bounded centered real finite trigonometric polynomial \(X\) on the circle such that **all** its cumulants of orders \(2,\ldots,n\) are positive. Such a polynomial exists: the corresponding cumulants of a centered Bernoulli event of sufficiently small measure \(\epsilon>0\) are \(\epsilon+O_n(\epsilon^2)\), by the moment–cumulant formula before centering. Approximate that circle indicator in \(L^n\) by real finite trigonometric polynomials, center, and use continuity of the finitely many moments and cumulants. Coefficients may also be approximated in \(\mathbb Q(i)\) if desired. Let \(m\) be its largest harmonic. With \(A=\left(\begin{smallmatrix}R&1\\1&0\end{smallmatrix}\right)\), \(R>nm\), define \(X_j(x)=X(A^je_1\cdot x)\) (here \(X\) is period one). Through order \(n\) its joint moments are exactly those of independent copies. Indeed an unbalanced relation has a latest nonzero integer coefficient in its expanding projection; earlier harmonics have total size at most \(nm/\lambda<1\) relative to that power, \(\lambda>R\) the expanding eigenvalue. Conversely equal-clock balance gives precisely the independent moment constraint. No full independence of the toral sequence is claimed. Thus primitive \(X_j\)-cumulants up to this order vanish unless their clocks all agree, and at that clock the required values are positive.

Take \(L_\rho=\sum_{j\ge0}\rho^jX_j\) and \(f_g=L_\rho^{p_g}\). Every connected diagram now has nonnegative weight. Let \(b_*=\min(\lfloor n/2\rfloor,n-r+1)\); partition the \(n\) stubs on the block side into \(b_*\) positive degrees all at least two. There is a connected bipartite multigraph with exactly these block degrees and observation degrees \(p_g\). Start with any pairing of the two sets of stubs. If it is disconnected, \(n\ge b_*+r-1\) ensures that some component contains a cycle, hence a nonbridge edge (two parallel edges count). Swap its observation endpoint with that of any edge of another component. The first component stays connected upon removal; even if removal of the other edge splits the second component, each new part is joined to the first. Degrees are unchanged and the number of components falls. Repeat. This yields an allowed raw partition of maximal block count. For \(H=\lfloor(1-\rho)^{-1}\rfloor\), choose all \(b_*\) anchor clocks in \([0,H]\) and the \(r-1\) free lags in \([-H,0]\). All one-sided times are nonnegative, weights are bounded below by a positive constant depending on \(n\) (use \(\rho^{2nH}\)), and there are \((H+1)^{b_*+r-1}\) choices. Hence the real pole order is exactly \(b_*+r-1=D\).

If \(n\) is even and \(n\ge2r-2\), the same sharpness holds on **every** fixed ergodic \(A\), already for one pure cosine \(X_j=\cos(2\pi A^jv\cdot x)\), \(v\ne0\). The maximizing diagrams have only pair blocks, and \(\operatorname{Cov}(X_j,X_\ell)=\tfrac12\mathbf1_{j=\ell}\): a nontrivial equality to either sign would imply a periodic integer label. Every maximizing contribution is nonnegative, and an allowed connected all-pair graph exists by the degree argument. All remaining diagrams have fewer blocks and strictly smaller pole order, even if signed. No sharp multiplicity at each nonreal root of unity is claimed.

## 4. Two exact higher-cumulant checks

Use the preceding one-sided pure cosine on the example \(A=\left(\begin{smallmatrix}7&1\\1&0\end{smallmatrix}\right)\), so the constant-frequency innovations match independent Haar cosines through total order six. Write \(H(z)=(1-\rho z)^{-1}\), \(H_2(z)=(1-\rho^2 z)^{-1}\), and \(\kappa_2=1/2,\ \kappa_4=-3/8,\ \kappa_6=5/4\) for the one-angle cumulants.

For groups \(L(0),L(k),L(l)^2\) with multiplier \(z^kw^l\), the entire lag transform is
\[
 \kappa_4 H(zw)H(z^{-1})H_2(w^{-1})
       +2\kappa_2^2 H(zw)H((zw)^{-1})H(z^{-1})H(z).
\]
The single raw four-block contributes the first term; the two crossing covariance products contribute the second. Its zero-frequency value is \((1+7\rho)/[8(1-\rho)^4(1+\rho)]\), with top residue \(1/2\).

For three quadratic groups \(L(0)^2,L(k)^2,L(l)^2\), the summed cumulant is
\[
 \frac{\kappa_6}{(1-\rho^2)^3}
 +12\kappa_4\kappa_2\frac{1+\rho^2}{(1-\rho^2)^4}
 +8\kappa_2^3\frac{1+4\rho^2+\rho^4}{(1-\rho^2)^5}
 =\frac{3\rho^2(1+3\rho^2)}{2(1-\rho^2)^5}.                         \tag{5}
\]
One six-block, twelve connected 4+2 partitions, and eight connected triangles of pairs contribute; odd primitive cumulants vanish. In the 4+2 term sum the lag on the doubled group to get \(1/(1-\rho^2)\), and use \(\sum_{a,b\ge0}\rho^{2\max(a,b)}=(1+\rho^2)/(1-\rho^2)^2\) and the remaining common covariance factor. For the triangle, \(|k|+|l|+|k-l|\) is twice the range of \(0,k,l\); there are \(6j\) ordered lag pairs of range \(j\ge1\). In particular (5) vanishes at \(\rho=0\), is positive at all \(0<\rho<1\), and has top residue \(3/16\). The finite checks and the proof of equality are distinct.
