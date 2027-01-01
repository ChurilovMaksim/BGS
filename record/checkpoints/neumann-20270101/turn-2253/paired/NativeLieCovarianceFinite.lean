import Std
namespace LieCovFinite

/-- Raw nonnegative numerators with an unreduced common positive denominator.
The unconditional result is the diagonal Pauli algebra only. -/
structure D3 where
  x : Nat
  y : Nat
  z : Nat
  d : Nat
deriving DecidableEq, Repr
def zero : D3 := ⟨0,0,0,1⟩
def seed : D3 := ⟨1,1,0,2⟩
def same (t v : D3) : Bool :=
  t.x*v.d == v.x*t.d && t.y*v.d == v.y*t.d && t.z*v.d == v.z*t.d
def le3 (t v : D3) : Bool :=
  decide (t.x*v.d ≤ v.x*t.d ∧ t.y*v.d ≤ v.y*t.d ∧ t.z*v.d ≤ v.z*t.d)
def om (u v : D3) : D3 :=
  ⟨4*(u.y*v.z+u.z*v.y), 4*(u.x*v.z+u.z*v.x), 4*(u.x*v.y+u.y*v.x), u.d*v.d⟩
def rot (v : D3) : D3 := ⟨v.x+v.y,v.x+v.y,2*v.z,2*v.d⟩
def small (den : Nat) (v : D3) : D3 := ⟨v.x,v.y,v.z,den*v.d⟩
def plus (u v : D3) : D3 :=
  ⟨u.x*v.d+v.x*u.d,u.y*v.d+v.y*u.d,u.z*v.d+v.z*u.d,u.d*v.d⟩
/-- Fixed seed (1/2,1/2,0), a=1/128, b=1/1024; no division or rounding. -/
def step (v : D3) : D3 :=
  ⟨512*v.d*v.d+4*v.d*(v.x+v.y)+8*v.y*v.z,
   512*v.d*v.d+4*v.d*(v.x+v.y)+8*v.x*v.z,
   8*v.d*v.z+8*v.x*v.y,1024*v.d*v.d⟩
def run : Nat → D3 | 0 => zero | n+1 => step (run n)

theorem pos_d_step (v : D3) (hd : 0 < v.d) : 0 < (step v).d := by
  exact Nat.mul_pos (Nat.mul_pos (by decide) hd) hd
theorem pos_d_run (n : Nat) : 0 < (run n).d := by
  induction n with
  | zero => decide
  | succ k h => exact pos_d_step (run k) h
theorem missing_axis_general (x y d : Nat) (hx : 0 < x) (hy : 0 < y) :
    0 < (om ⟨x,y,0,d⟩ ⟨x,y,0,d⟩).z := by
  exact Nat.mul_pos (by decide) (Nat.add_pos_left (Nat.mul_pos hx hy) _)
theorem two_leaf_support_general (x y d : Nat) :
    (om ⟨x,y,0,d⟩ ⟨x,y,0,d⟩).x = 0 ∧ (om ⟨x,y,0,d⟩ ⟨x,y,0,d⟩).y = 0 := by
  simp [om]

theorem first : same (run 1) seed := by decide +kernel
theorem missing_axis : same (om seed seed) ⟨0,0,2,1⟩ := by decide +kernel
theorem rotation_keeps_seed : same (rot seed) seed := by decide +kernel
theorem second : same (run 2) ⟨258,258,1,512⟩ := by decide +kernel
theorem second_is_full : (run 2).x*(run 2).y*(run 2).z > 0 := by decide +kernel
theorem three_orders : le3 (run 0) (run 1) && le3 (run 1) (run 2) && le3 (run 2) (run 3) := by decide +kernel
theorem binary_three : le3 (small 1024 (om (run 3) (run 3))) (run 4) := by decide +kernel
theorem unary_three : le3 (small 128 (rot (run 3))) (run 4) := by decide +kernel
theorem joint_three : le3 (plus (small 128 (rot (run 3))) (small 1024 (om (run 3) (run 3)))) (run 4) := by decide +kernel
theorem recursion_three : same (plus seed (plus (small 128 (rot (run 3))) (small 1024 (om (run 3) (run 3))))) (run 4) := by decide +kernel
theorem tr_four : let v := run 4; v.d < v.x+v.y+v.z ∧ v.x+v.y+v.z ≤ 2*v.d := by decide +kernel
theorem coeff_variance : 1024 + 2*8 + 16 ≤ 2*1024 := by decide
theorem coeff_ward : 2*(2*8+128) < 1024 := by decide
theorem coeff_h : 3*(18*8+64) < 1024 := by decide

#print axioms pos_d_step
#print axioms pos_d_run
#print axioms missing_axis_general
#print axioms two_leaf_support_general
#print axioms first
#print axioms missing_axis
#print axioms rotation_keeps_seed
#print axioms second
#print axioms second_is_full
#print axioms three_orders
#print axioms binary_three
#print axioms unary_three
#print axioms joint_three
#print axioms recursion_three
#print axioms tr_four
#print axioms coeff_variance
#print axioms coeff_ward
#print axioms coeff_h
end LieCovFinite
