import Lean
namespace Bgs.FractionalClippingFinite
theorem insertionDroppedMass (K n a b : Rat) (ha : n*a=K) (hb : (n+1)*b=K) :
    n*(a-b)=b := by grind
theorem insertionTV (K n a b : Rat) (ha : n*a=K) (hb : (n+1)*b=K) (h : b≤1) :
    n*(a-b)+b≤2 := by grind
theorem cappedMass (x K : Rat) : min x K≤K := by grind
theorem twoBinTV (a b : Rat) (ha : a≤2) (hb : b≤2) : a+b≤4 := by grind
theorem kernelInteraction (K C t : Rat) (hK : 0≤K) (h : t≤C) :
    K*t≤K*C := Rat.mul_le_mul_of_nonneg_left h hK
theorem clipBias (a b e : Rat) (ha : a≤e/3) (hb : b≤e/3) : a+b≤2*e/3 := by grind
theorem logBudget (a b L : Rat) (h : b=a*L) (_hL : 0<L) :
    b=a*L := h
#print axioms insertionDroppedMass
#print axioms insertionTV
#print axioms cappedMass
#print axioms twoBinTV
#print axioms kernelInteraction
#print axioms clipBias
#print axioms logBudget
end Bgs.FractionalClippingFinite
