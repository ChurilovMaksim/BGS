import Lean

/-! Finite algebraic checks for the Jacobi-dual/Palm-Huber packet. The complex
    product identity is checked on Gaussian rationals for arbitrary finite
    permutations of occupied/complementary frequency lists, and the two-entry
    Jensen variance is checked by clearing its positive denominator. No
    Herglotz representation, infinite Palm joining, stationary weak law,
    counting tail or native BGS universality is formalized here. -/
namespace Bgs.BeadJacobiHuberFinite

abbrev GR := Rat × Rat

def mulG (a b : GR) : GR :=
  (a.1*b.1-a.2*b.2, a.1*b.2+a.2*b.1)

def oneG : GR := (1,0)

theorem mulGComm (a b : GR) : mulG a b = mulG b a := by
  rcases a with ⟨ar,ai⟩
  rcases b with ⟨br,bi⟩
  simp [mulG]
  constructor <;> grind

theorem mulGAssoc (a b c : GR) : mulG (mulG a b) c = mulG a (mulG b c) := by
  rcases a with ⟨ar,ai⟩
  rcases b with ⟨br,bi⟩
  rcases c with ⟨cr,ci⟩
  simp [mulG]
  constructor <;> grind

theorem mulGOne (a : GR) : mulG oneG a = a := by
  rcases a with ⟨ar,ai⟩
  simp [mulG, oneG]
  constructor <;> grind

def fac (g : Rat) (s : Int) : GR := ((s : Rat), -g)

def prodG (g : Rat) : List Int → GR
  | [] => oneG
  | s :: l => mulG (fac g s) (prodG g l)

theorem prodGAppend (g : Rat) (s e : List Int) :
    prodG g (s ++ e) = mulG (prodG g s) (prodG g e) := by
  induction s with
  | nil => simp [prodG, mulGOne]
  | cons x s ih => simp only [List.cons_append, prodG, ih, mulGAssoc]

theorem prodGPerm (g : Rat) {l₁ l₂ : List Int} (p : l₁.Perm l₂) :
    prodG g l₁ = prodG g l₂ := by
  induction p with
  | nil => rfl
  | cons x p ih => simp [prodG, ih]
  | swap x y l =>
    simp only [prodG]
    rw [← mulGAssoc, ← mulGAssoc]
    rw [mulGComm (fac g y) (fac g x)]
  | trans p q hp hq => exact hp.trans hq

/-- Cross-multiplied Jacobi multiplier cancellation. All scalar product factors
come from the identical multiset S∪E=A∪B. No divisions of a possibly zero term. -/
theorem jacobiProduct (g : Rat) (s e a b : List Int)
    (h : (s ++ e).Perm (a ++ b)) :
    mulG (prodG g s) (prodG g e) = mulG (prodG g a) (prodG g b) := by
  rw [← prodGAppend, ← prodGAppend]
  exact prodGPerm g h

/-- Exact two-entry Jensen variance after clearing the denominator a+b. -/
theorem pairVariance (a b x y : Rat) :
    (a+b)*(a*x^2+b*y^2)-(a*x+b*y)^2 = a*b*(x-y)^2 := by grind

theorem pairVarianceStrict (a b x y : Rat) (ha : 0 < a) (hb : 0 < b) (hxy : x ≠ y) :
    0 < (a+b)*(a*x^2+b*y^2)-(a*x+b*y)^2 := by
  rw [pairVariance]
  have hab : 0 < a*b := Rat.mul_pos ha hb
  have hsq : 0 < (x-y)^2 := by
    by_cases h : 0 < x-y
    · exact Rat.pow_pos h
    · have h2 : 0 < y-x := by grind
      have he : (x-y)^2 = (y-x)^2 := by grind
      rw [he]
      exact Rat.pow_pos h2
  exact Rat.mul_pos hab hsq

/-- Substochastic-column cancellation: the outgoing positive flux bounds the
    interior difference after subtracting the input energy. -/
theorem exteriorFlux (u v f : Rat) (h : v ≤ u) :
    v+f-u ≤ f := by grind

#print axioms mulGComm
#print axioms mulGAssoc
#print axioms mulGOne
#print axioms prodGAppend
#print axioms prodGPerm
#print axioms jacobiProduct
#print axioms pairVariance
#print axioms pairVarianceStrict
#print axioms exteriorFlux
end Bgs.BeadJacobiHuberFinite
