# Exact collective signed nonstationary contact localization of the complete opposite-Weyl twirl by discrete relative increments

**Native candidate.** Fixed original zero-twist actual map, corrected ordinary translated-root coefficients of TRACE766/1496, full centered ordinary Weyl label grid, proportional source clocks m,n and total M=m+n. This is a signed collective discrete integration-by-parts identity on the complete shifted source-pair library. It avoids applying a pointwise stationary remainder to exponentially many unsigned roots. We prove that the entire opposite-Weyl twirl can be rewritten, to arbitrary inverse-power signed error, using an explicit soft stationary-contact mark and finitely many relative differential corrections, all on the actual shifted roots. It does not yet evaluate the resulting contact-local stationary sum, or replace its soft contact by a hard contracting ball, or evaluate the scalar cubic. For now use the corrected coefficients, not a termwise drop of literal W6 ratio.

## 1. Complete branch space, exact relative one-grid increment

Let the finite state set consist of k in the centered full N² label grid, and the two independent actual translated rooted branches X,Y for words W_k U^m and W_{−k}U^n, respectively. Include all fixed roots (proper periods retained). Write C(ω)=c_{m,k}(X)c_{n,−k}(Y), the nonzero corrected coefficient product, with the original ordinary half-density and calibrated magnetic phases.

For j=1,2 define T_j on this state set by k↦k+e_j mod N, transporting both translated roots by their exact continuing deck branch under the opposite mark changes. The relative finite forced Green contraction of TRACE766/1524/1517 applies on the actual shifted reference arrays: adding one grid step gives horizontal forcing −J e_j/N on the first orbit and +J e_j/N on the second, with cyclic inverse uniformly bounded. Thus the respective relative displacements have independent-date weighted Wiener norm O(N^-1) in a fixed strip and localized ℓ¹ sum O(N^-1), including their corresponding vertical and rate increments. These maps are inverse bijections by continuation with the opposite forcing; no primitive status is required.

The wrap of a centered label is treated by its actual ordinary Weyl periodicity/deck law. Unwrapped W_{k+Na} differs from W_k by its prescribed scalar sign; W_{−k−Na} differs from W_{−k} by the same sign, so their product is unchanged. The physical marked fixed-root fibre is the same modulo the integer displacement, with the corresponding deck relabeling. Relative graph, physical determinant and scalar feedback are unchanged under this relabeling. Thus the combined coefficient product is a genuine function on this complete finite state set and T_j is a permutation. There is no boundary term from a truncated grid and no fixed arbitrary continuation label is held through a wrap. All analytic mark formulas below are periodic in their physical date arrays, so deck relabeling does not change them.

Let v=J k/N. Define the *full* relative coefficient increment

    d_j(ω)= C(T_j ω)/C(ω)−1.

This includes the half-density and vertical feedback change, not just the phase increment. On real states the exact ordinary cocycle gives the following analytic representation on the independent shifted date arrays, with x,y the two actual shifted postmark roots:

    1+d_j = e(e_j·(x−y+v)) exp(r_j),     ||r_j||_ρ≤C/N,     (1)

for some fixed sufficiently small strip ρ>0; e(t)=exp(2πit). Indeed W_{k+e_j}=e(i'scalar) W_{e_j}W_k with the scalar exp(iπ σ(e_j,k)/N) in the physical negative-cocycle convention, and W_{−k−e_j} supplies the same scalar. Their product is e(e_j·Jk/N). The two extra one-grid marks on the actual shifted reference roots have external characters e(e_j·x), e(−e_j·y). Their relative magnetic triangles involve e_j times the O(N^-1) relative cut displacement; ribbon phase remainder is N times the sum of quadratic-or-higher O(N^-2) localized connectors. The exact relative positive half-rate, determinant and vertical feedback logs are O(N^-1) by the same contracting graph and localized derivative estimates (TRACE766 §4, 372b4edc). Thus r_j has the claimed fixed Wiener norm, uniform full old k grid. This argument uses actual pure guiding existing marks on the reference shifted orbit; adding the small impulse does not require estimating the old large terminal phase in a complex Wiener norm. The dependence on v through the explicit character is analytic and bounded on a fixed complex neighborhood of its real torus; the small relative step equation itself depends on the shifted reference array and fixed one-grid forcing, not on the macroscopic old translation.

Consequently d_j has uniformly bounded analytic norm on this product of two independent-date algebras and the v parameter. Define d_j^# as the analytic coefficient conjugate, equal to ordinary complex conjugate at real variables. Set

    D=Σ_{j=1}^2 d_j d_j^#.

Then D is real nonnegative on actual real states, uniformly ≤16 for large N. Its leading small-increment expression differs by O(N^-1) in fixed Wiener norm from

    D_0(x,y,v)=Σ_j |e(e_j·(x−y+v))−1|².

Thus D_0 is exactly the squared torus character distance of the actual shifted source end x+v to the other shifted root y: the nonlinear stationary joining condition of Half f19733.

## 2. Analytic soft contact and exact summation by parts

Choose L=floor((log N)^{1/2}), increasing to infinity. Define the entire polynomials

    χ(D)=(1−D/16)^L,
    h(D)=(1−χ(D))/D=(1/16) Σ_{a=0}^{L−1}(1−D/16)^a,
    b_j=d_j^# h(D).

The quotient at D=0 is the displayed exact polynomial, never a singular division. Since D is real in [0,16], χ is real in [0,1]. On actual shifted roots with torus gap dist(x+v,y)≥δ≫N^-1, (1) gives χ(D)≤exp(−cLδ²); at a close contact of scale o(L^-1/2) it is near one. In particular for the slow prescribed hole radii in the project it decreases faster than any power of log N outside that radius, but not necessarily arbitrary inverse powers of N. We therefore call this a SOFT contact, not a hard indicator. Its fixed-strip Wiener norms, and those of b_j, are at most C^L times a fixed polynomial in L, hence N^{o(1)}. This uses only the bounded fixed-strip algebra norm of D and finite polynomial, not a false uniform complex contraction.

The exact identity

    1−χ=Σ_j b_j d_j

gives for any mark R on the complete state set, by the finite permutation summation above,

    Σ_ω C(ω) R(ω)
       = Σ_ω C(ω) χ(ω) R(ω) + Σ_ω C(ω) (𝒟R)(ω),            (2)

where

    (𝒟R)(ω)=Σ_j [(b_j R)(T_j^-1 ω)−b_j(ω)R(ω)].

Indeed C d_j=C∘T_j−C exactly; there is no approximate phase increment, integration boundary, or division by a vanishing gradient. Full coefficient ratios are what make (2) exact even with vertical/amplitude effects.

## 3. Analytic difference gain and signed iteration, rather than unsigned stationary phase

Use a descending sequence of fixed positive strip widths for any fixed desired number J of iterations. The first inverse branch shift composes each shifted root coordinate array with a relative displacement of fixed-strip norm O(N^-1), while v changes by one-grid size (or the periodic lattice relabel). For an independent-date analytic Fourier series f, the exact monomial inequality

    ||e(k·(X+Δ))−e(k·X)||_(ρ') ≤ C N^-1 |k|_1
                                  exp[(ρ'+C/N)|k|_1]

holds with the total sum of absolute labels over all dates (because sup_j||Δ_j||=O(N^-1)). The fixed strip loss absorbs the factor |k| and gives

    ||f∘T_j^-1−f||_(ρ') ≤ C_J N^-1 ||f||_ρ.                 (3)

The v-variable shift is included by the same Fourier bound, or Cauchy on its fixed complex periodic parameter strip. The collision of centered representatives is innocuous because all physical mark expressions are periodic and the deck relabeling was built into the state permutation. This uses no estimate depending on the exponentially many roots or the number of dates; the Fourier weight already sums label magnitudes.

Starting R_0=1, define R_{a+1}=𝒟R_a. Since b_j has norm N^{o(1)}, each fixed iteration of (3) gives

    ||R_a||_(ρ_a) ≤ N^{-a+o(1)}                               (4)

for fixed a, uniformly in k,m,n and true translated branch arrays. Iterating the exact identity (2) yields

    Σ_ω C(ω)=Σ_ω C(ω) χ(ω) Σ_{a=0}^{J−1}R_a(ω)
                         + Σ_ω C(ω)R_J(ω).                  (5)

The last term is now paid by the actual signed marked-word estimate, NOT by unsigned absolute amplitudes. For each fixed k the two source translated root libraries are independent; expand the small analytic mark R_J on their joint independent date arrays into monomials. Each monomial factors into two actual translated graph words with the genuine ordinary guiding mark and real date characters. TRACE1521 together with the fixed pure guiding shifted-mark argument of f94ef517 gives signed absolute bound C N² ||R_J||_(ρ_J), uniformly full k grid; trace-norm vertical removal remains exponential, and the finitely many strip widths are fixed independent of N. This is exactly the inverse-coordinate logic of f94, applied to small relative increment/difference marks on the shifted roots, not to the full huge terminal phases. With N² choices of k and the usual Weyl depolarizing twirl prefactor 1/N, (4) gives remainder O(N^{3−J+o(1)}). For any fixed D choose J>D+4, yielding O_D(N^-D).

Thus the COMPLETE corrected opposite-Weyl twirl has the exact signed replacement

    (1/N) Σ_{k,X,Y} c_{m,k}(X)c_{n,−k}(Y)
     = (1/N) Σ_{k,X,Y} c_{m,k}(X)c_{n,−k}(Y)
          χ(D(k,X,Y)) [Σ_{a<J} R_a(k,X,Y)] + O_D(N^-D).    (6)

Every term retains the actual shifted branch coefficients, and its mark is supported softly near their stationary joining relation. This is a genuine collective nonstationary reduction. No pointwise stationary-phase remainder was multiplied by exponential unsigned half-density mass.

## 4. What is required for the critical signed evaluation

Equation (6) does not by itself evaluate the soft-contact sum. The exact local stationary join/split geometry of Half f19733 identifies the critical stationary phase and determinant with the actual joined target root; to conclude a full signed stationary expansion one must add a true relative stationary contour/Poisson argument on the finite branched Weyl sum, with an analytic remainder expressed on the split target arrays (so the marked signed transfer pays it). The contact polynomial avoids arbitrary nonanalytic singular inverses, and its fixed-strip norm is subpower, but its real exterior bound is only soft, not arbitrary inverse powers outside a chosen hard shrinking ball. The marked differential corrections R_a are retained, not dropped. A sharper tiny-strip soft mark or another analytic contact family could strengthen this localization if its signed word bound is proved with the required constants.

No arbitrary history marks have been inserted in (6). A small fixed analytic joint marker with uniformly controlled fixed-strip norm can be used as R_0 by the same proof. The actual shrinking first-entry histories have a different tiny-strip budget and require the separate variable marked recurrence, differential mark corrections and product comparison; this source does not silently substitute their norm. Literal W6 deck ratio is not dropped. The exceptional scalar mixed cubic, distinct joined M-orbit pair and native J2/Sine2 remain open.
