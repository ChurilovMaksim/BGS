import Lean

/-! Finite constituent identities, separate from the analytic, algebraic-group and
approximation inputs identified in the anti-root paper. -/
namespace Bgs.AntiRootLate

/-- det(A²-I) = det(A+I)det(A-I); there is one anti-grid, exponentially thinner
than all compatible roots, not an independent choice of two full grids. -/
theorem signedGridDet (a b c d : Int) :
    (a*a+b*c-1)*(c*b+d*d-1) - (a*b+b*d)*(c*a+d*c)
     = ((a+1)*(d+1)-b*c)*((a-1)*(d-1)-b*c) := by grind

/-- The even-clock anti-grid factor is tr(A)A at every unimodular A. -/
theorem evenGridScalar (a b c d : Int) (hu : a*d-b*c=1) :
  a*a+b*c+1=(a+d)*a ∧ a*b+b*d=(a+d)*b ∧
  c*a+d*c=(a+d)*c ∧ c*b+d*d+1=(a+d)*d := by
  and_intros <;> grind

/-- Odd case: A and B have det 1, M=B², or directly trace for an integer A;
the elementary scalar factor of (A+I) is det(A+I)=2+tr(A). -/
theorem oddShortDet (a b c d : Int) (u:a*d-b*c=1) :
    (a+1)*(d+1)-b*c=2+a+d := by grind

def trProd (xs : List Nat) (A B : Nat → Nat → Int) : Int :=
  (xs.map (fun i => (xs.map (fun j => A i j * B j i)).sum)).sum
def swapTensorTrace (xs : List Nat) (A B : Nat → Nat → Int) : Int :=
  (xs.map (fun i => (xs.map (fun j => B j i * A i j)).sum)).sum
theorem foldedSeam (xs : List Nat) (A B : Nat → Nat → Int) :
    trProd xs A B = swapTensorTrace xs A B := by
  unfold trProd swapTensorTrace
  simp only [Int.mul_comm]

/-- Every pair of the parity triple can be full despite the proper abelian
constraint. "Pairwise full implies product" therefore needs simplicity. -/
def parity (a b c : Bool) : Prop := c=xor a b
theorem parityPairProjections (a b : Bool) :
    (∃ c, parity a b c) ∧ (∃ c, parity a c b) ∧ (∃ c, parity c a b) := by
  refine ⟨⟨xor a b,rfl⟩,⟨xor a b,?_⟩,⟨xor a b,?_⟩⟩ <;>
    cases a <;> cases b <;> rfl
theorem parityProper : ¬ parity false false true := by simp [parity]

/-- A translated rectangle can disagree only on a horizontal or vertical
boundary strip. Equality of both indicators suffices at every individual root. -/
theorem boxBoundary {a b c d : Bool} (hd : (a && b) ≠ (c && d)) :
    a≠c ∨ b≠d := by
  by_cases h : a=c
  · right; intro e; exact hd (by rw [h,e])
  · exact Or.inl h

/-- A common projective scalar for all eigenphases preserves their signed
differences, unlike independent scalars per eigenphase. -/
theorem commonOrigin (a b t : Int) : (a+t)-(b+t)=a-b := by omega

/-- The closing swap sees one factor d after the normalized trace, not one
dimension-free factor: evaluate the elementary ambient prefactor. -/
theorem foldedNormalized (d : Nat) (hd : 0<d) : d*d/d=d := by
  exact Nat.mul_div_cancel _ hd

#print axioms signedGridDet
#print axioms evenGridScalar
#print axioms oddShortDet
#print axioms foldedSeam
#print axioms parityPairProjections
#print axioms parityProper
#print axioms boxBoundary
#print axioms commonOrigin
#print axioms foldedNormalized
end Bgs.AntiRootLate
