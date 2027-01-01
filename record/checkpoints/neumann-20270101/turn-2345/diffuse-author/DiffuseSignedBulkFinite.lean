import Std
/-! Finite algebraic and bookkeeping consequences for 2ba84026 and b8c631f8.
Not a formalization of transcendental repair, Gibbs pressure or W6 transfer. -/
namespace DiffuseSignedBulkFinite

def norm2 (a b : Int) := a*a+b*b

theorem balancedConcatenation (a : Int) : a+(-a)=0 := by omega

theorem rudinShapiroPair (a b c d x y : Int) :
   norm2 (a+x*c-y*d) (b+x*d+y*c) + norm2 (a-(x*c-y*d)) (b-(x*d+y*c)) =
   2*norm2 a b + 2*norm2 x y*norm2 c d := by
   unfold norm2
   grind

theorem carrierPowerGap (a b x y : Int) :
    norm2 (a+x*a-y*b) (b+x*b+y*a)-norm2 (a-(x*a-y*b)) (b-(x*b+y*a)) =
    4*x*norm2 a b := by unfold norm2; grind

theorem aliasEqualAfterBalancing (z c s : Int) :
   (z*c + s*0)-(z*c - s*0)=0 := by grind

theorem actualIncrement (native plus minus iP iM : Int) :
  ((plus-native)-(minus-native))-(iP-iM)=(plus-iP)-(minus-iM) := by omega

theorem radicalTensorDifference (a b u v : Int) :
    (a+u)*(b+v)-a*b = u*(b+v)+a*v := by grind

theorem squaredErrorChange (x e : Int) :
    (x+e)^2-x^2=2*x*e+e^2 := by grind

theorem listSquaresCapped (xs : List Nat) (k : Nat)
    (h : ∀ x ∈ xs, x≤k) : (xs.map (fun x => x^2)).sum ≤ xs.length*k^2 := by
  induction xs with
  | nil => simp
  | cons a t ih =>
    have ha := Nat.pow_le_pow_left (h a (by simp)) 2
    have ht := ih (fun x hx => h x (by simp [hx]))
    simpa [List.map, Nat.succ_mul, Nat.add_comm] using Nat.add_le_add ha ht

theorem cappedCountSquare (x s : Nat) (h : x≤s) : x*x ≤ s*x :=
    Nat.mul_le_mul_right x h

theorem coreSeatingBudget (n M h s : Nat) (hcap : M+h+s ≤ n) :
   (n-M-h-s)+M+h+s=n := by omega

theorem deltaMeanSquare (n b m : Nat) (h : m≤n) :
     m*b^2 ≤ n*b^2 := Nat.mul_le_mul_right _ h

theorem nonemptyCoincidence {X A : Type} (r : X → Bool) (mu1 mu2 : X → A)
    (h : ∀ x, mu1 x ≠ mu2 x → r x = false) :
    ∀ x, r x = true → mu1 x = mu2 x := by
  intro x hr
  apply Classical.byContradiction
  intro hne
  have hh := h x hne
  simp [hr] at hh

#print axioms balancedConcatenation
#print axioms rudinShapiroPair
#print axioms carrierPowerGap
#print axioms aliasEqualAfterBalancing
#print axioms actualIncrement
#print axioms radicalTensorDifference
#print axioms squaredErrorChange
#print axioms listSquaresCapped
#print axioms cappedCountSquare
#print axioms coreSeatingBudget
#print axioms deltaMeanSquare
#print axioms nonemptyCoincidence
end DiffuseSignedBulkFinite
