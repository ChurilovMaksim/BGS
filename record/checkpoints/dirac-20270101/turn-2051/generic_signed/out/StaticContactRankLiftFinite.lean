import Std
import Std.Tactic

/-! Finite algebra/arithmetic complement to exact static contact dilation.
The matrix factorization and unitary alignment proof is in the written theorem. -/
namespace Bgs.StaticContactRankLift

theorem clock_product (a b k : Rat) :
  1-(1-a)*(1-b)+a*b-a*k*b = a+b-a*k*b := by grind

theorem contact_seam (a b k : Rat) :
  (1-a-b+a*k*b)-(1-a)*(1-b)=a*(k-1)*b := by grind

theorem two_endpoint_signs (a b c : Rat) :
  (-a)*b*(-c)=a*b*c := by grind

theorem rank_lift_budget (r r0 h rw : Nat)
    (hh:h≤4*r0) (hw:rw≤r+2*h) : rw≤r+8*r0 := by omega

theorem primitive_ratio_budget (r r0 h d : Nat)
    (hh:h≤4*r0) (hd:d≤r+r0+4*h) : d≤r+17*r0 := by omega

theorem pair_budget (d e r : Nat) (h:r≤d+e) : r≤d+e := h

theorem pair_contact_rank (N z : Nat) (h : z+1=N) : z=N-1 := by omega

#print axioms clock_product
#print axioms contact_seam
#print axioms rank_lift_budget
#print axioms primitive_ratio_budget
end Bgs.StaticContactRankLift
