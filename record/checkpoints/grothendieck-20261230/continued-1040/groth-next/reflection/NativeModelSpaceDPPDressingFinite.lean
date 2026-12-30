import Lean

/-! Finite algebraic kernels for positive Fourier degree tail and cross-arc
variance bound. No analytic DPP or weak stability theorem is formalized. -/
namespace Bgs.NativeModelSpaceDPPDressingFinite

theorem atomTail (p q : Rat) (h : p+q=1) : q=1-p := by grind

theorem minTwoBounds (x a b : Rat) (ha : x≤a) (hb : x≤b) :
    x≤min a b := by exact le_min ha hb

theorem shortRangeProduct (a h : Rat) (ha : 0≤a) (hh : 0≤h) (hha : h≤a) :
    min a h * h=h*h := by
  rw [min_eq_right hha]

theorem middleRangeProduct (a h L : Rat) (hah : a≤h) (hhL : h≤L) :
    min a h * min L h=a*h := by rw [min_eq_left hah, min_eq_right hhL]

theorem longRangeProduct (a L h : Rat) (hah : a≤h) (hLh : L≤h) :
    min a h * min L h=a*L := by rw [min_eq_left hah, min_eq_left hLh]

theorem symmetricDefect (a b : Rat) (ha : 0≤a) (hb : 0≤b) : (a+b)^2 ≥ a^2 := by
  have h := Rat.mul_nonneg a b
  have hh := Rat.mul_nonneg b b
  grind

#print axioms atomTail
#print axioms minTwoBounds
#print axioms shortRangeProduct
#print axioms middleRangeProduct
#print axioms longRangeProduct
#print axioms symmetricDefect
end Bgs.NativeModelSpaceDPPDressingFinite
