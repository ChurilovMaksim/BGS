/- Exact arithmetic for the variable-gap conditional prefix design. -/
import Std
namespace Bgs.MultipulsePrefixConditionalDesign

theorem widenedGapPrice (s k g d : Int) :
    k*(g+d)+(s-k-1)*g=(s-1)*g+k*d := by grind

theorem exactCylinders (q k suffix : Nat) :
    q^(k+suffix)=q^k*q^suffix := by simp [Nat.pow_add]

theorem prefixPrice (xs : List Nat) (e : Nat) (h : ∀ x∈xs,x≤e) :
    xs.sum≤xs.length*e := by
  induction xs with
  | nil => simp
  | cons x r ih =>
    have hx := h x (List.mem_cons_self ..)
    have hr := ih (fun y hy => h y (List.mem_cons_of_mem _ hy))
    simpa [List.sum_cons,List.length_cons,Nat.add_mul,Nat.add_comm] using Nat.add_le_add hr hx

theorem suffixFixedNoAccumulation (x y e : Nat) (hx : x≤8*e) (hy : 8*y≤x+8*e) :
    y≤2*e := by omega

end Bgs.MultipulsePrefixConditionalDesign
