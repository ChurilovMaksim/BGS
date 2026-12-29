import Lean

/-! Finite exact calendar, cross-count, and arithmetic constants.
No Fourier asymptotic, native covariance, or continuum assertion is formalized. -/
namespace Bgs.NativeSharpNyquistFoldFinite

theorem telescopePrefix (f : Int → Rat) (s n b : Int) :
  (f (s+n+b)-f (s+n))-(f (s+b)-f s) =
  (f (s+b+n)-f (s+b))-(f (s+n)-f s) := by
  have hh : s+n+b=s+b+n := by omega
  rw [hh]; grind

/-- Count j in [0,l) and j+r in [l,n) for a half-block split.
The interval intersection width is min(l,n-r) -(l-r). -/
theorem halfBlockMultiplicity (n l r : Nat)
    (hl : 2*l ≤ n) (hu : n ≤ 2*l+1) (hr : r ≤ n) :
    min l (n-r) - (l-r) = min r (n-r) := by omega

theorem halfSquareBudget (d e c : Rat) 
    (hc : 2*c ≤ e) (he : e ≤ 9*d) : 2*c ≤ 9*d := by grind

theorem canonical144 (cross d v : Rat)
    (h₁ : v ≤ 32*cross) (h₂ : 2*cross ≤ 9*d) : v ≤ 144*d := by grind

theorem generalFoldBudget (cross d v a : Rat)
    (h₁ : v ≤ 32*cross) (h₂ : 2*cross ≤ a*d) : v ≤ 16*a*d := by grind

theorem finiteSharpWeights (u x : Rat) :
   (1-u)*((u*x)/2)^2 + u*(((1-u)*x)/2)^2 = u*(1-u)*x^2/4 := by grind

theorem lowerHalfTent (s : Rat) (h₀ : 0 ≤ 4*s-1) (h₁ : 4*s-1 ≤ 1) :
   16*(4*s-1)^2 ≤ 32*s := by
 have hp := Rat.mul_nonneg h₀ (show 0 ≤ 1-(4*s-1) by grind)
 grind

theorem canonicalPlateauThreshold (d : Rat) (h : 8/3 ≤ 144*d) :
   1/54 ≤ d := by grind

end Bgs.NativeSharpNyquistFoldFinite
