import Std

/-! Narrow signed-row and incidence-atom kernels for the overlap/staggered
monitor theorem. No formalization of the native mixed semiclassical gap,
Haar angle, soft operator loss or unrestricted BGS. -/
namespace Bgs.SignedIncidenceAtomOverlapMonitorGapFinite

/-- The two sign-support membership bits recover the full ternary sign. -/
theorem signBitsRecover (a b : Int) (ha : a=-1 ∨ a=0 ∨ a=1)
    (hb : b=-1 ∨ b=0 ∨ b=1) :
    ((a=1 ↔ b=1) ∧ (a=-1 ↔ b=-1)) ↔ a=b := by omega

/-- Global reversal of a row preserves equality after negating its target. -/
theorem reversalEquality (a b : Int) : a=b ↔ -a= -b := by omega

/-- Exact signed affine congruence via integer quotient witnesses; global
row reversal is valid for any modulus, including composite odd N. -/
def congruent (a b N : Int) : Prop := ∃ k : Int, a-b=k*N

theorem reversalCongruence (a b N : Int) : congruent a b N ↔ congruent (-a) (-b) N := by
  constructor
  · intro h
    rcases h with ⟨k,hk⟩
    refine ⟨-k,?_⟩
    calc
      -a - -b = -(a-b) := by omega
      _ = -(k*N) := congrArg (fun v : Int => -v) hk
      _ = (-k)*N := (Int.neg_mul k N).symm
  · intro h
    rcases h with ⟨k,hk⟩
    refine ⟨-k,?_⟩
    calc
      a-b = -(-a - -b) := by omega
      _ = -(k*N) := congrArg (fun v : Int => -v) hk
      _ = (-k)*N := (Int.neg_mul k N).symm

/-- Same-orientation records impose a mixed-sign row (integer shadow). -/
theorem samePairRow (a b : Int) : a=b ↔ a-b=0 := by omega

/-- Opposite-orientation records impose a positive two-slot row. -/
theorem oppositePairRow (a b : Int) : a= -b ↔ a+b=0 := by omega

/-- A signed support singleton is a singleton of the refined full
incidence partition, because any same-signature index has that sign. -/
theorem signedSingletonAtom {α : Type} (row : α → Int) (i j : α)
    (hi : row i=1) (hs : ∀ k, row k=1 → k=i) (hj : row j=row i) : j=i := by
  exact hs j (hj.trans hi)

/-- If two distinct pair supports intersect in a singleton, an index
sharing both membership bits with that singleton must equal it. -/
theorem sharedPairSingleton {α : Type} (S T : α → Prop) (i j : α)
    (hiS : S i) (hiT : T i) (hs : ∀ k, S k → T k → k=i)
    (hS : S j ↔ S i) (hT : T j ↔ T i) : j=i := by
  exact hs j (hS.mpr hiS) (hT.mpr hiT)

/-- Refining the signed signature by another row can only split atoms. -/
def sameSignature {α : Type} (rows : List (α → Int)) (i j : α) : Prop :=
  ∀ row ∈ rows, row i=row j

theorem signatureRefinement {α : Type} (rows : List (α → Int)) (row : α → Int) (i j : α) :
    sameSignature (row::rows) i j ↔ row i=row j ∧ sameSignature rows i j := by
  simp [sameSignature]

/-- A duplicate newly imposed zero row with nonzero desired target has
empty hard success region. -/
theorem duplicateConflict (a x : Int) (ha : a≠0) : ¬(x=a ∧ x=0) := by omega

/-- Signed matching IE cancels all invariant permutations containing at
least one isolated 2-cycle. Recursive subset-count shadow. -/
def subsetSigns : Nat → Int
  | 0 => 1
  | k+1 => subsetSigns k-subsetSigns k

theorem nonemptySubsetSigns (k : Nat) (hk : k>0) : subsetSigns k=0 := by
  cases k with
  | zero => omega
  | succ m => simp [subsetSigns]

end Bgs.SignedIncidenceAtomOverlapMonitorGapFinite
#print axioms Bgs.SignedIncidenceAtomOverlapMonitorGapFinite.signBitsRecover
#print axioms Bgs.SignedIncidenceAtomOverlapMonitorGapFinite.reversalEquality
#print axioms Bgs.SignedIncidenceAtomOverlapMonitorGapFinite.reversalCongruence
#print axioms Bgs.SignedIncidenceAtomOverlapMonitorGapFinite.samePairRow
#print axioms Bgs.SignedIncidenceAtomOverlapMonitorGapFinite.oppositePairRow
#print axioms Bgs.SignedIncidenceAtomOverlapMonitorGapFinite.signedSingletonAtom
#print axioms Bgs.SignedIncidenceAtomOverlapMonitorGapFinite.sharedPairSingleton
#print axioms Bgs.SignedIncidenceAtomOverlapMonitorGapFinite.signatureRefinement
#print axioms Bgs.SignedIncidenceAtomOverlapMonitorGapFinite.duplicateConflict
#print axioms Bgs.SignedIncidenceAtomOverlapMonitorGapFinite.nonemptySubsetSigns
