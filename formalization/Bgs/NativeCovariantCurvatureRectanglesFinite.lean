import Std
/- Finite arithmetic kernels for b4b0e3b9; not a formalization of the
   actual smooth connection or curvature distribution. -/
namespace BGS.NativeCovariantCurvatureRectanglesFinite

theorem twoShoreProjectiveBudget (a b c : Nat) (h : c≤a+b) :
    c≤a+b ∧ c≤2*(max a b) := by
  constructor
  · exact h
  · have x := Nat.le_max_left a b
    have y := Nat.le_max_right a b
    omega

theorem productCommutatorBudget (a b c : Nat) (ha : a≤c) (hb : b≤c) :
    a+b≤2*c := by omega

theorem adjointScalarDefect (a b : Nat) :
    (b-a)*b ≤ (b-a)*(b+a) := by
  exact Nat.mul_le_mul_left (b-a) (Nat.le_add_right b a)

theorem mollifierTransferBudget (r err norm : Nat) (h : 2*err≤r) (g : r≤norm+err) :
    r≤2*norm := by omega

end BGS.NativeCovariantCurvatureRectanglesFinite
