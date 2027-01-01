import Std
/-! Genuine finite arithmetic gates for 6a342553; no formalization of Poisson or native W6 FUP. -/
namespace ChirpCanonicalFinite

theorem singleStationaryAlias (lo hi den k l : Int) (hd : 0<den)
 (hspan : hi-lo<den) (hk0 : lo<k*den) (hk1 : k*den<hi)
 (hl0 : lo<l*den) (hl1 : l*den<hi) : k=l := by
 apply Classical.byContradiction
 intro hn
 by_cases h : k<l
 · have he : k+1≤l := by omega
   have hm := Int.mul_le_mul_of_nonneg_right he (by omega : 0≤den)
   grind
 · have he : l+1≤k := by omega
   have hm := Int.mul_le_mul_of_nonneg_right he (by omega : 0≤den)
   grind

theorem completeSquare (a c k x : Int) :
 (c*x+a-k)^2-(a-k)^2=c*(c*x*x+2*(a-k)*x) := by grind

theorem coherentCopyMass (d x y : Int) :
 (d*x)^2+(d*y)^2=d^2*(x^2+y^2) := by grind

theorem energyCalibration (D b K target : Nat) (he : D^2*b*K=target) :
  K*b*D^2=target := by grind

theorem lostBackgroundCross (x y e f : Int) :
 (x+e)^2+(y+f)^2-(x^2+y^2)=2*(x*e+y*f)+e^2+f^2 := by grind

theorem backgroundSeatCount (d b s N : Nat) (h : d*b+s≤N) :
 N-d*b-s+d*b+s=N := by omega

theorem matchedPlusErrors (goal carrier approx err : Int)
 (h : err=carrier-approx) : goal-approx-err+carrier=goal := by omega

theorem supportBudget (D a eps : Nat) (h : 4*D≤a*eps) :
 D+D+D+D≤a*eps := by omega

theorem definiteSelectedInterval (a b k : Int) (h1 : a<k) (h2 : k<b) :
 a+2≤b := by omega

theorem noCoherentDiagonalChange (x y d : Int) :
 (d*x)^2+(d*y)^2-(d^2*(x^2+y^2))=0 := by grind

#print axioms singleStationaryAlias
#print axioms completeSquare
#print axioms coherentCopyMass
#print axioms energyCalibration
#print axioms lostBackgroundCross
#print axioms backgroundSeatCount
#print axioms matchedPlusErrors
#print axioms supportBudget
#print axioms definiteSelectedInterval
#print axioms noCoherentDiagonalChange
end ChirpCanonicalFinite
