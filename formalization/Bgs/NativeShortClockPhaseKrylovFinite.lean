import Lean

/-! Finite algebra at the compact window and space-time Gram stages of
TRACE-2035. No concentration, asymptotic BGS law, or full complex spectral
calculus is deduced in this file. -/
namespace Bgs.NativeShortClockPhaseKrylovFinite

/-- The nonnegative Fourier-coefficient numerators are at most m;
the energy list stores independent nonnegative test weights. -/
def windowEnergy : List (Nat × Nat) → Nat
  | [] => 0
  | (b,e)::rest => b*b*e + windowEnergy rest

def totalEnergy : List (Nat × Nat) → Nat
  | [] => 0
  | (_,e)::rest => e + totalEnergy rest

/-- If every coefficient is at most 1/m (the integer numerator is b
and the denominator is m^2), removing the Fourier weights costs m^2. -/
theorem window_cap (m : Nat) (xs : List (Nat × Nat))
    (cap : ∀ a ∈ xs, a.1 ≤ m) :
    windowEnergy xs ≤ m*m*totalEnergy xs := by
  induction xs with
  | nil => simp [windowEnergy,totalEnergy]
  | cons a rest ih =>
    obtain ⟨b,e⟩ := a
    have hb : b ≤ m := cap (b,e) (by simp)
    have ht : ∀ a ∈ rest, a.1 ≤ m := by
      intro a ha
      exact cap a (by simp [ha])
    have h1 := Nat.mul_le_mul_right e (Nat.mul_le_mul hb hb)
    have h2 := ih ht
    simp only [windowEnergy,totalEnergy,Nat.mul_add]
    omega

/-- The analytic bump is a square of a length-m sum, and the shifted
Gram uses one extra clock. Subtracting the shift in the wrong order
would change a genuinely complex cross-return. -/
theorem shift_cutoff (d t s : Int) (ht : 0 ≤ t ∧ t ≤ d)
    (hs : 0 ≤ s ∧ s ≤ d) : -(d+1) ≤ t+1-s ∧ t+1-s ≤ d+1 := by omega

/-- If total far norm is at most half the near norm, reverse triangle
retains at least one quarter of the near squared norm. -/
theorem shell_margin (near far full : Rat) (hn : 0 ≤ near)
    (ht : 2*far ≤ near) (hl : near-far ≤ full) :
    near*near ≤ 4*(full*full) := by
  have p : near ≤ 2*full := by grind
  have q : 0 ≤ 2*full := by grind
  have h0 := Rat.mul_le_mul_of_nonneg_right p hn
  have h1 := Rat.mul_le_mul_of_nonneg_left p q
  grind

/-- The noisy top-N compression still has a strictly positive lower
spectral bound without a physical eigenangle gap. -/
theorem gram_floor (floor err observed : Rat) (hf : 0 < floor)
    (he : 2*err ≤ floor) (ho : floor-err ≤ observed) :
    0 < observed ∧ floor ≤ 2*observed := by grind

end Bgs.NativeShortClockPhaseKrylovFinite

#print axioms Bgs.NativeShortClockPhaseKrylovFinite.window_cap
#print axioms Bgs.NativeShortClockPhaseKrylovFinite.shift_cutoff
#print axioms Bgs.NativeShortClockPhaseKrylovFinite.shell_margin
#print axioms Bgs.NativeShortClockPhaseKrylovFinite.gram_floor
