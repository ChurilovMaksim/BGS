import Std
/-! Finite modular base-tile guards for the actual position half-character
Jacobi spectrum. The analytic normalization/gluing and monodromy proof is
separate. Kernel computation only, no native_decide. -/
namespace Bgs.NativeQHalfResidueFinite
set_option maxHeartbeats 0
set_option maxRecDepth 100000
abbrev P := List Nat

def p := 41
def z : P := List.replicate 42 0
def cst (a : Nat) : P := (a%p) :: List.replicate 41 0
def add (a b : P) : P := List.zipWith (fun x y => (x+y)%p) a b
def sub (a b : P) : P := List.zipWith (fun x y => (x+p-y)%p) a b
def sm (a : Nat) (b : P) : P := b.map (fun x => a*x%p)
def shift (a : P) : P := 0 :: a.take 41
abbrev Pair := P × P
abbrev State := Pair × Pair × Pair × Pair

def initial : State :=
 let h := 21; let c := 33
 ((cst 1,z),(shift (cst 1),cst (p-c*h^3%p)),(z,z),(z,cst (p-3*c*h*h%p)))

def step (s : State) (i : Nat) : State :=
 let ((P0,P01),(P1,P11),(U0,U01),(U1,U11)) := s
 let j := i+1; let t := (j+21)%p
 let d := 33*t^3%p; let du := 3*33*t^2%p
 let b := 36*j^2%p; let bu := 2*36*j%p
 let P2 := sub (shift P1) (sm (b*b) P0)
 let P21 := sub (sub (shift P11) (sm d P1)) (sm (b*b) P01)
 let U2 := sub (sub (shift U1) (sm (b*b) U0)) (sm (2*b*bu) P0)
 let U21 := sub (sub (sub (sub (shift U11) (sm d U1)) (sm du P1)) (sm (b*b) U01)) (sm (2*b*bu) P01)
 ((P1,P11),(P2,P21),(U1,U11),(U2,U21))

def fin : State := (List.range 40).foldl step initial

def chi0 : P := fin.2.1.1
def deriv0 : P := fin.2.2.2.1
def deriv1 : P := fin.2.2.2.2

def expected : P := (List.range 42).map (fun i =>
  match i with | 1=>7 | 3=>14 | 5=>11 | 7=>36 | 9=>19 | 11=>35 | 13=>26 | 15=>29 | 17=>1 | 19=>35 | 21=>21 | 41=>1 | _=>0)

theorem leading_characteristic : chi0=expected := by decide
theorem translation_derivative_zero : deriv0=z := by decide
theorem translation_derivative_first : deriv1=cst 39 := by decide
-- Strict cubic sign margin 6*(1/50)^2*(77/50) < 273/20000.
theorem cubic_margin : (6*77*20000 : Nat) < 273*50^3 := by decide
-- Gluing base Q=41: E0=80>G=41, delta val>=119, derivative gain>=79.
theorem base_gluing_gate : (2*41-2 : Nat)>41 ∧ (3*41-4 : Nat)>41 ∧ (2*41-3 : Nat)>1 := by decide

end Bgs.NativeQHalfResidueFinite
#print axioms Bgs.NativeQHalfResidueFinite.leading_characteristic
#print axioms Bgs.NativeQHalfResidueFinite.translation_derivative_zero
#print axioms Bgs.NativeQHalfResidueFinite.translation_derivative_first
#print axioms Bgs.NativeQHalfResidueFinite.cubic_margin
