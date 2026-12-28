# TRACE001 partition/phase-list bridge — proof draft

Baseline ed4fa845d001aa4544bfd17ae31258e7d6db4a27. Isolated proposed
module TracePartitionBridge.lean with one root import. No shared checkout
edits and no changes to PR603. Local lean/lake absent. This is an uncompiled
proof draft, not checked theorem evidence; exact remote CI required.

The target propositions are literal:
* Bgs.TracePartitionBridge.DU_two_eq_distinctSum
* Bgs.TracePartitionBridge.DU_three_eq_distinctSum

Each equates the actual TraceStatement.DU (defined over its existing
partitionsOf, integer powers and ptr of actual UN) with Bgs.Mathlib.distinctSum
(the injective-index sum used in the all-order cycle theorem).
The only new hypothesis is explicit
  htrace : ∀ s : ℤ, TraceStatement.ptr N s = Bgs.Mathlib.traceZ x s .
It must be supplied independently by spectral representation, including
negative conjugate trace convention and spectral multiplicities. No matrix
unitarity/spectral theorem is claimed. No canonical or all-order limit is
proved; even with htrace, only orders 2 and 3 are bridged.

## Proof structure
1. Enumerate 2 and 5 partitions, respectively, using kernel decide on the
   original finite partition predicate (no native_decide).
2. For singleton, doubleton, tripleton blocks, evaluate exactly their
   partition weights 1, -1, 2. Sum/products expand original DU, not a
   disconnected scalar model.
3. Derive the same polynomial formula for arbitrary-order `distinctSum`
   at orders 2 and 3 via proved `distinct_sum_cons` for k=0,1,2.
   This avoids needing a new unverified equivalence to separate
   `distinctSum2` / `distinctSum3` definitions.
4. Rewrite by htrace; no further hypotheses.
5. Print axioms for all eight public declarations.

## Exact independent mathematical replay
replay_partition_bridge.py exhaustively tests labelled phase lists
(realizations of the four fourth roots of unity, including repetition)
of size N=0..4 and every integer exponent in [-2,2], at k=2,3. All
calculations are exact Gaussian integers. The direct injective-index
sum, sum over recursively constructed partitions, and hand-expanded
integer polynomial coincide in all 51,150 tests (8,525 at order 2,
42,625 at order 3). Ordinary and optimized Python modes passed;
the substantive equality test is an explicit exception on failure.

These finite checks validate signs, multiplicities and indexing in the
mathematical design; they do not validate Lean elaboration or arbitrary
N and spectra. No native physical matrix is evaluated in the replay.
The kernel-decide partition enumerations should be computationally
modest (16 and 256 candidate collections respectively), but CI may
require tactic adjustment. Keep both theorem statements unchanged
under any repair; do not weaken hypotheses or switch to untrusted
axioms. In particular if k=3 compile cost becomes problematic, stage
order 2 in a separate exact review before continuing order 3.

## Unclosed prerequisites / general next step
Actual UN spectral trace representation for all integer s; exact
arbitrary-k aggregation of signed permutations by cycle partition (number
of cycles with a given block support: (|B|-1)!); analytical infinite
Fourier trace bridge; canonical squared-tent and all-order BGS targets.
