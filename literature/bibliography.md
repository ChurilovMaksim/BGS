# Bibliography and theorem-technology map

**7 October source qualification:** older descriptions of quantum-graph
all-correlation results as a rigorous BGS template are not imported as such.
The [exact color-one boundary audit](color_one_boundary_qualification_20261007.md)
requires completion of the specified bulk-only formula and leaves graph
universality itself undecided. No registered direct matrix theorem is retracted.

Only sources that constrain the active argument or its interpretation are
listed here. A citation is **not** a claim that its hypotheses have already
been verified for this project.

## Historical conjecture and conditional universality technology

O. Bohigas, M. J. Giannoni and C. Schmit, [*Characterization of Chaotic Quantum Spectra and Universality of Level Fluctuation Laws*](https://doi.org/10.1103/PhysRevLett.52.1), *Physical Review Letters* **52** (1984), 1–4. The original numerical spectral evidence concerns Sinai's billiard and the **orthogonal** random-matrix class. The specified frozen-map question in BGS is formulated with a **unitary** $\mathrm{Sine}_2$ benchmark after its own symmetry analysis. The historical paper is not a theorem asserting convergence for arbitrary chaotic systems.

P. Bourgade and J. Huang, [*Loop Equations Characterize Random Matrix Statistics*](https://arxiv.org/abs/2607.07617), arXiv:2607.07617 (2026). Their loop-hierarchy characterization supplies a possible conditional technology; it **does not** verify the approximate loop hierarchy, source estimates or unfolding for the unchanged deterministic propagator. The exact imported statement is separately pinned at `EXT-BH-2026` in [the dependency registry](external_dependencies.json). Neither a characterization theorem nor correct numerics closes the fixed-map trace obligation.

## Exponential independence for the frozen algebraic-time claims

S. A. Popescu, [*A simple and self-contained proof for the
Lindemann–Weierstrass theorem*, arXiv:2306.14352v2,
Theorem 3.2](https://arxiv.org/pdf/2306.14352). For **distinct algebraic**
numbers $\alpha_j$, the exponentials $e^{\alpha_j}$ are linearly
independent over the field of algebraic numbers. The precise theorem was
checked in its primary text on 24 September 2026. In
[`BGS-FM-008`](../mathematics/fixed-map/frozen_algebraic_spectral_simplicity.md)
and the algebraic-entry corollary of
[`BGS-FM-009`](../mathematics/fixed-map/frozen_common_antireversor_certificate.md),
this transfers a finite exponential-polynomial **identity** at nonzero
algebraic time into a global analytic identity. It gives no effective
lower bound, eigenvalue gap, or local spectral statistic. The dependency
and its exact scope are pinned in
[`external_dependencies.json`](external_dependencies.json).

For the **effective**, model-specific but submicroscopic
[`BGS-FM-011`](../mathematics/fixed-map/frozen_effective_gap_floor.md), see D. Roy,
[*Une version effective du théorème de Lindemann–Weierstrass par des
méthodes d'indépendance algébrique*, arXiv:1607.00579v1,
Theorem 1.1](https://arxiv.org/pdf/1607.00579v1.pdf). The algebraic
exponent and integer-polynomial hypotheses and exact constants were
checked against the primary text on 24 September 2026. The project
separately proves the needed discriminant is a nonzero
integer-polynomial specialization with the stated height bounds;
Roy's theorem alone does not give microscopic statistics.

## Haar power-map reference for resonant blocks

For the prime-resonant block reference, see Eric M. Rains,
[*Images of eigenvalue distributions under power maps*](https://arxiv.org/pdf/math/0008079v1),
Theorem 1.3 (prior Haar power-map law), and the
[exact source mapping](prime_resonant_sources.md). It describes the
reference power $V^{d_p}$ and supplies no deterministic cancellation.

## Universal energy floor for pair Abel sums

Henry Cohn and Abhinav Kumar,
[*Universally optimal distribution of points on spheres*, arXiv:math/0607446v2,
Theorem 1.2](https://arxiv.org/abs/math/0607446v2), *Journal of the American
Mathematical Society* 20 (2007), 99--148. The theorem says sharp spherical
configurations minimize energy for completely monotone functions of squared
chord distance; on $S^1$ this includes every regular $N$-gon. The application
in [`BGS-TRACE-007`](../mathematics/fixed-map/fixed_map_resolvent_frontier.md) uses
$f_q(r)=(1-q^2)/((1-q)^2+qr)$ and the Poisson expansion. It proves a sharp
universal lower floor for the pair Abel sum, not the CUE limit for the frozen
map. The primary arXiv version and Theorem 1.2 were checked on 25 September
2026; the exact dependency and notation mapping are pinned in
[`external_dependencies.json`](external_dependencies.json).

## Small CUE gaps and singular reference statistics

The singular reference energy studied in
[BGS-CUE-001](../mathematics/spectral-obstructions/cue_singular_energy.md)
uses G. Ben Arous and P. Bourgade,
[*Extreme gaps between eigenvalues of random matrices*,
Theorem 1.1](https://math.nyu.edu/~bourgade/papers/ExtremeGaps.pdf),
*Annals of Probability* **41** (2013), 2648--2681,
DOI:10.1214/11-AOP710. This supplies a Poisson limit for
**Haar CUE** gaps of size \(N^{-4/3}\), not a singular-energy
sum or fixed deterministic-map limit. The exact normalization,
seam restriction, comparison with smooth pair-statistics work,
and priority limitation are in
[the source check](cue_singular_energy_sources.md).

## Thermodynamic formalism for the nonlinear frozen map

The classical bracket-pressure application in
[`BGS-FM-006`](../mathematics/fixed-map/nonlinear_bracket_pressure.md) uses Pesin's
entropy formula (1977, Theorem 5.1), Ruelle's entropy inequality (1978,
Theorem 2), and the Gibbs, pressure-analyticity, variance and convexity
results in Parry--Pollicott (1990, Appendix III, Chapters 2--4).
Exact published-source locators and the notation mapping are in
[`external_dependencies.json`](external_dependencies.json). The
two-endpoint cylinder comparison and the model-specific variance are project
derivations; these sources do not give a fixed-strength Heisenberg-time
joint-trace theorem or establish the application's priority.

## Arithmetic quantum cat maps

1. P. Kurlberg and Z. Rudnick, **Value distribution for eigenfunctions of desymmetrized quantum maps**, arXiv:math-ph/0101008 (2001). Split-prime Hecke-eigenfunction value distributions; not an eigenphase-spacing theorem.
2. P. Kurlberg and Z. Rudnick, **On the distribution of matrix elements for the quantum cat map**, *Annals of Mathematics* **161** (2005), 489--507, DOI `10.4007/annals.2005.161.489`. Matrix-element fluctuations and moment calculations.
3. P. Kurlberg, L. Rosenzweig and Z. Rudnick, **Matrix elements for the quantum cat map: fluctuations in short windows**, arXiv:math/0701685 (2007). Shrinking eigenphase windows for sums of matrix coefficients, not microscopic eigenvalue correlations.
4. L. Rosenzweig, **On the fluctuations of matrix elements of the quantum cat map**, arXiv:0909.1410 (2009).
5. S. Gurevich and R. Hadani, **Proof of the Kurlberg--Rudnick rate conjecture**, *Annals of Mathematics* **174** (2011), 1--54, DOI `10.4007/annals.2011.174.1.1`.
6. S. Dyatlov and M. Jézéquel, **Semiclassical Measures for Higher-Dimensional Quantum Cat Maps**, *Annales Henri Poincaré* **25** (2024), 1545--1605, DOI `10.1007/s00023-023-01309-x`. Delocalization/support restrictions for eigenfunctions/semiclassical measures; not a local eigenphase-statistics theorem.
7. P. Kurlberg, A. Ostafe, Z. Rudnick and I. E. Shparlinski, **On Quantum Ergodicity for Higher Dimensional Cat Maps**, *Communications in Mathematical Physics* **406**, 174 (2025), DOI `10.1007/s00220-025-05350-1`.
8. S. Bhakta and I. E. Shparlinski, **On quantum ergodicity for higher-dimensional cat maps modulo prime powers**, *Bulletin of the London Mathematical Society* **58** (2026), DOI `10.1112/blms.70300`.

Items 1--8 concern eigenfunctions, matrix elements, delocalization or quantum
ergodicity. None supplies the microscopic GOE/GUE eigenphase law needed to
close BGS for the present family.

## Spectral-spacing evidence and rigorous model-class BGS results

9. A. Gamburd, J. Lafferty and D. Rockmore, **Eigenvalue spacings for quantized cat maps**, *Journal of Physics A* **36** (2003), 3487--3499, DOI `10.1088/0305-4470/36/12/336`.
10. Z. Pluhař and H. A. Weidenmüller, **Universal Quantum Graphs**, *Physical Review Letters* **112** (2014), 144102, DOI `10.1103/PhysRevLett.112.144102`. The published [abstract](https://doi.org/10.1103/PhysRevLett.112.144102) **claims a proof** of all-correlation GOE universality for time-reversal-invariant mixing quantum graphs. That is the **authors' claim**, not an independently certified conclusion of this repository.
11. Z. Pluhař and H. A. Weidenmüller, **Quantum graphs and random-matrix theory**, *Journal of Physics A* **48** (2015), 275102, DOI `10.1088/1751-8113/48/27/275102`. The [authors' abstract](https://arxiv.org/abs/1407.1148) describes an all-$(P,Q)$ generating-function comparison for connected graphs with incommensurate lengths, a classical Perron--Frobenius gap and exclusions for special bound states.

Item 9 reports spectral-spacing evidence, not a general local-law theorem.
Items 10--11 demonstrate that **claimed rigorous model-class routes exist**
in the literature; they neither imply a theorem for all chaotic systems nor
settle the fixed torus-map problem here. The [7 October primary-source
qualification](color_one_boundary_qualification_20261007.md) identifies a
specific color-one bulk-versus-boundary completion defect that this project
has not resolved in the complete supersymmetric graph derivation. It does
**not** establish that the published graph conclusions are false. For
review purposes distinguish the publications' asserted results, their
hypotheses and the narrower level of proof independently checked here.

## Cyclotomic/cotangent rigidity used by the mixed term

12. S. Chowla, **The nonexistence of nontrivial linear relations between the roots of a certain irreducible equation**, *Journal of Number Theory* **2** (1970), 120--123, DOI `10.1016/0022-314X(70)90012-0`.
13. K. Wang, **On a theorem of S. Chowla**, *Journal of Number Theory* **15** (1982), 1--4, DOI `10.1016/0022-314X(82)90078-6`.

Wang states Chowla's prime theorem explicitly as Theorem A: for prime `K`, the
`(K-1)/2` real numbers

```text
cot(pi*a/K), 1 <= a <= (K-1)/2,
```

are linearly independent over `Q`. This is the exact external input used in
`mathematics/cayley-arithmetic/cayley_additive_energy.md`; Wang also extends the statement to
more general moduli and derivatives of cotangent. The DOI/title metadata for
both papers was independently resolved during the 2026-09-04 audit.

On September 9, Wang's Theorem A was checked directly in the
[author-posted article](https://www.researchgate.net/profile/Kai-Wang-227/publication/256257948_On_a_theorem_of_S_Chowla/links/5c423968a6fdccd6b5b7dd15/On-a-theorem-of-S-Chowla.pdf).
The same independence input classifies weighted Cayley relations of every
fixed length in `mathematics/cayley-arithmetic/cayley_trace_gaussian_limit.md`. That note proves
a full-trace Gaussian limit in its stated sparse regimes; no priority claim
is based on this source check.

## Fibonacci/Lucas divisibility and resultant structure

14. R. D. Carmichael, **On the Numerical Factors of the Arithmetic Forms α^n ± β^n**, *Annals of Mathematics* **15** (1913--1914). The original article was published in two consecutive JSTOR records, pp. 30--48 (DOI `10.2307/1967797`) and pp. 49--70 (DOI `10.2307/1967798`); later literature commonly cites the combined pp. 30--70 work.
15. M. Yabuta, **A Simple Proof of Carmichael's Theorem on Primitive Divisors**, *The Fibonacci Quarterly* **39** (2001), 439--443, DOI `10.1080/00150517.2001.12428701`.
16. Y. Bilu, G. Hanrot and P. M. Voutier, **Existence of primitive divisors of Lucas and Lehmer numbers**, *Journal für die reine und angewandte Mathematik* **539** (2001), 75--122, DOI `10.1515/crll.2001.080`.
17. T. M. Apostol, **Resultants of cyclotomic polynomials**, *Proceedings of the American Mathematical Society* **24** (1970), 457--462, DOI `10.1090/S0002-9939-1970-0251010-X`.
18. M. Baker, **Reciprocity via Reciprocants**, *The American Mathematical Monthly* **132** (2025), 303--315, DOI `10.1080/00029890.2024.2439819` (arXiv:2309.02512).

The load-bearing primitive-divisor input in
`mathematics/cayley-arithmetic/fibonacci_ratio_energy_proof.md` is Yabuta's Theorem 3: the
`n`-th Fibonacci term has a primitive divisor for
`n notin {1,2,6,12}`. In particular every `F_n` with `n>12` has a prime divisor
that divides no earlier positive Fibonacci number. This exact formulation was
read from the paper during the 2026-09-04 audit, rather than inferred from a
bibliographic snippet. Carmichael is retained for historical attribution;
Yabuta is the publication-grade theorem locator used by the proof.

Bilu--Hanrot--Voutier is a much broader primitive-divisor theorem for
Lucas/Lehmer sequences and is useful for possible extensions to other slices;
it is not needed to strengthen the Fibonacci special case. Apostol is standard
background for cyclotomic resultants. Baker proves a general square-root
phenomenon for resultants of even-degree reciprocal polynomials; this is close
prior art for the square structure, while the project's `K^3 M^2` theorem is
proved directly from the specific twisted reciprocity and the maximal real
cyclotomic subfield.

A bounded 2026-09-04 literature search checked cyclotomic-resultant,
reciprocal-resultant and generalized-Fibonacci-resultant terminology and nearby
citation chains. No checked source was found stating the exact project identity

```text
Res(Phi_K, X^2+3X+1)=F_K^2
```

in this collision context, nor the exact additive-energy theorem for
`{+-L_n/F_n}`. These are therefore described only as **apparently new within
the recorded search scope**, not as global novelty claims; failure to find a
source is not proof that an identity has never appeared elsewhere.

## Direct Cayley energy and finite-field incidence bounds

19. S. Makarychev and I. Vyugin, **Solutions of Polynomial Equations in Subgroups of $\mathbb F_p^*$**, *Arnold Mathematical Journal* **5** (2019), 105--121, DOI `10.1007/s40598-019-00112-z`. The load-bearing pointwise subgroup-curve estimate used in `mathematics/cayley-arithmetic/cayley_direct_energy.md` is the predecessor Theorem 2 in I. Vyugin and S. Makarychev, arXiv:1504.01354v2 (24 Sep 2015): for an absolutely irreducible bivariate polynomial of bidegree `(m,n)` with `P(0,0)!=0` and `deg P(x,0)>=1`, and `100(mn)^(3/2)<|G|<p^(3/4)/3`, a single product-coset fiber contains at most `16 m n^2(m+n)|G|^(2/3)` points. The inequality `deg P(x,0)>=1` was checked visually in the source PDF because text extraction can lose the equality bar. The 2019 journal paper is the later publication and separately verified bibliographically; theorem numbering is not assumed to be unchanged.
20. S. Macourt, I. D. Shkredov and I. E. Shparlinski, **Multiplicative Energy of Shifted Subgroups and Bounds On Exponential Sums with Trinomials in Finite Fields**, *Canadian Journal of Mathematics* **70** (2018), 1319--1338, DOI `10.4153/CJM-2017-044-2`. Corollary 4.1 gives a near-quadratic bound `E_x(G+lambda)-|G|^4/p << |G|^2 log|G|` in the small-subgroup range; this is relevant to the exact shifted-product reformulation in `mathematics/cayley-arithmetic/cayley_centered_energy.md` but does not by itself bound the moving distinguished product classes needed for Cayley additive energy.
21. M. Rudnev and J. Wheeler, **On incidence bounds with Möbius hyperbolae in positive characteristic**, *Finite Fields and Their Applications* **78** (2022), 101978, DOI `10.1016/j.ffa.2021.101978` (arXiv:2104.10534). Provides quantitative incidence and rich-Möbius-hyperbola technology. The current audit did not find a lossless specialization yielding the desired near-quadratic centered Cayley energy; generic use remains weaker than the active target.

All three DOI/title records above were independently resolved on 2026-09-04 and no retraction was reported. For item 19, the exact load-bearing hypothesis was additionally checked in the primary PDF rather than inferred from metadata or a search snippet.

## Dedekind sums and ratio-orbit separation

22. S. Jabuka, S. Robins and X. Wang, **When are two Dedekind sums equal?**, *International Journal of Number Theory* **7** (2011), 2197--2202, DOI `10.1142/S1793042111005088` (arXiv:1103.0370).

The ratio-orbit theorem in `mathematics/cayley-arithmetic/cayley_ratio_orbit_factorization.md`
uses the prime-modulus consequence of the necessary equality criterion proved
in this paper: if `K` is prime and `s(r,K)=s(s,K)`, then

```text
(r-s)(rs-1)==0 (mod K),
```

so the two residues are equal or inverse. The converse follows from the
standard symmetries of Dedekind sums. This is exactly what is needed to prove
that the coefficient `b_r` separates the ratio classes `{r,r^(-1)}` and hence
that `deg(P_s-P_r)=m-1` for distinct classes.

## Trace functions and quantitative sheaf theory

23. É. Fouvry, E. Kowalski and P. Michel, **Counting sheaves using spherical codes**, *Mathematical Research Letters* **20** (2013), 305--323, DOI `10.4310/MRL.2013.V20.N2.A8` (arXiv:1210.0851v5, 17 August 2013). Lemma 3.5 is the source-exact quasi-orthogonality statement used by the corrected off/off theorem: for geometrically irreducible, pointwise weight-zero sheaves of bounded conductor on a common lisse open and not geometrically isomorphic, the normalized complete trace correlation is `O(|k|^(-1/2))`. Its proof is Grothendieck--Lefschetz + Schur + Deligne RH + a Grothendieck--Ogg--Shafarevich cohomology bound.
24. É. Fouvry, E. Kowalski and P. Michel, **A study in sums of products**, *Philosophical Transactions of the Royal Society A* **373** (2015), DOI `10.1098/rsta.2014.0309`.
25. É. Fouvry, E. Kowalski, P. Michel, C. S. Raju, J. Rivat and K. Soundararajan, **On short sums of trace functions**, *Annales de l'Institut Fourier* **67** (2017), DOI `10.5802/aif.3087`.
26. W. Sawin, A. Forey, J. Fresán and E. Kowalski, **Quantitative sheaf theory**, *Journal of the American Mathematical Society* **36** (2023), 653--726, DOI `10.1090/jams/1008`.

Item 23 is now the primary theorem locator for the pairwise trace correlation in
`mathematics/cayley-arithmetic/offoff_elliptic_spike_theorem.md`.  The printed lemma is stated for
sheaves primitive on a common open set.  Our parameter classes have moving bad
points, so the project uses the lemma's proof on the intersection of their good
opens: Schur removes `H_c^2` for non-isomorphic geometric representations,
Deligne bounds `H_c^1` at square-root scale, and fixed rank/conductor plus only
boundedly many deleted points give a uniform cohomology dimension.  This avoids
silently applying a stronger statement than the source proves.

Items 24--26 provide broader trace-function technology.  For the centered
Cayley problem, the exact Fourier decomposition produces a family of
Kummer/Artin--Schreier transforms `T_chi(q)`; a useful trace-function argument
must exploit cancellation jointly across the annihilator-character family,
because termwise square-root bounds do not close the required fourth moment.

## Elliptic families, monodromy and Sato--Tate

27. A. Bandini, I. Longhi and S. Vigni, **Torsion points on elliptic curves over function fields and a theorem of Igusa**, *Expositiones Mathematicae* **27** (2009), no. 3, 175--209, DOI `10.1016/j.exmath.2008.06.001` (arXiv:0804.1425). Theorem 1.3 / Theorem 3.23 gives Igusa's open-image theorem for non-isotrivial elliptic curves over global function fields; Theorem 2.22 separately records irreducibility of `V_l(E)` for every `l!=p` in their setup. This is the monodromy source used after the project's explicit non-isotriviality check.
28. P. Michel, **Rang moyen de familles de courbes elliptiques et lois de Sato--Tate**, *Monatshefte für Mathematik* **120** (1995), 127--136.
29. Yu. G. Zarhin, **Homomorphisms of abelian varieties over geometric fields of finite characteristic**, *Journal of the Institute of Mathematics of Jussieu* **12** (2013), 225--236, DOI `10.1017/S1474748012000655` (arXiv:1012.5083).
30. B. Grove and H. Saad, **Hypergeometric distributions and joint families of elliptic curves**, *Research in the Mathematical Sciences* **12**, 74 (2025), DOI `10.1007/s40687-025-00554-2`.

The corrected off/off theorem no longer needs a separate classification of all
function-field isogenies.  Its exact finite singular-support polynomial recovers
the family parameter up to the already-known involution, which is sufficient to
classify geometric isomorphisms of the middle-extension sheaves inside the
family.  Bandini--Longhi--Vigni then supplies the irreducibility/open-image
input, and Fouvry--Kowalski--Michel supplies the source-exact trace-correlation
argument.  Michel, Zarhin and Grove--Saad remain useful context and templates,
but are not invoked as black-box replacements for those checks.

## Prime distribution input for the double-averaged mixed theorem

31. E. Bombieri, **On the large sieve**, *Mathematika* **12** (1965), 201--225, DOI `10.1112/S0025579300005313`.
32. H. Iwaniec and E. Kowalski, **Analytic Number Theory**, American Mathematical Society Colloquium Publications **53** (2004), DOI `10.1090/coll/053`.

The only load-bearing use of these sources in the current project is the
classical Bombieri--Vinogradov theorem for primes in arithmetic progressions,
used in `mathematics/cayley-arithmetic/cayley_jacobi_trace_average.md` to count the two-parameter
dyadic family of split designs after averaging over the prime modulus `K`.
The exact form used is Iwaniec--Kowalski, Theorem 17.1: for every fixed error
power, the sum over moduli up to `x^(1/2)` with a sufficient logarithmic saving
of the maximal progression error is `O(x log^(-A-1)x)`.  For every fixed
`theta<1/2`, the dyadic moduli `K asymp X^theta` eventually lie in this range at
both endpoints `X` and `X/2`.  The ordinary prime number theorem and partial
summation then give the dyadic main term.  No pointwise prime number theorem for
an individual varying modulus is assumed, and no Bombieri--Vinogradov input is
used in the pointwise `K^(8/3)` Cayley theorem.

Bombieri's DOI/title record and the Iwaniec--Kowalski book DOI were independently
resolved on 2026-09-04.  A secondary source was used only as a theorem locator
for the exact Iwaniec--Kowalski theorem number; the mathematical statement was
cross-checked against standard Bombieri--Vinogradov formulations.

## Citation discipline

Any publication-grade use of an external theorem must cite the exact
theorem/corollary and verify its assumptions in the notation of this project.
Abstract-level similarity, nonconstant `j`, a search snippet or a successful
finite computation is not enough.  When a printed theorem is stated under a
slightly narrower common-open hypothesis than the project family, the project
must either reduce to that hypothesis explicitly or reproduce the short proof
with the common-good-open modification, as done for Fouvry--Kowalski--Michel
Lemma 3.5 in the corrected off/off theorem.


## Source checks — 8 September 2026

**Pietro Corvaja and Umberto Zannier, *Greatest common divisors of u−1, v−1 in positive characteristic and rational points on curves over finite fields*, JEMS 15 (2013), 1927–1942**,
[DOI 10.4171/JEMS/409, publisher PDF](https://ems.press/doi/pdf/10.4171/JEMS/409).
Theorem 2 (p. 1929) and Corollary 2 (p. 1930) were read directly.
For the smooth Cayley curve, the coordinate degrees are two, the four boundary
points give chi=4, and independent boundary valuations exclude a translated
subtorus. Substituting m1=m2=K and d1=d2=2 gives exactly
max(3*cuberoot(32)*K^(2/3),48*K^2/p). Odd characteristic ensures separability;
K divides p-1. This verifies the external implication in
`cayley_curve_uniform.md`. It is an application of a known theorem, with no
priority claim for the specialization. No local source copy was retained.

**Kieler–Fritzsch–Bäcker, Semiclassical foundation of universality in chaotic
quantum circuits**, [arXiv:2605.27052v1](https://arxiv.org/html/2605.27052v1).
Read the trace-formula and range-of-validity discussion around equations
(3), (11) and the subsequent resummation paragraph. The requested version URL
labels v1; its rendered author date is August 24, 2026, so metadata should be
rechecked before publication citation. The argument uses stationary phase and
explicitly conjectures the resummed Heisenberg-scale formula. It does not
supply this project's uniform joint-trace comparison. Classification: adjacent
semiclassical work, not an imported proof of the missing implication.
No local source copy was retained.

Search scope: web queries for BGS, rigorous spectral statistics and
band-limited Schwartz correlation extension on September 8, 2026. The two
internal extensions in this pass are self-contained; this bounded search does
not establish their global novelty.


## Recovery clarification, 20 September 2026

For the elliptic off/off proof, BLV arXiv:0804.1425v2 Theorems 1.3--1.4
supply arithmetic openness; Lemma 4.1 supplies the commutator congruence
subgroup inclusion used to pass to geometric irreducibility. Its proof is
sketched by reference. FKM arXiv:1210.0851v5 Lemma 3.5 and its proof were
checked for the common smooth open; v1 was unavailable in this pass. In
that paper purity of a middle extension is defined on its lisse locus.
The explicit singular-stalk wording in the recovered proof makes that
convention transparent. These are source-dependent clarifications, not
new monodromy or quasi-orthogonality theorems. See
[recovery audit](../archive/record/recovery_audit_20260920.md).

## Quadratic-noise continuation sources (29 September 2026)

- P. J. Forrester, *Some exact correlations in the Dyson Brownian motion model for transitions to the CUE*, Physica A 223 (1996), 365–390, [arXiv:chao-dyn/9603010v1](https://arxiv.org/html/chao-dyn/9603010v1).
- F. Faure, *Semi-classical formula beyond the Ehrenfest time in quantum chaos. (I) Trace formula*, Ann. Inst. Fourier 57 (2007), 2525–2599, [arXiv:nlin/0610004v2](https://arxiv.org/html/nlin/0610004v2).

Exact locators and the conditional odd-dimensional application are recorded
in [the source review](quadratic_noise_sources_20260929.md).

## Möbius geometry background

B. Chen, J. R. Engelbrecht and R. Mirollo, *Hyperbolic Geometry of Kuramoto
Oscillator Networks*, [arXiv:1707.00713v1](https://arxiv.org/abs/1707.00713v1),
DOI:10.1088/1751-8121/aa7e39. Credited background for common Möbius
first-harmonic motion. Only abstract/metadata inspected in this continuation;
the local centering facts used in FLOW-009 are proved directly.

## Heisenberg-note source audit (30 September 2026)

- A. Cohen, *Fractal uncertainty for discrete two-dimensional Cantor sets*,
  Analysis & PDE 18 (2025), 743--772; arXiv:2206.14131v3.
- F. Faure and M. Tsujii, *Prequantum transfer operator for symplectic
  Anosov diffeomorphism*, arXiv:1206.0282v2 (2013).
- L. Jin, A. Zhang and H. Zhang, *Anisotropic 2D FUP and quantum open
  baker's map*, arXiv:2606.23160v1 (2026).

Exact theorem locators and the restrictions on their use are recorded in
[the source audit](heisenberg_note_sources.md). Only Cohen is a new
load-bearing ideal-model dependency; no general BGS theorem is imported.

## Signed Heisenberg source audit (30 September 2026)

Persi Diaconis and Steven N. Evans, *Linear functionals of eigenvalues of
random matrices*, Transactions of the AMS 353 (2001), 2615--2633,
DOI `10.1090/S0002-9947-01-02800-8`, Theorem 2.1(a), author-hosted
Berkeley PDF printed pp. 3--4. EXT-DE-2001 is used only within its
corrected weighted-degree bound for the low-band CUE cubic variance.
The [source audit](signed_heisenberg_sources.md) also credits Prange's
prior non-self-averaging warning. No source gives actual-map cancellation.


## Registered-dependency metadata audit, 6 October 2026

All 28 registered load-bearing references were covered by a fresh metadata
pass. The [cached observations and exact dependency impact sets](../archive/evidence/source_metadata/registry_metadata_20261006.json)
separate identity, version/date, locator and application coverage. Source
identifiers and hashes are retained; copyrighted article texts are not
redistributed. Historical theorem-check dates above are preserved.

The registry previously attached the wrong title to Corvaja–Zannier DOI
10.4171/JEMS/409 (a prose mention of the same article recorded in the
8 September 2026 source check above, not a separate bibliographic
entry) and to Fouvry–Kowalski–Michel arXiv:1210.0851v5. The
identifiers and mathematical locators were correct and are retained. FKM's
v5 is dated 17 August **2013**; the stable key `EXT-FKM-2014` is an opaque
legacy identifier, not a publication-year claim. Its Lemma 3.5 is on PDF
p. 9 and requires the common-open qualification described above.

Additional distinctions found in this pass:

- Cohen's arXiv v3 title uses **2D**, whereas the publisher-deposited DOI
  title uses **two-dimensional**. These are authenticated title variants.
- Exact version PDFs for Lemoine v3 and Erbar–Huesmann–Leblé v1 were now
  retrieved and hashed; earlier reports of unavailable version URLs remain
  historical, not current access limitations.
- The Parry–Pollicott publisher scan retrieved in this pass has a digitization
  cover. Its physical PDF page numbers are one higher than the older
  cover-excluding offsets. Printed pages and result numbers take precedence.
- Iwaniec–Kowalski's title/authors/DOI were checked against publisher-deposited
  registration metadata. The primary Theorem 17.1 text was not available
  in this pass, so the exact theorem check remains unverified here.
- Pesin's primary Math-Net landing page verifies bibliographic identity,
  but the PDF was inaccessible in this pass; Theorem 5.1 was not reread.
- The Diaconis–Evans author PDF and weighted-degree hypothesis were read.
  Its Berkeley landing page has a conflicting journal citation, while the
  DOI resolver was blocked and registration lookup rate-limited. This pass
  does not certify that publication crosswalk.

Run `python3 computations/verification/bibliographic_metadata_audit.py --self-test`.
This offline check detects changes to the reviewed title, authors, identifier,
version or locator and verifies complete registered-reference coverage.
A PASS certifies agreement with cached review data, **not** theorem applicability.
An altered cache must receive explicit source review; automatic regeneration
from the registry would destroy the independence of this check. The wider
context bibliography is not exhaustively recertified by this 28-reference pass.


## Returns/Pell registration and application-review integration, 6 October 2026

The initial 28-reference pass was not an exhaustive external-dependency audit
of the return corpus. Six previously omitted sources are now registered,
bringing the role-qualified registry to **34** entries. Roles are explicit:
a proof input, an internally reproved standard identity, and attribution
are different kinds of support. No attribution is silently promoted to a
black-box proof dependency.

- Guy Cohen, Jean-Pierre Conze, *Central limit theorem for commutative semigroups of toral endomorphisms*, [arXiv:1304.4556v2](https://arxiv.org/abs/1304.4556v2). arXiv:1304.4556v2 (2013-05-16). Theorem 2.18, printed pp.23–24; AC0 definition p.16; degenerate-limit footnote 3. Role: `proof_input`. Hyperbolic A transpose on the two-torus is totally ergodic; real mean-zero F4-finite symbol belongs to AC0; intervals form a Folner sequence. Gives qualitative Haar CLT, no periodic-point comparison or rate.
- Michael A. Dritschel, James Rovnyak, *The operator Fejer-Riesz theorem*, [arXiv:0903.3639v1](https://arxiv.org/abs/0903.3639v1). arXiv:0903.3639v1 (2009-03-21). Section 1 scalar Fejer–Riesz theorem, printed p.2. Role: `proof_input_with_internal_reproof`. Strictly positive scalar finite Laurent polynomial factors as modulus square of polynomial of the same degree. Real coefficient choice follows from the project conjugate root argument.
- Aldo Procacci, Sergio A. Yuhjtman, *Convergence of Mayer and Virial expansions and the Penrose tree-graph identity*, [arXiv:1508.07379v1](https://arxiv.org/abs/1508.07379v1). arXiv:1508.07379v1 (2015-08-28). Proposition 1 (Penrose tree-graph identity), printed pp.5–6. Role: `attribution_with_internal_reproof`. Arbitrary complex h(edge); take h=1+f, with |h|<=1. Source identity is algebraic; project tree majorant separately supplies convergence/nonvanishing and countable-species passage.
- Nizar Demni, *Lagrange inversion formula, Laguerre polynomials and the free unitary Brownian motion*, [arXiv:1606.03755v3](https://arxiv.org/abs/1606.03755v3). arXiv:1606.03755v3 (2016-06-21). Equation (1), printed p.1. Role: `law_identification`. Set source k=m and source t=tau^2; Fourier moments e^(-mt/2)L_(m-1)^(1)(mt)/m identify the free unitary Brownian marginal. Arithmetic computation R18–R19 is internal.
- Nizar Demni, Taoufik Hmidi, *Spectral distribution of the free unitary Brownian motion: another approach*, [arXiv:1103.4693v1](https://arxiv.org/abs/1103.4693v1). arXiv:1103.4693v1 (2011-03-24). Section 1 printed pp.1–2; Sections 4–5, endpoint computation pp.9–10. Role: `proof_input_for_comparison_application`. For 0<t<4 convert radian support |theta|<=sqrt(t(4-t))/2+arccos(1-t/2) to normalized circle. Complement Haar measure is 1-b(t)/pi. Local intensity theorem is internal.
- Guillaume Cébron, Patrick Oliveira Santos, Pierre Youssef, *Graphon-Theoretic Approach to Central Limit Theorems for epsilon-Independence*, [arXiv:2411.13062v2](https://arxiv.org/abs/2411.13062v2). arXiv:2411.13062v2 (2024-11-29). Theorem 1.1, Section 2; Proposition 2.6; Sections 4–5. Role: `attribution_not_arithmetic_proof_input`. Graphon crossing-pair moments are prior. No finite epsilon-independence hypothesis is claimed for Weyl arrays. Proposition 2.6 requires sup|w|<1 and does not establish a density for indicator w_beta at beta<1/2.

Soshnikov's existing `EXT-SOSH-2000` entry now also records the sine-process
ergodicity use in `returns/return_trace_obstruction.md`; no duplicate source ID was
created. The documented internal prerequisite of RET-001 is RET-002.

Independent corpus reviews expand four application checks in the cached
ledger: the KLZF finite full-Brownian kernel normalization and distinct-start
hypotheses; Soshnikov's spatial sine-process ergodicity; Popescu's algebraic-time
independence application; and Roy's repaired scaled-norm/effective-gap
application. Each record pins the review provenance and its limitations.
These checks neither import the downstream analytic limit from a finite
kernel formula nor assert deterministic noise removal.

Exact-title and simpler-author Library searches did not locate the missing
Iwaniec–Kowalski or Pesin primary text. Kowalski's accessible 61-page
exponential-sums excerpt does not contain Theorem 17.1, and Pesin's selected
publications/surveys pages did not yield the exact 1977 article. Those two
exact-theorem leaves remain explicitly unverified in this pass.

The expanded offline guard now also pins dependency roles, mappings,
project-source lists and supplemental uses. It passes **308 mutation tests**
for the 34-entry cache. This validates metadata/role consistency, not the
truth of every mathematical dependency.

- Karol Życzkowski and Hans-Jürgen Sommers, *Truncations of random unitary matrices*, [arXiv:chao-dyn/9910032v3](https://arxiv.org/abs/chao-dyn/9910032v3), [journal DOI](https://doi.org/10.1088/0305-4470/33/10/307). Section V, equations (16)–(17), for the Haar comparison only.

- Valentino Badalucco and Leonardo Franchi, *Fractal uncertainty principle over Q_p*, [arXiv:2607.11534v3](https://arxiv.org/abs/2607.11534v3), Definition 1.3, Theorem 1.4 and Lemma 3.1. Finite porous Fourier theorem, used only within the exact native projected and transported blocks.

- Semyon Dyatlov, *An introduction to fractal uncertainty principle*, [arXiv:1903.02599v2](https://arxiv.org/abs/1903.02599v2), [DOI](https://doi.org/10.1063/1.5094903), Definition 2.7 and Theorem 2.19. General-phase real porous uncertainty used for exact local nonlinear WKB charts.

- Jürgen Moser, *The analytic invariants of an area-preserving mapping near a hyperbolic fixed point*, [DOI](https://doi.org/10.1002/cpa.3160090404), 1956; and C. L. Siegel and J. Moser, *Lectures on Celestial Mechanics*, [Springer DOI](https://doi.org/10.1007/978-3-642-87284-6), Section 23. Convergent hyperbolic saddle normal form used locally; primary textbook convergence and elementary symplectic correction checked.

- Ian Melbourne and Matthew Nicol, *A vector-valued almost sure invariance principle for hyperbolic dynamical systems*, [DOI](https://doi.org/10.1214/08-AOP410), Ann. Probab. 37 (2009), 478–505. Primary theorem 1.3 and actual four-dimensional Hölder equilibrium application checked.

- David Ruelle, *A measure associated with Axiom A attractors*, American Journal of Mathematics 98 (1976), 619–654. [Author primary PDF](https://www.ihes.fr/~ruelle/PUBLICATIONS/%5B46%5D.pdf#page=11), Theorem 1.5(f) and Remark 1.6(b′); actual invariant smooth area and connected mixing Anosov hypotheses checked.

- James A. Mingo, Piotr Śniady, Roland Speicher, *Second order freeness and fluctuations of random matrices: II. Unitary random matrices*, Adv. Math. 209 (2007), 212–240, [DOI](https://doi.org/10.1016/j.aim.2006.05.003), [primary arXiv](https://arxiv.org/abs/math/0405258v2). Theorem 3.15 and Definitions 2.5(3), 3.5; nonnative comparator only.

- Pietro Caputo, Thomas M. Liggett, Thomas Richthammer, *Proof of Aldous’ spectral gap conjecture*, J. Amer. Math. Soc. 23 (2010), 831–851, [DOI](https://doi.org/10.1090/S0894-0347-10-00659-4), [arXiv:0906.1238v4](https://arxiv.org/abs/0906.1238v4). Theorem 1.1, exclusion corollary (4.1); exact weighted stationary antisymmetric block only.


## Simultaneous noise and semiclassical resonance convergence (25 December 2026)

- S. Nonnenmacher, *Spectral properties of noisy classical and quantum propagators*, Nonlinearity 16 (2003), 1685–1713. DOI: 10.1088/0951-7715/16/5/309; arXiv:nlin/0301014. Theorem 1 treats fixed positive noise; concluding remarks, p. 1709, explicitly propose the scale epsilon = log(N)/N in the perturbed-cat discussion. The linear condition (26) is distinct. The particular numerical kick amplitude is not assumed to be within our smallness constants.
- F. Faure and N. Roy, *Ruelle–Pollicott resonances for real analytic hyperbolic maps*, Nonlinearity 19 (2006), 1233–1252. DOI: 10.1088/0951-7715/19/6/002; arXiv:nlin/0601010. Theorem 6 constructs a classical anisotropic trace-class transfer for small analytic 2-torus perturbations. Our proofs identify the Fourier correlation poles directly for their stated Hamiltonian-kick subclass; these two references give historical context, not an imported proof premise. No assertion of priority.

### Finite primitive permutation groups

- G. A. Jones, *Primitive permutation groups containing a cycle*, Bull. Aust. Math. Soc. 89 (2014), 159–165; DOI:10.1017/S000497271300049X; arXiv:1209.5169. Theorem 1.1 records the classical prime-cycle criterion for a primitive group to contain the alternating group. It is used only after the actual finite modular factor-degree witnesses establish primality, primitivity and cycle isolation at dimension 1681; no tower-level assertion follows.

### Uniform annular functional calculus (26 December 2026)

- C. Badea, B. Beckermann and M. Crouzeix, *Intersections of several disks of the Riemann sphere as K-spectral sets*, Commun. Pure Appl. Anal. 8 (2009), 37–54, DOI:10.3934/cpaa.2009.8.37; arXiv:0807.3136v2. Theorem 1.2 supplies the uniform symmetric-annulus bound for invertible one-mode weighted-packet multiplication operators in TRACE-1478. It does not supply a quantum spectral-statistics theorem.

### Finite phase discrepancy (26 December 2026)

- P. Erdős and P. Turán, *On a problem in the theory of uniform distribution. I*, Proc. Koninkl. Nederl. Akad. Wetensch. 51 (1948), 1146–1154; [primary PDF](https://users.renyi.hu/~p_erdos/1948-02.pdf). Theorem III gives the finite additive interval discrepancy used for the conditional periodic-root phase law in TRACE-1483; finite positive weights are treated by rational replication.

### Weighted nonbacktracking context (26 December 2026)

- C. Bordenave and B. Collins, *Eigenvalues of random lifts and polynomials of random permutation matrices*, Annals of Mathematics 190 (2019), 811–875. DOI:10.4007/annals.2019.190.3.3; [primary PDF](https://annals.math.princeton.edu/wp-content/uploads/annals-v190-n3-p03-s.pdf), printed p. 823, Proposition 9. Matrix-valued weighted nonbacktracking context; no use of random-lift conclusions in the deterministic unitary cell coefficient theorem.
- T. d'Orsi and L. Trevisan, *A Ihara-Bass Formula for Non-Boolean Matrices and Strong Refutations of Random CSPs*, arXiv:2204.10881v2, 14 May 2023, [primary text](https://arxiv.org/html/2204.10881v2), Section 3, Theorem 3.1. Different real-symmetric weighted matrix version, cited for established context. The project proves its own block edge factorization and dimension-free trace log estimates without importing this theorem.

## Elementary abelian deck sign circuit inverse: prior context

Domokos (2017), [arXiv:1602.06597v1](https://arxiv.org/abs/1602.06597v1), doi:10.1090/proc/13534, Thms 2.1, 3.10; Domokos (2023), [arXiv:2202.07002v3](https://arxiv.org/abs/2202.07002v3), doi:10.1112/blms.12722, Thm 1.3, Cor 9.2; Bandeira et al. (2023), [arXiv:1712.10163v4](https://arxiv.org/abs/1712.10163v4), doi:10.1016/j.acha.2023.06.001, Thm 4.1 and §4.3.3; Cahill, Iverson and Mixon (2024), [arXiv:2305.17241v3](https://arxiv.org/abs/2305.17241v3), doi:10.1016/j.acha.2024.101669, Thm 21. These prior results contextualize separating monomials, generic bispectrum/list recovery and the stabilizer obstruction, not load-bearing new imported proof identities. See [exact source qualification](elementary_abelian_deck_sources_20261227.md).

## Finite longest decreasing subsequence counting for linear-degree Haar moments

C. Schensted (1961), *Longest Increasing and Decreasing Subsequences*, Canadian Journal of Mathematics 13, 179–191, doi:10.4153/CJM-1961-015-3; [primary publisher PDF](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S0008414X00013146). Part I Lemma 3 (p.182) and Theorems 2–3 (pp.188–189) directly supply the finite distinct-permutation/tableau shape and LDS count for the reviewed TRACE1796 linear-degree Haar factorial comparison. No asymptotic longest-subsequence result is imported; see [scoped primary-source review](schensted-linear-haar-moment-source-attribution.md).

### Conditional cluster expansion

Daniel Ueltschi, *Cluster expansions and correlation functions*, Moscow Mathematical Journal 4 (2004), 511–522, [arXiv:math-ph/0304003v3](https://arxiv.org/abs/math-ph/0304003v3), Theorem 1 and equations (3), (4). The [primary-source application review](ueltschi_2004_cluster_expansion_sources_20261227.md) specifies the conditional model boundary.

## Native relative entropy, exact dimensions, Gibbs coding and protected arithmetic transport (28 December 2026)

- F. Ledrappier and L.-S. Young (1985), *The metric entropy of diffeomorphisms. Part II*, doi:10.2307/1971329, Theorem C′ and Corollary E′; L. Barreira, Y. Pesin, J. Schmeling (1999), *Dimension and product structure of hyperbolic measures*, doi:10.2307/121072, Main Theorem §3 part 2. These supply the exact two-sign exponent dimension formula in TRACE1889.
- D. Zeilberger and W. Zudilin (2020), doi:10.2140/moscow.2020.9.407, arXiv:1912.06345v2. The strict irrationality exponent upper bound yields proportional exponent-block visits for the actual protected action in TRACE1890, not normality or digit equidistribution.
- R. Bowen (1975), *Equilibrium States and the Ergodic Theory of Anosov Diffeomorphisms*, LNM 470, doi:10.1007/BFb0081279. Publisher identity/chapter range verified, original full theorem text not independently reached; the mathematical Gibbs/coding input in TRACE1888 and TRACE1892 is inherited from reviewed EXT-PP-1990, EXT-BOWEN-1970, and the internal source chain.

See the exact scoped external dependency registry and archived independent third-wave audits.

### Higher-rank numerical range

- C.-K. Li and N.-S. Sze, *Canonical forms, higher rank numerical ranges, totally isotropic subspaces, and matrix equations*, [arXiv:0706.1536v2](https://arxiv.org/abs/0706.1536v2), Theorems 2.2, 3.1. [Scoped application](li_sze_2008_higher_rank_numerical_range_sources_20261228.md).
