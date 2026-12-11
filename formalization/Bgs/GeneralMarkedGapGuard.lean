import Lean.Elab.Tactic.Omega

/-! Exact carrier identities behind the order-one marked gap response.
No analytic Weyl estimate or limiting gap law is formalized. -/
namespace Bgs.GeneralMarkedGap

theorem first_carrier (a b c d : Int) (h : a*d-b*c=1) :
    a*(1-d)+b*c = a-1 := by
  rw [Int.mul_sub,Int.mul_one]
  omega

theorem preserved_displacement (c d : Int) : c*(1-d)+d*c=c := by
  rw [Int.mul_sub,Int.mul_one,Int.mul_comm d c]
  omega

theorem frequency_difference (a d : Int) : (a-1)-(1-d)=a+d-2 := by omega

theorem odd_grid_no_cosine_zero (r j n m : Int) (h : n % 2 = 1) :
    2*r*j ≠ n*(2*m+1) := by
  intro e
  have v := congrArg (fun x : Int => x % 2) e
  have left : (2*r*j) % 2 = 0 := by
    rw [Int.mul_assoc]
    simp
  have right : (n*(2*m+1)) % 2 = 1 := by
    rw [Int.mul_emod, h, Int.one_mul]
    omega
  omega
end Bgs.GeneralMarkedGap

#print axioms Bgs.GeneralMarkedGap.first_carrier
#print axioms Bgs.GeneralMarkedGap.preserved_displacement
#print axioms Bgs.GeneralMarkedGap.frequency_difference
#print axioms Bgs.GeneralMarkedGap.odd_grid_no_cosine_zero
