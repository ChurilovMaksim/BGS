import Std

/-! Exact arithmetic kernels for the nearby analytic comparator.
These do not formalize complex interpolation, covariance, or analytic limiting laws. -/
namespace Bgs.NearbySurgeryFinite

/-- Product of the two adapted eigenforms, after clearing denominator 2. -/
theorem pellFormInvariant (a b : Int) :
    2*(3*a+2*b)^2 - (4*a+3*b)^2 = 2*a^2-b^2 := by grind

/-- Explicit exact inverse to T. -/
theorem exactInverse (a b : Int) :
    (3*(3*a+2*b)-2*(4*a+3*b), -4*(3*a+2*b)+3*(4*a+3*b)) = (a,b) := by
  simp
  omega

/-- Nonzero integral Pell numerator has modulus at least one; its
nonvanishing for nonzero vector is the classical irrationality of sqrt(2). -/
theorem pellLower (a b : Int) (h : 2*a^2-b^2 ≠ 0) :
    1 ≤ (2*a^2-b^2).natAbs := by
  omega

def weightedSum : List (Nat × Nat) → Nat
  | [] => 0
  | (a,w)::xs => a*w + weightedSum xs

def weights : List (Nat × Nat) → Nat
  | [] => 0
  | (_,w)::xs => w + weights xs

/-- A nonnegative cardinal-weight combination of bounded inputs stays
bounded after multiplying by the common total weight. -/
theorem convexBound (x : List (Nat × Nat)) (B : Nat)
    (h : ∀ a w, (a,w) ∈ x → a ≤ B) :
    weightedSum x ≤ B * weights x := by
  induction x with
  | nil => simp [weightedSum, weights]
  | cons p xs ih =>
    rcases p with ⟨a,w⟩
    have ha : a ≤ B := h a w (by simp)
    have ht : ∀ a w, (a,w) ∈ xs → a ≤ B := by
      intro c v hc
      exact h c v (by simp [hc])
    have h1 := Nat.mul_le_mul_right w ha
    have h2 := ih ht
    simp [weightedSum,weights,Nat.mul_add]
    omega

/-- Finite endpoint/central occupation budget with cleared denominators. -/
theorem occupationBudget (xs : List Nat) (B : Nat)
    (h : ∀ x ∈ xs, x ≤ B) : xs.sum ≤ xs.length * B := by
  induction xs with
  | nil => simp
  | cons a xs ih =>
    have ha : a ≤ B := h a (by simp)
    have ht : ∀ x ∈ xs, x ≤ B := by
      intro x hx
      exact h x (by simp [hx])
    have h1 := ih ht
    simp [Nat.succ_mul]
    omega

/-- Separate two boundary regions and central observations. -/
theorem twoEndedBudget (left middle right : List Nat) (B M : Nat)
    (hl : ∀ x ∈ left, x ≤ B) (hr : ∀ x ∈ right, x ≤ B)
    (hm : ∀ x ∈ middle, x ≤ M) :
    (left ++ middle ++ right).sum ≤
      (left.length + right.length)*B + middle.length*M := by
  have H1 := occupationBudget left B hl
  have H2 := occupationBudget middle M hm
  have H3 := occupationBudget right B hr
  simp [List.sum_append, Nat.add_mul]
  omega

#print axioms pellFormInvariant
#print axioms exactInverse
#print axioms pellLower
#print axioms convexBound
#print axioms occupationBudget
#print axioms twoEndedBudget
end Bgs.NearbySurgeryFinite
