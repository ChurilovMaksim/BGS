import Std

/-! Finite exact arithmetic at the interfaces of the anisotropic and
algebraic arguments. No transcendence or operator theorem is formalized. -/

set_option autoImplicit false
set_option maxHeartbeats 8000000
namespace Bgs.NativeAlgebraicParameterRigidityGuard

theorem undershoot_boxes :
    (7 : Nat)^2 < 2*5^2 ∧ 4*(5-1) > 3*5 ∧
    4-1 = 3 ∧ (4 : Nat)+(-1 : Int) = 3 := by decide

def relation (a b : Int) : Int := a-b

theorem repeated_and_proper_examples :
    relation 1 1 = 0 ∧
    ([relation 1 3,relation 1 9,relation 3 1,relation 3 9,
      relation 9 1,relation 9 3].all (fun n => decide (n ≠ 0))) = true := by decide

def ord (N k c : Nat) : Nat := N / Nat.gcd N (Nat.gcd k c)

def scalarSignOdd (N k c : Nat) : Bool :=
  let d := ord N k c
  decide ((N * ((d*k)/N) * ((d*c)/N)) % 2 = 1)

theorem ordinary_cycle_examples :
    ord 9 3 3 = 3 ∧ 9 / ord 9 3 3 = 3 ∧ scalarSignOdd 9 3 3 = true ∧
    ord 9 0 3 = 3 ∧ scalarSignOdd 9 0 3 = false ∧
    ord 15 3 6 = 5 ∧ 15 / ord 15 3 6 = 3 ∧
    ord 21 7 14 = 3 ∧ 21 / ord 21 7 14 = 7 := by decide

/-- Semantic exponent class (a+b sqrt(2)) for the toy Weyl cycle. -/
def cubeExponent (a b c : Int × Int) : Int × Int :=
  (a.1+b.1+c.1,a.2+b.2+c.2)

theorem grouped_cycle_and_inverse :
    cubeExponent (1,0) (1,0) (0,1) = (2,1) ∧
    cubeExponent (0,1) (1,0) (1,0) = (2,1) ∧
    cubeExponent (2,1) (-2,-1) (0,0) = (0,0) := by decide

#print axioms undershoot_boxes
#print axioms repeated_and_proper_examples
#print axioms ordinary_cycle_examples
#print axioms grouped_cycle_and_inverse

end Bgs.NativeAlgebraicParameterRigidityGuard
