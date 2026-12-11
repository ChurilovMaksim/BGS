import Lean
set_option maxRecDepth 10000
set_option maxHeartbeats 10000000
namespace BGS.BinaryShiftGap

def action (x y : Int) := 3*x*x-2*x*y+3*y*y

theorem shiftedAction (x y : Int) : action (x-4) (y-4)-action x y = -16*(x+y)+64 := by
  unfold action
  grind

theorem rawMatchesDFT (x z : Int) : 2*(x+z-4) = 2*(x-2)+2*(z-2) := by omega

theorem uniqueContinuumFirstLag (k u D : Int) (hu : 0 < u)
   (hl : 2*u < D-1) (hr : D-1 < 3*u) : k*u ≠ D-1 := by
  intro h
  by_cases hk : k ≤ 2
  · have t : 0 ≤ (2-k)*u := Int.mul_nonneg (by omega) (by omega)
    grind
  · have t : 0 ≤ (k-3)*u := Int.mul_nonneg (by omega) (by omega)
    grind

theorem pellInvariant (d u : Int) : (3*d+8*u)^2-8*(d+3*u)^2=d^2-8*u^2 := by grind
example : (3*(-2:Int)-2*(-4), -4*(-2:Int)+3*(-4)) = (2,-4) := by decide
example : 4800+4*8 < 5000 := by decide
def du : Nat → Nat × Nat
  | 0 => (1,0)
  | n+1 => let (d,u) := du n; (3*d+8*u,d+3*u)

theorem oddSmallGridRevivals :
  ((du 6).1%5,(du 6).2%5,(du 5).1%41,(du 5).2%41)=(1,0,1,0) := by decide

theorem twentyLagControl : (du 20).2 = 361786555939836 ∧
  112*((du 20).2)^2*10^6 < 9163*(4*10^16)^2 := by decide

theorem ninetyTwoLagControl :
  2*(du 92).1 < 10^73 ∧ (du 92).1+3*(du 92).2 < 3*10^70 := by decide

#print axioms oddSmallGridRevivals
#print axioms twentyLagControl
#print axioms ninetyTwoLagControl
#print axioms shiftedAction
#print axioms rawMatchesDFT
#print axioms uniqueContinuumFirstLag
#print axioms pellInvariant
end BGS.BinaryShiftGap
