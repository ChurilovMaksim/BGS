# External theorem application supplement, 2026-12-28

Exact reviewed project snapshot ed4fa845d001aa4544bfd17ae31258e7d6db4a27. This is an application review, not a rederivation of published theorems. No source registry or sealed receipts changed. Companion snapshot.json pins project source/contract hashes and direct/transitive registry links. No critical consequence identified.

## EXT-BG-2008 — PASS scoped application

Bourgain–Gamburd, Ann. Math. 167 (2008), 625–642, https://annals.math.princeton.edu/wp-content/uploads/annals-v167-n2-p07.pdf, Theorem 1, printed 626 (PDF page 2); expansion and adjacency bound (1)–(2), pp625–626. Reductions of a fixed symmetric finite set of SL2(Z) elements generating a non-elementary subgroup have a uniform positive normalized Cayley gap. TRACE013 §§1–3: fixed S,V have determinant one; R=VS; hyperbolic S,R have traces 4,47, fixed-slope polynomials 2x²+2x−1 and 9x²−39x−19 with exact resultant −6551. Thus their disjoint fixed points yield at least four limit points. Distinct generators remain distinct at all sufficiently large primes. Regular-representation gap transfers to each nontrivial finite-group unitary irrep; even sector irreducibility is proved separately (Fourier/shear commutant). Laziness ensures positivity and halves the nonlazy gap. The theorem applies to the one/two-copy noninvariant subspaces, not deterministic-word universality; two-copy extra-phase calculation is project-side. No registered descendants.

## EXT-GAE-2007 — PASS scoped prior identity

Gross–Audenaert–Eisert, exact v2 https://arxiv.org/pdf/quant-ph/0611002v2, 13 May 2007, §III.B eq(20), Thm6 (PDF p6), §IV.C. Equation (20) equates fourth trace character mean to tensor-square character norm squared; Thm6 characterizes group 2-designs by that norm being two. TRACE013 twirl rank (5a)–(5b) is the correct prior application; project independently computes the class partition and trace of orthogonal twirl. GAE assumes genuine unitary representation; project chooses genuine Weil phases for character computation and conjugation is independently invariant under scalar phase changes. Higher orders are directly derived by the project and Schur–Weyl, not claimed as GAE Thm6. Clifford-design mechanism is prior; specific enlarged auxiliary channel and quantitative gap are reconstructed. No deterministic word or native universality claim. No registered descendants.

## EXT-BHV-2001 — PASS application from author manuscript; published pagination unpinned

Bilu–Hanrot–Voutier, DOI10.1515/crll.2001.080, J. reine angew. Math.539 (2001)75–122; authors' primary INRIA report RR3792 (Nov1999), HAL inria-00072867, indexed facsimile https://scispace.com/pdf/existence-of-primitive-divisors-of-lucas-and-lehmer-numbers-42oopgc0q5.pdf. §1 pp3–4 Lucas pair and primitive divisor definitions, Remark1.1; p7 Theorem1.4 (every n>30 totally nondefective); §§4–8 proof organization. Full author report text inspected; direct HAL download timed out and facsimile returned HTML, so no external binary SHA and no published printed-page assertion. The theorem agrees with publication abstract; source is author report, not mere secondary citation. No independent re-solving of BHV Thue equations.

TRACE219 §9.2: alpha=1+sqrt2,beta=1−sqrt2 integral roots of X²−2X−1, sum2/product−1 nonzero coprime, |alpha/beta|>1 so not root of unity, discriminant8. n=2m>30 yields primitive prime avoiding8 and all earlier U_j. U_(2m)=2h_m U_m forces odd p|h_m, while h_j|U_(2j) excludes j<m. Hence finite sets eventually fail. formalization/Bgs/LineIArith.lean primitive_dvd_nsw lines91–109 and finite_set_fails lines113–131 explicitly take weaker earlier-U avoidance as hypothesis; BHV supplies it. No BHV mechanization. No registered descendants.

## EXT-CARMICHAEL-1913 — PASS corroboration, exact locator

Carmichael, Ann. Math.(2)15, pp30–70, DOI10.2307/1967797. Original scanned volume https://upload.wikimedia.org/wikipedia/commons/e/ec/Annals_of_Mathematics_1913_-_1914-_Vol_15_%28IA_sim_annals-of-mathematics_1913-1914_15%29.pdf, printed pp61–62 §5. Theorem XXI supplies characteristic factors of F_n for real parameters excluding n=1,2,6 and listed exceptional indices (incl. odd prime dividing discriminant); XXII transfers F_n factors to D_n; XXIII gives characteristic factors of D_n except n=1,2,6 or n=12 for Fibonacci parameters. Distinguish characteristic factors from BHV modern primitive divisor definition: project only needs earlier-U avoidance, oddness follows independently from U_2=2. n=2m>=32 avoids all exceptions and real pair satisfies hypotheses. The direct S_n theorem XXIV p62 corroborates new prime support but is not required. Add locator in supplement, leave sealed registry untouched.

## EXT-DIRICHLET-1837 — PASS both direct applications

Dirichlet 1837, exact Ralf Stephan translation v2 https://arxiv.org/pdf/0808.1408v2, 24 Nov2014, p1 theorem statement and final general coprime progression argument. Infinitude, not density. (1) TRACE013 §2 p=1 mod20 coprime; infinite primes after discarding finite exceptions; quadratic residue and order calculations project-side. (2) TRACE235 §2 rational case: p0 unit modulo56, v unit mod b' and v=p0 mod gcd(56,b'). Generalized CRT gives joint class modulo lcm(56,b'); any prime divisor of lcm divides 56 or b' and cannot divide class representative, hence unit. Dirichlet applies individually to each fixed v for assumed fixed rational denominator b'. Multiplication by a' preserves units and maps admissible residue set to corresponding unit class, cyclic-gap lemma is project-side. No uniformity across b' needed, no density claim rational case. Irrational branch separately imports Vinogradov/Davenport/Weyl, not audited here. Historical external record project_sources only names TRACE013; actual direct use TRACE235 also confirmed, 22 registered descendants (including back-edge TRACE231). TRACE235->236 conditional cancellation dichotomy remains scoped, not proof of H♮ or frozen R′ refutation.

## Disposition

All five application interfaces supported; no confirmed cascading flaw. Four source PDFs downloaded and hashed in primary_sha256.txt; BHV author report checked by indexed full text with explicit limit. No PDF redistribution needed; preserve source links and hashes in supplement. No native BGS upgrade, external theorem full proof verification, or sealed literature records changed.

The reviewed local revision above has the identical tree to published
commit e64aee05132ff07b22a37e147d5c731850d3122d. From a Git checkout containing
that commit, run `python record/audits/editorial_review_20261228/external_dependency_review/verify_snapshot.py`
to recheck the project-source hashes. The external mathematical application
review is documented in prose and source locators, not asserted by this script.
