# Cycle 23 — exact kernel proof of the existing bounded oriented triple result

Baseline 72f4837d8e58ba7e4d7da92866009c8c654e52fc, tree e4080807154e915ebadd1797cca11f7c06d769e3. Exact original public proposition `Bgs.FourCutKernel.triples_through_10 : through 10 true = ⟨650,0,true⟩` unchanged, as are every other public theorem statement, definition and proof. The pair native evaluator remains unchanged and explicitly disclosed.

## Structural proof

The literal old testHeads computes the conjugated predecessor and recovers the changed-head set hp from every actual position. The new proof does not replace it. Generic lemmas establish that any chosen four-head list is a strictly increasing sublist of the position range, and distinct labels imply no two heads share a triple class. For a triple class C, its inverse cycle sends C into C. If no head lies in C, the crossing permutation fixes every inverse image of C. If one head a lies in C, the values on C are determined solely by a and its crossing partner b outside C. Strict order guarantees one other head in each open arc between a,b, and both other heads lie outside C. Thus the reduced certificate tests only the class position changes in the no-head case and in each one-head/partner case satisfying those two necessary arc conditions.

The generic `good_class_reject` lemma proves from the exact reduced certificate that the actual original hp contains two different positions in C, whose labels coincide. Therefore the original testHeads returns its empty/default statistics, without assumptions about any other position and without altering the definition. Generic fold lemmas then count exactly two orientations per three-element support. Finite allGood certificates split lexicographic supports into blocks of at most eight; every block uses `decide +kernel`, and exact choose-list equalities prove complete coverage. The counts for m=5..10 are 20,40,70,112,168,240, totaling 650. No numerical assumption or generated native axiom enters this proof.

Independent Python direct enumeration constructs each exact cyclic permutation, every original four-head choice and actual hp, and checks matching/local form. It re-confirms all original bounded pair and triple counts and m=4 exclusions; an independent reduced diagnostic checks 650 no-head and 11,064 candidate one-head cases (7,164 admissible). Normal and optimized Python give identical strict PASS. No assertion removal affects validation.

## Actual Lean and scope

Complete original-source candidate Lean 4.33.1 compilation (about 104 s), no errors/warnings/sorryAx, exact printed axioms:
- triples_through_10: propext, Classical.choice, Quot.sound (ordinary only).
- pairs_through_12: propext, its existing generated native_decide axiom.
- pair_m4_excluded, triple_m4_excluded: propext.

BGS-FORMAL-002 boundary should now say the oriented triples 5..10 use the kernel-checked structural duplicate-label proof and ordinary axioms; the two-transposition range still uses its historical native_decide trust. m=4 exclusions unchanged. Neither abstract compression/lifting nor word/permutation correspondence, analytic cancellation, full unmarking or any deterministic BGS conclusion is promoted. This is a complete exact module replay, not a new full-project CI receipt.

Portable `python replay_cycle23.py --repo /path/to/BGS --output /scratch/replay23 --static-only` verifies baseline exact hashes and independent arithmetic. If the local baseline commit is not in a public clone, supply `--baseline-equivalent <commit>`; exact tree equality and all source/claim/artifact hashes remain mandatory. Omit --static-only and supply --lean /path/to/pinned/lean for actual full module build and axiom checks (Std only). No binary cache is shipped.
