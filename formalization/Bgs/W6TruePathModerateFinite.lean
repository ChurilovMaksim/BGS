import Std
/-! Exact finite chronological and cyclic endpoint statements used in the moderate-deviation proof. -/
namespace Bgs.W6TruePathModerate

theorem cyclicWrap (pre mid post : Int) :
    (pre+mid+post)+pre-pre=pre+mid+post := by omega

theorem intervalCenteredCut (a b center n l : Int) :
    (a+b)-(n+l)*center=(a-n*center)+(b-l*center) := by
  simp [Int.add_mul]; omega

theorem removeIntervalBudget (n l t : Nat) (h : l≤n) :
    (n-l)*t+l*t=n*t := by rw [← Nat.add_mul, Nat.sub_add_cancel h]

def cost (weights : List Nat) := weights.sum
theorem cyclicEnergy (a b : List Nat) : cost (a++b)=cost (b++a) := by
  simp [cost,Nat.add_comm]

theorem closedEndpointCanHidePositiveMotion (j : Int) :
    j+j+(-j)+(-j)=0 := by omega

end Bgs.W6TruePathModerate
#print axioms Bgs.W6TruePathModerate.cyclicWrap
#print axioms Bgs.W6TruePathModerate.intervalCenteredCut
#print axioms Bgs.W6TruePathModerate.removeIntervalBudget
#print axioms Bgs.W6TruePathModerate.cyclicEnergy
#print axioms Bgs.W6TruePathModerate.closedEndpointCanHidePositiveMotion
