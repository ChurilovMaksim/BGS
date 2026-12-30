import Lean

/-! Finite algebraic kernels for positive Fourier degree tail and cross-arc
variance bound. No analytic DPP or weak stability theorem is formalized. -/
namespace Bgs.NativeModelSpaceDPPDressingFinite

theorem atomTail (p q : Rat) (h : p+q=1) : q=1-p := by grind

theorem minTwoBounds (x a b : Rat) (ha : x≤a) (hb : x≤b) :
    x≤min a b := by rw [Rat.min_def]; split <;> assumption

theorem shortRangeProduct (a h : Rat) (hha : h≤a) :
    min a h * h=h*h := by
  rw [Rat.min_def]; split <;> grind

theorem middleRangeProduct (a h L : Rat) (hah : a≤h) (hhL : h≤L) :
    min a h * min L h=a*h := by simp only [Rat.min_def, if_pos hah]; split <;> grind

theorem longRangeProduct (a L h : Rat) (hah : a≤h) (hLh : L≤h) :
    min a h * min L h=a*L := by simp only [Rat.min_def, if_pos hah, if_pos hLh]

theorem symmetricDefect (a b : Rat) (ha : 0≤a) (hb : 0≤b) : (a+b)^2 ≥ a^2 := by
  have h := Rat.mul_nonneg ha hb
  have hh := Rat.mul_nonneg hb hb
  grind

#print axioms atomTail
#print axioms minTwoBounds
#print axioms shortRangeProduct
#print axioms middleRangeProduct
#print axioms longRangeProduct
#print axioms symmetricDefect
end Bgs.NativeModelSpaceDPPDressingFinite
