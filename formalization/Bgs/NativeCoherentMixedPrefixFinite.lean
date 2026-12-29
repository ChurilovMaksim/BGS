import Std
/-! Exact mixed-degree and directional Hermite coefficient kernel, not the
analytic asymptotic or full spectral theorem. -/
namespace Bgs.NativeCoherentMixedPrefixFinite
theorem totalDegreeStrict (a b k : Nat) (h : a+b+k ≤ 4) (hk : k≥1) : a+b<4 := by omega
theorem totalAfterNontrivial (a b k d : Nat) (h : a+b+k ≤ d) (hk : k≥1) : a+b<d := by omega
theorem pairedDegreeLoss (a b j : Nat) (h₁ : j≤a) (h₂ : j≤b) :
   (a-j)+(b-j)+2*j=a+b := by omega
theorem complexSquareRe (x y : Int) :
   (x*x-y*y)+(x*x+y*y)=2*x*x := by grind
theorem cubicAllCharges (x y : Int) :
    (x*x*x-3*x*y*y)+3*(x*x*x+x*y*y)=4*x*x*x := by grind
theorem hermiteTwoNorm : (3:Int)-2+1=2 := by decide
theorem cutoffOneExact : (2:Nat)^3=3+3+1+1 := by decide
theorem conjugatePair (a b c d : Int) :
  (a*c-b*d)+(a*c+b*d)=2*a*c := by grind
theorem pairedDownsetTop (a b j d : Nat) (ha : j≤a) (hb : j≤b)
    (ht : a+b=d) (hj : 0<j) : (a-j)+(b-j)<d := by omega
end Bgs.NativeCoherentMixedPrefixFinite
#print axioms Bgs.NativeCoherentMixedPrefixFinite.totalDegreeStrict
#print axioms Bgs.NativeCoherentMixedPrefixFinite.totalAfterNontrivial
#print axioms Bgs.NativeCoherentMixedPrefixFinite.pairedDegreeLoss
#print axioms Bgs.NativeCoherentMixedPrefixFinite.complexSquareRe
#print axioms Bgs.NativeCoherentMixedPrefixFinite.cubicAllCharges
#print axioms Bgs.NativeCoherentMixedPrefixFinite.hermiteTwoNorm
#print axioms Bgs.NativeCoherentMixedPrefixFinite.cutoffOneExact
#print axioms Bgs.NativeCoherentMixedPrefixFinite.conjugatePair
#print axioms Bgs.NativeCoherentMixedPrefixFinite.pairedDownsetTop
