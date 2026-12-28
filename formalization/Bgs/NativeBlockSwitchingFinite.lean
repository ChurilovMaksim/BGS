import Lean

/-! Scoped finite schedule arithmetic, retiming and scalar absorption kernels.
No analytic FUP, Gibbs forcing, Volterra asymptotic or W6 convergence is
formalized by this file. -/
namespace Bgs.NativeBlockSwitchingFinite

theorem twoPartialBlocks (A j J : Nat) (h : A ≤ j*J+2*J) :
    A-2*J ≤ j*J := by omega

theorem intervalAdditive (u i v : Nat) (h₁ : u ≤ i) (h₂ : i ≤ v) :
    v-u = (v-i)+(i-u) := by omega

theorem discountMultiplicative (a b c d : Rat) :
    (a*b)*(c*d) = (a*c)*(b*d) := by grind

theorem partialBlockBudget (A C p q : Nat) (h : A=C+p+q) (hp : p≤q+1) :
    A≤C+2*q+1 := by omega

theorem pigeonholeRetimed (events distinct k : Nat) (h : events≤distinct*k) :
    events/k≤distinct := by
  by_cases hk : k=0
  · subst k
    simp
  · exact Nat.div_le_of_le_mul (by simpa [Nat.mul_comm] using h)

theorem scalarAbsorption (X C : Rat) (h : X ≤ C+X/2) : X ≤ 2*C := by grind

theorem twoClasses (a b T : Nat) (h : a+b≥T) : 2*a≥T ∨ 2*b≥T := by omega

theorem spacingCost (raw retained k gap : Nat) (h₁ : raw≤retained*k)
    (h₂ : retained≤gap) : raw≤gap*k := by
  exact Nat.le_trans h₁ (Nat.mul_le_mul_right k h₂)

end Bgs.NativeBlockSwitchingFinite
