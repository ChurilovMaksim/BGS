import Std
/-! Scoped algebra kernels for sparse affine-conditioned collective design.
The Fourier unitary operators, physical monitor gap and asymptotic trace
law remain in the mathematical proof. -/
namespace Bgs.SparseAffineConditionedCollectiveDesignFinite

/-- The soft affine telescope uses only prefix loss budgets, regardless of
whether the three spectral projections are equal. -/
theorem affinePrefixLoss (D1 D2 D3 E1 E2 E3 : Nat)
    (h1 : E1≤D1) (h2 : E2≤2*(D1+D2)) (h3 : E3≤3*(D1+D2+D3)) :
    E1+E2+E3≤6*(D1+D2+D3) := by omega

/-- Variable minorization lower bound in common integer denominator units. -/
theorem minimumMinorization (m e n : Nat) (hm : m≤e) (he : e≤n) :
    m*n≤e*(2*n-e) := by
  have hn : n≤2*n-e := by omega
  exact Nat.mul_le_mul hm hn

/-- Fourier signs cancel on an exact deterministic-background fiber:
phase exponent for target minus character at the original mark. -/
theorem backgroundExponent (target background : Int) (h : target=background) :
    target-background=0 := by omega

/-- A nonnegative scalar Fourier sum with its zero-frequency term one
has sum at least one, in integral normalized units. -/
theorem backgroundPositiveMass (xs : List Nat) (zeroTerm : Nat)
    (h : 1≤zeroTerm) : 1≤(zeroTerm::xs).sum := by
  simp only [List.sum_cons]
  omega

/-- Summing over N^k Fourier terms, each bounded by the same budget,
can be controlled by their number; no rank bound on the summed operator. -/
theorem FourierTriangle (xs : List Nat) (B : Nat) (h : ∀ x∈xs,x≤B) :
    xs.sum≤xs.length*B := by
  induction xs with
  | nil => simp
  | cons a as ih =>
    have ha := h a (by simp)
    have ht : ∀ x∈as,x≤B := by intro x hx; exact h x (by simp [hx])
    have hh := ih ht
    simp only [List.sum_cons,List.length_cons,Nat.add_mul]
    omega

/-- Conditioning pays the true inverse probability, not an assumed uniform
fiber. Cleared-denominator norm and dimension budget. -/
theorem actualProbabilityBudget (p err raw dim D R : Nat)
    (h : p*err≤raw) (hd : dim≤D) (hr : raw≤R) :
    dim*p*err≤D*R := by
  calc
    dim*p*err=dim*(p*err) := by ac_rfl
    _≤dim*raw := Nat.mul_le_mul_left dim h
    _≤D*R := Nat.mul_le_mul hd hr

/-- A positive selector sum over disjoint triples dominates three times
the summed minimum. -/
theorem tripleMinBudget (e a b c : Nat) (ha : e≤a) (hb : e≤b) (hc : e≤c) :
    3*e≤a+b+c := by omega

/-- Every nonzero Fourier term is controlled by one weighted-distance
budget, and the zero term is exact. -/
theorem relativeFiberBudget (zeroTerm observed error termCount unitError : Int)
    (hz : zeroTerm=1) (hlo : zeroTerm-error≤observed)
    (hhi : observed≤zeroTerm+error) (he : error≤termCount*unitError) :
    1-termCount*unitError≤observed ∧ observed≤1+termCount*unitError := by omega

end Bgs.SparseAffineConditionedCollectiveDesignFinite
#print axioms Bgs.SparseAffineConditionedCollectiveDesignFinite.affinePrefixLoss
#print axioms Bgs.SparseAffineConditionedCollectiveDesignFinite.minimumMinorization
#print axioms Bgs.SparseAffineConditionedCollectiveDesignFinite.backgroundExponent
#print axioms Bgs.SparseAffineConditionedCollectiveDesignFinite.backgroundPositiveMass
#print axioms Bgs.SparseAffineConditionedCollectiveDesignFinite.FourierTriangle
#print axioms Bgs.SparseAffineConditionedCollectiveDesignFinite.actualProbabilityBudget
#print axioms Bgs.SparseAffineConditionedCollectiveDesignFinite.tripleMinBudget
#print axioms Bgs.SparseAffineConditionedCollectiveDesignFinite.relativeFiberBudget
