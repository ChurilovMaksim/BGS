import Lean

/-! Algebra, count-tail bounds and resonant coverage for the direct
half-frame diagnostic. This file is not a formalization of the limit law. -/
namespace Bgs.NativeNyquistSpatialCrystalFinite

theorem residualPolynomial (c a b : Rat) (h : a=c/2)
  (h1 : b=(2*a*a-1)/4) :
  2*b-4*c*(a/4)+(2+c*c)/4=0 := by grind

theorem normTail (s m q : Nat) (hq : 2*m < q)
 (h : q*q ≤ m*s+m*q) : q*q ≤ 2*m*s := by
 have hp : 2*m*q ≤ q*q := Nat.mul_le_mul_right q (Nat.le_of_lt hq)
 rw [Nat.mul_assoc] at hp
 rw [Nat.mul_assoc]
 omega

theorem forcedNearestAtResonance (s t : Rat) (mass : t=1/2)
 (fourier : s ≤ (2/3)*(1-t/2))
 (coverage : 2-s ≤ 3/2) : s=1/2 := by grind

theorem atomWeightsAtResonance (u v : Rat) (sym : u=v)
  (mass : u+v=1/2) : u=1/4 ∧ v=1/4 := by grind

theorem unionFill (m n : Nat) (h : n≤2*m) (hc : 3≤n) : 2≤m := by omega

theorem counterFrame (d b : Rat) (h : b=1/16) (g : d=2*(3/4*(3*b)+1/2*b)) :
 d=11/32 ∧ d≠1/4 := by grind

end Bgs.NativeNyquistSpatialCrystalFinite
