import Lean
import Mathlib.Tactic.NormNum

namespace Bgs.NativePinnedFineAnchoredGuard

theorem onceCount (a g r : Bool) (hg : g = true → a = true)
    (hr : r = true → a = true) :
    (if a && ! (g || r) then (1 : Int) else 0) =
    (if a then 1 else 0) - (if g then 1 else 0) -
    (if r then 1 else 0) + (if g && r then 1 else 0) := by
  cases a <;> cases g <;> cases r <;> simp_all

theorem exclusiveOne (a b : Bool) :
    (if xor a b then (1 : Int) else 0) =
      (if a then 1 else 0) + (if b then 1 else 0) -
        2 * (if a && b then 1 else 0) := by
  cases a <;> cases b <;> decide

theorem zeroTotalExponent (a₁ a₂ a₃ b₁ b₂ b₃ : Int)
    (h : a₁ + a₂ + a₃ = b₁ + b₂ + b₃) :
    (a₁-b₁) + (a₂-b₂) + (a₃-b₃) = 0 := by omega

def wMomentHalf (j : Nat) : Rat :=
  (16 / ((j+1 : Nat) : Rat) - 32 / ((j+2 : Nat) : Rat)
       + 16 / ((j+3 : Nat) : Rat)) / ((4 : Rat) ^ (j+1))

theorem moments :
     2 * wMomentHalf 0 = 8 / 3 ∧
     2 * wMomentHalf 2 = 1 / 60 ∧
     (3/2 : Rat) * (2 * wMomentHalf 0) = 4 ∧
     ((3/2 : Rat)^3 * (2 * wMomentHalf 0)
       + 3 * (3/2 : Rat) * (2 * wMomentHalf 2))/2 = 363/80 := by
  norm_num [wMomentHalf]

theorem fejerCanonicalConstants :
    (3/2 : Rat)^2 * (2 * wMomentHalf 0) + 2 * wMomentHalf 2 - 4 = 121/60 ∧
    4 * (17/10 - 1 : Rat) = 14/5 ∧
    8/3 - 4 + 14/5 = (22/15 : Rat) ∧
    256 * (7/12 - (1/10 : Rat)/4) >
      (40/17) * (3/40 - (1/20 : Rat)) / ((3/40 : Rat)^3) ∧
    256 * (7/12 - (1/4 : Rat)/4) >
      (40/17) * (1/10 - (1/20 : Rat)) / ((1/10 : Rat)^3) := by
  norm_num [wMomentHalf]

theorem reversedOneCycle :
    (∀ i : Fin 3, (i + 1) - 1 = i) ∧
    (∀ i : Fin 3, (i + 2) + 2 + 2 = i) ∧
    (∀ i : Fin 3, i + 2 ≠ i) ∧
    (∀ i : Fin 3, i + 2 + 2 ≠ i) := by decide

#print axioms moments
#print axioms fejerCanonicalConstants

end Bgs.NativePinnedFineAnchoredGuard
