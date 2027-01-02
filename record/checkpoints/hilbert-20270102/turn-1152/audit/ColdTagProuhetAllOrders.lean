import Std
/-! All-order scalar generating-polynomial factorization. The analytic tagged-cold
posterior and its Gevrey bounds are not claimed formalized in this file. -/
namespace Bgs.ColdTagProuhet
def geom (x : Int) : Nat → Int
 | 0 => 0
 | k+1 => geom x k + x^k
def generating (x : Int) : Nat → Int
 | 0 => 1
 | n+1 => generating x n * (1-x^(2^n : Nat))
def reduced (x : Int) : Nat → Int
 | 0 => 1
 | n+1 => reduced x n * geom x (2^n)
def tri : Nat → Nat
 | 0 => 0
 | n+1 => tri n+n
theorem geometric_reduction (x : Int) (n : Nat) :
    (1-x)*geom x n = 1-x^n := by
  induction n with
  | zero => simp [geom]
  | succ k ih =>
    rw [geom, Int.pow_succ]; grind
theorem generating_all_orders (x : Int) (n : Nat) :
    generating x n = (1-x)^n * reduced x n := by
  induction n with
  | zero => simp [generating, reduced]
  | succ k ih =>
    rw [generating, reduced, ih, ← geometric_reduction, Int.pow_succ]; grind
theorem geom_at_one (n : Nat) : geom 1 n = (n:Int) := by
  induction n with
  | zero => rfl
  | succ k ih => simp [geom, ih, Int.one_pow]
theorem first_nonzero_factor (n : Nat) :
    reduced 1 n=(2:Int)^(tri n) := by
  induction n with
  | zero => simp [reduced,tri]
  | succ k ih =>
    rw [reduced, ih, geom_at_one, tri, Int.pow_add]; simp
theorem balanced_shape_pair (s : Bool) :
    (if s then 2 else 1)+(if s then 1 else 2)=3 := by cases s <;> decide
theorem half_block_odd_repair (k : Nat) : 6*k+1=2*(3*k)+1 := by omega
theorem second_order_factor (x : Int) :
 (1-x)*(1-x^2)=(1-x)^2*(1+x) := by grind
theorem opposite_error_probability (q t : Int) :
   q*(t-q)=(t-q)*(t-(t-q)) := by grind
#print axioms geometric_reduction
#print axioms generating_all_orders
#print axioms geom_at_one
#print axioms first_nonzero_factor
#print axioms balanced_shape_pair
#print axioms half_block_odd_repair
#print axioms second_order_factor
#print axioms opposite_error_probability
end Bgs.ColdTagProuhet
