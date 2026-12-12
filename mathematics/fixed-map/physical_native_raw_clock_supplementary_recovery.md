# One supplementary observation recovers the generic projective spectrum

**BGS-TRACE-666.** The accompanying [finite unitary ambiguity result](physical_native_raw_clock_unitary_band_multiplicity.md) supplies a strict-band counterexample to uniqueness.
12 December 2026. This result is about exact identification, not stable numerical inversion, independence in probability, or the large-dimension CUE law. No motion of the physical matrix, change of coupling, or approximation to its spectrum is needed.

## 1. Generic theorem and the physical specialization

Let \(N\ge3,\ d=N-1,\ k=\overline{\mathbb Q}\). For a nonzero complex N-tuple z define the scale-invariant reciprocal power observation
\[
 K_j(z)=\left(\sum_a z_a^j\right)\left(\sum_a z_a^{-j}\right).
\]
On the circle this is the raw squared trace. We assume the normalized ratios \(z_i/z_N,\ i<N\), are algebraically independent over k. Take any d **distinct positive integer** clocks \(m_1,\ldots,m_d\); put
\[
 S=\sum_i m_i,\quad R=2N(N-1),\quad
 M_0(B)=2N(R-2)^2S+RB .
\]
In addition to those d intensities, measure the single number
\[
               \sum_{j=0}^B b_j K_{m+j}(z),
       \qquad b_j\in k,\quad \text{not all zero},\quad m>M_0(B).       \tag{C1}
\]
The coefficients and the width can depend on N. A single ordinary additional clock uses \(B=0,\ b_0=1\).

Let \(h=\gcd(\{m_i\}_i\cup\{m+j:b_j\ne0\})\). Then **all** nonzero complex tuples with these observations are exactly
\[
             z'_a=\alpha\,\eta_a\, z_{\pi(a)}^{\varepsilon},
       \quad \alpha\in\mathbb C^\times,\quad
       \eta_a^h=1,\quad \varepsilon=\pm1,\quad\pi\in S_N.             \tag{C2}
\]
In particular there are exactly \(2h^{N-1}\) unordered projective spectra, and every intensity on multiples of h is recovered. For \(h=1\) there are just the original spectrum and its inverse, and **every** intensity is determined. A unit-circle source has unit-circle representatives for all these projective spectra. No other complex projective candidates are possible under the reciprocal convention.

For the **strict first band** \(N<m_i<2N\), \(S=3N(N-1)/2\) and \(h=1\). Thus **any** additional single clock
\[
                   m>3N^2(N-1)\big(2N(N-1)-2\big)^2               \tag{C3}
\]
suffices. The aperture bound is polynomial, \(O(N^7)\), with no exceptional clocks above it. This does not assert that the next consecutive row suffices. The extra measurement cannot simply be dropped in general even for unitary spectra at physical data, by the four-fold ambiguity at \(N=5\) in **raw_clock_unitary_band_multiplicity**. In that instance one earlier clock already works on the unitary locus.

For the raw physical \(e^{itA_N}M_N\) the hypothesis holds for every nonzero real algebraic t whenever the rational span of generator gaps has rank \(N-1\), under the odd \(N,\ 7\nmid N\) model assumptions. Indeed the d independent measured intensities from **raw_clock_short_block_rank_sharp** already force the d normalized spectral coordinates to be independent. In particular **frozen_form_factor_algebraic_freedom** supplies all 43 odd \(3\le N\le101,\ 7\nmid N\), including the literal \(t=N\,10^{-80}\). No unconditional assertion of this full rank for every N is made.

The theorem has two parts. For a single supplementary clock the proof ends at §5. Section 6 supplies the extra argument needed for an arbitrary packet; the two-term dependence in that step cannot be discarded merely by grouping proportional ratios.

## 2. A common field and a symmetric height

Normalize \(z_N=1\), let \(F=k(K_{m_i}:1\le i\le d)\), and regard the observations as rational functions at the algebraically generic point. They are algebraically independent. Give every normalized coordinate weight 1 in the log-coordinate Jacobian. Then the degree-\(S\) part is precisely \(\det(m_i z_j^{m_i})\), nonzero because the clocks are distinct. Thus the logarithmic Jacobian is invertible, giving independence in characteristic zero.

Consequently \(k(z_1,\ldots,z_d)\) is finite over F. Let L be its finite normal closure and \(G=\operatorname{Gal}(L/F)\). Any candidate y for the original d clocks, normalized by \(y_N=1\), is an algebraic conjugate of z over F: the coordinates of y generate a field containing d algebraically independent values, so are independent themselves; substitution gives an F-embedding into \(\mathbb C\), with image in L. Every permutation of the N coordinates followed by normalization also defines an F-automorphism of the source field and lifts to G. This is a statement about a generic **spectral** field, not a Galois hypothesis on an arithmetic kick polynomial.

We include the elementary height construction. Identify F with the rational function field on the d measured values. Use its valuations \(\nu\) at irreducible polynomial factors with weight \(d_\nu\) equal to their total degree, and at infinity with weight one and order degree of denominator minus degree of numerator. For each choose one extension to L with the same restriction. These extensions exist by the elementary valuation-extension argument in **raw_clock_short_block_rank_sharp**, §2, reversing signs; extended orders are rational, since in an algebraic equation two least orders coincide. For \(f\in L^\times\) write
\[
 {\cal A}(u)=\frac1{|G|}\sum_\nu d_\nu\sum_{\sigma\in G} u(\nu,\sigma),
 \qquad
 h_L(f)={\cal A}\big(\max(0,-\nu(\sigma f))\big).
\]
All orders of a given f vanish off finitely many base places: use its monic polynomial and that of its inverse at places where the coefficients are integral. By the norm to F and degree factorization,
\({\cal A}(\nu(\sigma f))=0\).
Consequently heights are G-invariant, symmetric under inversion, subadditive on products, and scale by absolute exponent under powers. Moreover
\[
 h_L(P/Q)={\cal A}\big(\max\{-\nu(\sigma P),-\nu(\sigma Q)\}\big) .     \tag{C4}
\]
Height zero implies \(f\in k^\times\): all conjugates are integral at every listed place, so the elementary coefficients of \(\prod_\sigma(T-\sigma f)\) have no finite poles and degree at most zero, hence are constants.

Write \(X_{ab}=z_a/z_b,\ Y_{ab}=y_a/y_b\) for \(a\ne b\). By Galois conjugacy and permutation symmetry all these directed ratios have the same height \(H>0\). At any \((\nu,\sigma)\) put
\[
 D_X=\max_{a,b}(-\nu(\sigma X_{ab})),\qquad
 D_Y=\max_{a,b}(-\nu(\sigma Y_{ab})),
\]
allowing \(X_{aa}=Y_{aa}=1\). The sum of positive directed differences of N real numbers is at least \(N-1\) times their range: take the extremal pair and both distances from every other point to the extremes. Thus
\[
                  {\cal A}(D_X),\ {\cal A}(D_Y)\le NH .              \tag{C5}
\]
For two distinct ratios f,g on the **same** side,
\[
                             h_L(f/g)\ge H .                         \tag{C6}
\]
Indeed their quotient has a nonzero integral exponent vector of sum zero in the N unnormalized variables. Transposing its largest and smallest exponents, then dividing by the transposed monomial, gives a power at least two of one directed ratio. This has height at least \(2H\) and at most \(2h_L(f/g)\). The same argument applies to y by conjugacy.

## 3. A derivation and low-complexity normalized jets

Choose \(\gamma_i\in k\) linearly independent over \(\mathbb Q\). Use the derivation
\[
                      \partial K_{m_i}=\gamma_i K_{m_i}
\]
of F over k, extended uniquely to L in characteristic zero. Its constant field is exactly k. On F a constant reduced quotient \(P/Q\) would give \(P\mid\partial P,\ Q\mid\partial Q\); the quotients are constants by degree and agree. Since Laurent monomials have distinct Euler weights, P and Q can only be proportional. For a constant in L the derivative of its monic minimal polynomial over F, differentiating the coefficients, has smaller degree and vanishes at the same element. All coefficients are therefore constants, and k is algebraically closed.

Say a homogeneous degree-zero Laurent polynomial in z has mass at most a if every exponent vector v has \(\sum_j(v_j)_+\le a\), with the last coordinate restored to enforce sum zero. This bounds the pole at each place by \(aD_X\). Mass is subadditive on products; the coordinate Euler operators \(E_j=z_j\partial_{z_j}\), \(j<N\), preserve the bound. Write
\[
 \Delta_X=\det(E_j K_{m_i}(z))_{i,j},\qquad
 \frac{\partial z_j}{z_j}=\frac{A_{X,j}}{\Delta_X}.
\]
By Cramer's rule each numerator and the nonzero denominator has mass at most S, since the substituted column is \((\gamma_i K_{m_i})_i\). The identical construction at y gives \(\Delta_Y,A_{Y,j}\) of the same bound. For the last coordinate use numerator zero.

For \(f=X_{ab}\) and any polynomial \(W_f\in k[T]\) of degree at most B, the normalized jets of \(T_f=f^m W_f(f)\) satisfy
\[
 \frac{\partial^\ell T_f}{f^m}
 =\frac{\displaystyle\sum_{j=0}^B f^j P_{\ell,j}(z)}
              {\Delta_X^{q_\ell}},\qquad
 q_0=0,\quad q_\ell=2\ell-1\quad(\ell\ge1),\qquad
 \operatorname{mass}(P_{\ell,j})\le q_\ell S.                        \tag{C7}
\]
At level one this follows by differentiating each \(f^{m+j}\). For the induction, put \(\mathcal D=\sum_{i<N} A_{X,i}E_i\), so that \(\partial P=\mathcal DP/\Delta_X\). A numerator P at denominator power q for one monomial gives the next numerator
\[
 \Delta_X\big(\mathcal DP+(m+j)(A_{X,a}-A_{X,b})P\big)
                         -qP\mathcal D\Delta_X
\]
at power \(q+2\), with mass at most \((q+2)S\). This proves (C7); the same bound holds on the y side. The growth in m appears in scalar factors only.

## 4. Circuit estimate

Take representatives f for any distinct classes of directed ratios X and Y modulo \(k^\times\), choosing each representative on one side. To each attach a nonzero polynomial \(W_f\in k[T]\) of degree at most B. The functions \(T_f=f^m W_f(f)\) are nonzero, since every f is transcendental over k.

Suppose r of these functions form a minimal linearly dependent set over k and \(r\ge3\). Every \(r-1\) of them have nonzero ordinary Wronskian of rows \(0,\dots,r-2\) with respect to \(\partial\). For clarity, the Wronskian criterion follows by induction: divide all functions by the first nonzero one, which multiplies the determinant by its inverse to the number of columns by Leibniz triangularity. The first column is then \((1,0,\dots)\); the remaining derivatives are independent over the constants, since a constant combination with zero derivative would be constant and give a dependence with the first column.

Write the minimal dependence \(\sum_f c_f T_f=0\) with every \(c_f\in k^\times\). Divide each column of the derivative matrix by \(f^m\). Its null vector has entries \(c_f f^m\). Clear the denominator of row \(\ell\) by \((\Delta_X\Delta_Y)^{q_\ell}\). For any two representatives f,g, the ratio \((f/g)^m\), up to a nonzero constant, is the ratio of the corresponding two maximal minors. At each valuation **both** minors have pole order at most
\[
           (r-2)^2 S(D_X+D_Y)
                   +B\sum_{f\ {\rm in\ circuit}}\max(0,-\nu(\sigma f)).
\]
Indeed \(\sum_{\ell=1}^{r-2}(2\ell-1)=(r-2)^2\); (C7) bounds the mass in the two spectra row by row, and the extra \(f^j\) contributes at most B times the positive pole of its column. No extra factor for the number of determinant terms occurs. By (C4)–(C5),
\[
              m\,h_L(f/g)\le \big(2N(r-2)^2 S+rB\big)H .            \tag{C8}
\]
Two of the r representatives are on the same side. Applying (C6) to them yields \(m\le2N(r-2)^2 S+rB\). There are at most R classes. Thus under (C1) **no minimal dependence of size at least three** is possible.

## 5. Single-clock conclusion

First suppose \(B=0\). Grouping the equality of the extra intensities by ratio classes removes the identical N diagonal terms. On either side no two directed ratios are proportional over k, by the independent normalized coordinates. After discarding zero coefficients, a remaining dependence of class powers cannot have size one or two: \(f^m/g^m\in k^\times\) would give \(f/g\in k^\times\). By §4 it cannot have any larger minimal circuit either. Thus every X ratio is paired with a Y ratio equal to it times a constant c with \(c^m=1\).

Here and below the resulting class bijection determines the spectrum up to scaling, inversion, permutation and individual constants. Indeed normalize y by a reference element. Its \(N-1\) other entries modulo constants form distinct directed X ratios whose pairwise quotients are directed X ratios. In the free exponent lattice any two such ordered pairs have the same first index or the same second index. These \(N-1\) pairs therefore form a full star, giving the original spectrum or its inverse up to constants. Normalize those constants by one of them. Matching each base clock now gives a Laurent identity in the algebraically independent normalized z: its monomials for distinct directed pairs are distinct. Thus every ratio of constants raised to each \(m_i\) is one as well. This gives (C2) and proves the converse by substitution.

For the exact count, taking h-th powers produces two genuinely different projective spectra, each with trivial scalar-permutation stabilizer: equality under inversion or nontrivial rotation would give a forbidden monomial relation. Each has \(h^{N-1}\) distinct lifts, since normalizing at one labeled element leaves \(N-1\) independent root choices and trivial stabilizer prevents any further identification. This proves the count.

## 6. A packet of arbitrary algebraic weights

Put \(W(T)=\sum_{j=0}^B b_j T^j\). Again the diagonal terms cancel. A class appearing on just one side contributes \(f^m W(f)\) or its negative. A class appearing on both, with representative f on the X side and \(cf\) on the Y side, contributes
\[
                       f^m\big(W(f)-c^m W(cf)\big).
\]
Discard zero polynomials. The remaining sum, if nonempty, is zero. Every surviving column belongs to some minimal dependence: it lies in the span of the others, so take a minimal spanning subset for it. Section 4 forces these circuits to be proportional pairs.

No two surviving columns whose classes both occur on a given side can be proportional. Indeed two distinct directed ratios in that spectrum are algebraically independent unless they are inverses, by their exponent vectors. Nonconstant polynomials in independent variables cannot be proportional, and for inverses all exponents are strictly positive on one side and strictly negative on the other. These arguments are unchanged by constant factors on representatives. Consequently no mixed class survives. Each remaining pure X class would have to pair with one pure Y class, uniquely because two columns on the same side cannot be proportional.

We therefore have a bijection of all directed ratios, assigning to each \(g=Y_{ij}\) an \(f=X_{ab}\). Either \(g=cf\) already, or
\[
                       g^m W(g)=c\, f^m W(f),\qquad c\in k^\times.    \tag{C9}
\]
In either case g is algebraic over \(k(f)\). We show the latter case cannot give a new class. For every derivation D of L over k, implicit differentiation in the separable algebraic extension \(k(f,g)/k(f)\) gives
\[
              Dg/g=\alpha_{ij}\,Df/f,\qquad
              0\ne\alpha_{ij}\in k(f,g).
\]
The coefficient is nonzero since f and g are nonconstant and conversely f is algebraic over \(k(g)\). For distinct \(i,j,l\), apply this identity to \(Y_{ij}Y_{jl}=Y_{il}\), taking all normalized z-coordinate Euler derivations (extended to L). With \(v_{ij}\) the exponent vector of the assigned X ratio in the normalized variables this gives
\[
           \alpha_{ij}v_{ij}+\alpha_{jl}v_{jl}
                             =\alpha_{il}v_{il}.
\]
The first two vectors are rationally independent: otherwise \(Y_{ij},Y_{jl}\) would be algebraically dependent. Comparing rational coefficients gives \(\alpha_{ij}/\alpha_{jl}\in\mathbb Q^\times\). The two assigned X ratios are independent, so the algebraic closures of their individual one-variable fields in L intersect in k. Indeed any common transcendental element would make both ratios algebraic over the same one-variable subfield. Thus \(\alpha_{ij}\in k^\times\), and this applies to every edge since \(N\ge3\).

Finally write \(a=\alpha_{ij}\). For the derivation \(f\,d/df\) extended to \(k(f,g)\), one has \(Dg=ag\). In the monic degree-n minimal polynomial of g over \(k(f)\), differentiating at g and subtracting na times the polynomial yields a polynomial of degree below n vanishing at g. The nonzero constant coefficient \(c_0(f)\) therefore satisfies \(f c_0'(f)/c_0(f)=na\). Taking the order at \(f=0\) shows \(q=na\in\mathbb Z\); then \(g^n/f^q\in k^\times\) by differentiation and absence of new constants. In a common algebraic extension put \(f=s^n\), \(g=c' s^q\). In (C9) the two Laurent polynomials in the transcendental s have only positive exponents on the right, hence \(q>0\), and comparing top exponents forces \(q=n\). So \(g=c'f\), contradicting distinct classes in any pure pair.

All classes consequently match and every mixed polynomial above is zero. By transcendence this means \(c^{m+j}=1\) for **each** active packet clock. The star and base-clock arguments of §5 give exactly (C2). This completes the proof.
