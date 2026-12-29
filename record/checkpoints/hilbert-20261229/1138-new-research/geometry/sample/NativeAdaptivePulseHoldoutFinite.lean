import Std
namespace Bgs.NativeAdaptivePulseHoldoutFinite
theorem twoByTwoDet (a b c : Int) :
   (1+a)*(1+b)-c*c=1+a+b+(a*b-c*c) := by grind
theorem deletedBlock (n r a b : Int) :
   r*(n-r)*a+r*r*a=n*r*a := by grind
theorem commonDiagonal (a b c d : Int) (h : a≤c+d) (h' : c≤b+d) : a≤b+2*d := by omega
theorem splitAfterTwo (k n m : Nat) (h : n+2*k<m) : n<m-2*k := by omega
theorem growingLeftover (m k l : Nat) (h : l+k≤m) : l≤m-k := by omega
end Bgs.NativeAdaptivePulseHoldoutFinite
#print axioms Bgs.NativeAdaptivePulseHoldoutFinite.twoByTwoDet
#print axioms Bgs.NativeAdaptivePulseHoldoutFinite.deletedBlock
#print axioms Bgs.NativeAdaptivePulseHoldoutFinite.commonDiagonal
#print axioms Bgs.NativeAdaptivePulseHoldoutFinite.splitAfterTwo
#print axioms Bgs.NativeAdaptivePulseHoldoutFinite.growingLeftover
