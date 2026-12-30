import Lean
/-! Exact algebraic portions of the unpinched soft-log estimate, not the group SDE. -/
namespace Bgs.UnpinchedSoftLogAllPairsFinite
theorem tripleCotRewrite (x y z : Rat) (h : x*y+y*z+z*x=1) :
  x*(y+z)=1-y*z := by grind
theorem weightedOpposite (p n m A B C : Rat) (h : p=n+m+1)
    (hn:0≤n) (hm:0≤m) (ha:0≤A) (hb:B≤A) (hc:C≤A) :
    0≤p*A-n*B-m*C := by
   subst p
   have he : (n+m+1)*A = n*A + m*A + A := by grind
   rw [he]
   have h1 := Rat.mul_le_mul_of_nonneg_left hb hn
   have h2 := Rat.mul_le_mul_of_nonneg_left hc hm
   grind
theorem softShape (a x : Rat) : (1+x^2)-(1+a*x^2)=(1-a)*x^2 := by grind
theorem pairNumerator (a x : Rat) :
   2*x^2*(1+a*x^2)-(1+x^2)*(1-a*x^2)
      -(x^2*(1+a*x^2)-1)=a*x^2+2*a*x^4 := by grind
theorem radialMeanGeom (v w : Rat) : 0 ≤ (v-w)^2 := by
   by_cases h : 0 ≤ v-w
   · have k := Rat.mul_nonneg h h
     grind
   · have k := Rat.mul_nonneg (a := w-v) (b := w-v) (by grind) (by grind)
     grind
theorem combineDefects (s eps : Rat) :
   (s-3*eps*s)-eps*s=(1-4*eps)*s := by grind
theorem cotCountConstant (n : Rat) :
  2*(n*(n-1)/2)+3*(n*(n-1)*(n-2)/6)=n^2*(n-1)/2 := by grind
theorem topClockCoefficient (z : Int) :
   (41*z)^2-z^2=1680*z^2 := by grind
theorem budget28guards : (8:Nat)*(1000+4*(22000+9*9211)) < 25*7*20000 := by decide
theorem rareTimeConst : (8:Nat)*(1000+4*(750000+9*9211)) < 200*7*20000 := by decide
#print axioms tripleCotRewrite
#print axioms weightedOpposite
#print axioms softShape
#print axioms pairNumerator
#print axioms radialMeanGeom
#print axioms combineDefects
#print axioms cotCountConstant
#print axioms topClockCoefficient
#print axioms budget28guards
#print axioms rareTimeConst
end Bgs.UnpinchedSoftLogAllPairsFinite
