/- Finite support and block-counting logic, not an analytic Poisson or BGS proof. -/
import Std
namespace BGS.NativeMovingLinePoissonFinite

/-- A bijective free map cannot take two distinct initial endpoints to one point. -/
theorem nonconstantImage {α : Type} (f : α → α) (inject : ∀ a b, f a = f b → a = b)
    (a b : α) (h : a ≠ b) : f a ≠ f b := fun he => h (inject a b he)

/-- A fixed nontrivial integer torus Fourier index splits the constant/oscillatory alternatives. -/
theorem nonzeroCoefficientDetectsShift (s phase : Int) (snonzero : s ≠ 0)
    (h : s*(phase-1)=0) : phase = 1 := by
  have hh : s = 0 ∨ phase-1=0 := Int.mul_eq_zero.mp h
  cases hh with
  | inl bad => exact False.elim (snonzero bad)
  | inr good => omega

/-- A date carrying at least two colors is charged by the number of ordered distinct pairs. -/
theorem extraHitsChargePairs (k : Nat) : k-1 ≤ k*(k-1) := by
  cases k with
  | zero => simp
  | succ k => simp [Nat.succ_mul]

/-- Multiple-hit correction: one observed occurrence per nonempty block, all
other occurrences are paid by ordered pairs inside the *same* block. -/
def excess : List Nat → Nat
  | [] => 0
  | k::ks => (k-1)+excess ks

def pairs : List Nat → Nat
  | [] => 0
  | k::ks => k*(k-1)+pairs ks

theorem blockExcessBound (ks : List Nat) : excess ks ≤ pairs ks := by
  induction ks with
  | nil => simp [excess,pairs]
  | cons k ks ih => exact Nat.add_le_add (extraHitsChargePairs k) ih

end BGS.NativeMovingLinePoissonFinite
