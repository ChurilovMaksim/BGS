import Std

/-! Finite combinatorics, tensor rows and nested-loss controls of the sharp
spatial half-clock temporal-doubleton result. No Lean theorem about a
Heisenberg limit or the analytic tube-gap input is asserted here. -/
namespace Bgs.NativeSharpDoubletonRecordFinite

/-- The selected four-leg cell envelope is a superprojection at a *single*
date, not a purported monotonicity of products. -/
theorem sharpContained {α β : Type} (near : α → α → Prop)
    (cell₁ cell₂ : α → β) (a b c d : α)
    (hmatch : cell₁ a = cell₂ c) (hab : near a b) (hcd : near c d) :
    ∃ i, (cell₁ a = i ∧ cell₂ c = i) ∧
      (∃ x, cell₁ x = i ∧ near x b) ∧ (∃ x, cell₂ x = i ∧ near x d) := by
  exact ⟨cell₁ a, ⟨rfl, hmatch.symm⟩, ⟨a,rfl,hab⟩, ⟨c,hmatch.symm,hcd⟩⟩

/-- Equalities are tested on precisely those records in a repeated class. -/
def repeatMass (n : Nat) : Nat := if 2≤n then n else 0

theorem mergeRepeat (a b : Nat) : repeatMass a + repeatMass b ≤ repeatMass (a+b) := by
  unfold repeatMass
  split <;> split <;> split <;> omega

theorem doubletonWeight : repeatMass 2=2 := by decide

theorem triplesPay (s : Nat) (hs : 3≤s) : s≤3*(s-2) := by omega

/-- Scalar two-code row/column product elides the temporary two-channel
register without imposing positivity on its middle multiplier. -/
theorem rowDiagColumn (b₀ b₁ c₀ c₁ z₀ z₁ x : Int) :
    c₀*(z₀*(b₀*x)) + c₁*(z₁*(b₁*x)) =
       (b₀*c₀*z₀ + b₁*c₁*z₁)*x := by
  rw [Int.add_mul]
  simp only [Int.mul_comm, Int.mul_left_comm]

/-- Telescoping loss for any finite chain of rational squared energies,
encoded with a common denominator; no normality assumption. -/
def drops : Int → List Int → Int
  | _, [] => 0
  | prev, t::rest => (prev-t) + drops t rest

def terminal : Int → List Int → Int
  | prev, [] => prev
  | _, t::rest => terminal t rest

theorem telescoping (x : Int) (xs : List Int) : drops x xs=x-terminal x xs := by
  induction xs generalizing x with
  | nil => simp [drops, terminal]
  | cons h t ih =>
    simp only [drops,terminal,ih]
    omega

/-- Signed superposition of two impulses: the nonnegative square controls
summing the two effects before computing a lost norm. -/
theorem twoImpulseCauchy (x y : Int) : (x+y)*(x+y)≤2*(x*x+y*y) := by
  have hz : 0≤(x-y)*(x-y) := by
    rcases Int.le_total 0 (x-y) with h|h
    · exact Int.mul_nonneg h h
    · exact Int.mul_nonneg_of_nonpos_of_nonpos h h
  simp only [Int.sub_mul, Int.mul_sub] at hz
  simp only [Int.add_mul, Int.mul_add, Int.mul_comm y x] at *
  omega

/-- Explicit geometric margin in torus sup coordinates, using √2 < 3/2. -/
theorem physicalRadiusMargin : 2*4096*2000 < (10:Nat)^80 := by decide

end Bgs.NativeSharpDoubletonRecordFinite
