import Std
/-! Finite occupation and concentration arithmetic, not the analytic local CLT. -/
namespace Bgs.NativeJointLateMomentFinite
set_option maxRecDepth 10000
set_option maxHeartbeats 0
set_option maxHeartbeats 0
def words (n : Nat) : Nat → List (List Nat)
 | 0 => [[]]
 | r+1 => (words n r).flatMap fun w => (List.range n).map fun i => i::w
def cnt (w : List Nat) (i : Nat) := (w.filter fun j => j==i).length
def equalCount (n : Nat) (a b : List Nat) : Bool :=
 (List.range n).all (fun i => cnt a i==cnt b i)
def momentNumerator (n r : Nat) : Nat :=
 ((words n r).flatMap fun a => (words n r).filter (equalCount n a)).length
theorem firstMoment : (List.range 8).all (fun k => momentNumerator (k+1) 1 == k+1) = true := by decide
theorem secondMoment : (List.range 8).all (fun k =>
 momentNumerator (k+1) 2 + (k+1) == 2*(k+1)^2) = true := by decide
theorem mgfOpt : (32 : Nat)*8=16^2 := by decide
#print axioms firstMoment
#print axioms secondMoment
#print axioms mgfOpt
end Bgs.NativeJointLateMomentFinite
