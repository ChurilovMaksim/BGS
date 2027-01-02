import Lean
/-! Exact finite arithmetic of the dense-bin clipping proof. -/
namespace Bgs.ExponentialCUEClippingFinite
theorem highLow (a b k : Rat) (ha : 0≤a) (hab : k≤a) (hb : b≤k) :
    a*b≤a*a := Rat.mul_le_mul_of_nonneg_left (by grind) ha
theorem highHigh (a b : Rat) : 2*a*b≤a*a+b*b := by
  by_cases h : 0≤a-b
  · have hh := Rat.mul_nonneg h h
    grind
  · have h' : 0≤b-a := by grind
    have hh := Rat.mul_nonneg h' h'
    grind
theorem tailSuccessCount (n q a b : Nat) (hq : q≤a+b) (ha : a≤n) :
    q-n≤b := by omega
theorem clippingBinCount (K a : Nat) (h : a≤K+1) : a≤K+2 := by omega
theorem twoBinClipping (K a b : Nat) (ha : a≤K+1) (hb : b≤K+1) :
    a+b≤2*K+2 := by omega
theorem pairInteractionBudget (a b c : Rat) (ha : 0≤a) (hb : b≤c) :
    a*b≤a*c := Rat.mul_le_mul_of_nonneg_left hb ha
theorem expectedTailSplit (a b e : Rat) (ha : a≤e/3) (hb : b≤e/3) :
    a+b≤2*e/3 := by grind
theorem spectralNetTrace (r δ x : Rat) (ho : x≤r*δ) : x≤r*δ := ho
theorem goodBadMSE (e B p : Rat) (_he : 0≤e) (_hp : 0≤p) (_hB : 0≤B) :
    e*e*(1-p)+B*p≤e*e+B*p := by
  have he2 : 0≤e*e := Rat.mul_nonneg _he _he
  have h := Rat.mul_nonneg he2 _hp
  grind
#print axioms highLow
#print axioms highHigh
#print axioms tailSuccessCount
#print axioms clippingBinCount
#print axioms twoBinClipping
#print axioms pairInteractionBudget
#print axioms expectedTailSplit
#print axioms spectralNetTrace
#print axioms goodBadMSE
end Bgs.ExponentialCUEClippingFinite
