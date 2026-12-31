import Lean

/-! Bounded real algebra, not the Lévy semigroup, Fourier Parseval, or limsup. -/
namespace Bgs.GaugeFreeLowBandConservationFinite

theorem squareIncrement (x y dx dy : Rat) :
    (x+dx)^2+(y+dy)^2-x*x-y*y
      = 2*(x*dx+y*dy)+dx*dx+dy*dy := by grind

theorem minGram (a b : Nat) :
    a+b-(if a≤b then b-a else a-b) = 2*min a b := by
  by_cases h : a≤b
  · simp [h, Nat.min_eq_left h]; omega
  · have hb : b≤a := by omega
    simp [h, Nat.min_eq_right hb]; omega

theorem divideBandError (η t c : Rat) (hη : η ≠ 0) :
    c*t*η*η/η=c*t*η := by grind

#print axioms squareIncrement
#print axioms minGram
#print axioms divideBandError
end Bgs.GaugeFreeLowBandConservationFinite
