import Std
/-! 11f97d1f finite exact phase/canonical budgets; no assertion of a formalized manifold proof. -/
namespace BGS.NativeEdge
theorem moveBack (u s t j : Int) (h:u= -(t-j)) (g:s= -j) : u+s= -t := by omega
theorem inverseAreaKernel (a b r : Int) : (a-b)+(b-r)=a-r := by omega
theorem relativeTwoFaces (a b : Int) (x:a≤74) (y:b≤74) : 199*(100-a)+199*(100-b)≥10348 := by omega
theorem relativeSingle (a : Int) (h:a≤74) : 199*(100-a)≥5174 := by omega
theorem amplitudeFloor : 9900>5174 := by decide
theorem positiveExcess (a b d : Int) (h:d≤a+b) : 2*d-2*(a+b)≤0 := by omega
theorem strongFieldErrorBelowOne (t : Int) (hl:t≥80) (hh:t≤100) :
 99*t-(100-t)*100≥5920 := by omega
theorem strongFieldErrorAboveOne (t : Int) (hl:t≥100):99*t≥9900 := by omega
theorem canonicalSpare (power : Int) (h:power≥10348):power-80>10150 := by omega
theorem onceSymmetricOnly (t k m : Int) (h:k=m-t): (m-k=t) ∧ (k-m= -t) := by omega
#print axioms moveBack
#print axioms inverseAreaKernel
#print axioms relativeTwoFaces
#print axioms relativeSingle
#print axioms amplitudeFloor
#print axioms positiveExcess
#print axioms strongFieldErrorBelowOne
#print axioms strongFieldErrorAboveOne
#print axioms canonicalSpare
#print axioms onceSymmetricOnly
end BGS.NativeEdge
