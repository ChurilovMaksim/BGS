import Lean
/-! Exact arithmetic of the critical interpolation and the rank count. Not a formal proof of scalar compression, nonlinear eigenphases or BGS universality. -/
namespace Bgs.NativeCriticalPlanckClusterFinite
theorem criticalDifference (r : Rat) : 2*(2*r-3)^2-r*(r-1)=(r-2)*(7*r-9) := by grind
theorem endpointBound (r : Rat) (h : 2 ≤ r) : r*(r-1) ≤ 2*(2*r-3)^2 := by
   have h1 : 0 ≤ r-2 := by grind
   have h2 : 0 ≤ 7*r-9 := by grind
   have h3 := Rat.mul_nonneg h1 h2
   have h4 := criticalDifference r
   grind
theorem criticalDoublet : 2*(2*(2:Rat)-3)^2=2*(2-1) := by grind
theorem chordFraction (r : Rat) (h : 2 ≤ r) : r-1 ≤ 3*(2*r/3-1) := by grind
theorem threeDirectionRayleigh (x y z a : Rat) (hx : x ≤ a) (hy : y ≤ a) (hz : z ≤ a) :
    x+y+z ≤ 3*a := by grind
theorem covarianceCount (a c n : Rat) (hn : 0<n) (hc : c/n ≤ 3*a) : c ≤ 3*n*a := by
    have q := Rat.mul_le_mul_of_nonneg_right hc (Rat.le_of_lt hn)
    have he : c/n*n = c := Rat.div_mul_cancel (by grind)
    rw [he] at q
    grind
theorem frameRadonMass (a b c d : Rat) (h : a+b+c+d=0) : a+b=(-c)+(-d) := by grind
theorem tracelessOffset (h m a : Rat) : (h+a)-(m+a)=h-m := by grind
theorem squareRootFallbackCount (m : Nat) :
    (m+1)^2+1=(m+1)*(m+1)+1 := by grind
theorem sharpLinearCount (r : Nat) (h : r≥2) : (r-2)+2=r := by omega
theorem separatedBallPrice (k : Nat) (h : k≥1) : k-1+1=k := by omega
#print axioms criticalDifference
#print axioms endpointBound
#print axioms criticalDoublet
#print axioms chordFraction
#print axioms threeDirectionRayleigh
#print axioms covarianceCount
#print axioms frameRadonMass
#print axioms tracelessOffset
#print axioms squareRootFallbackCount
#print axioms sharpLinearCount
#print axioms separatedBallPrice
end Bgs.NativeCriticalPlanckClusterFinite
