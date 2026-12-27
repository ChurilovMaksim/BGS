import Std
/-! Finite binary relation/sign controls for the elementary abelian deck
circuit inverse. No claim to formalize its general operator proof. -/
namespace Bgs.ElementaryAbelianDeckCircuitFinite
set_option maxHeartbeats 0
set_option maxRecDepth 10000

def weights (n m : Nat) : Nat := ((List.range n).filter (fun j => m.testBit j)).length
def chooseXor (C : List Nat) (m : Nat) : Nat :=
  ((List.range C.length).filter (fun j => m.testBit j)).foldl (fun x j => Nat.xor x (C[j]?.getD 0)) 0
def relationMasks (C : List Nat) : List Nat :=
  (List.range (2^C.length)).filter (fun m => chooseXor C m == 0)
def shortRelations (C : List Nat) (D : Nat) : List Nat :=
  (relationMasks C).filter (fun m => weights C.length m ≤ D)
def binarySpan (C : List Nat) : List Nat :=
  C.foldl (fun acc x => (acc ++ acc.map (fun y => Nat.xor x y)).eraseDups) [0]
def dotParity (n a b : Nat) : Nat :=
  ((List.range n).filter (fun j => a.testBit j && b.testBit j)).length % 2
def signCount (C : List Nat) (D : Nat) : Nat :=
  ((List.range (2^C.length)).filter (fun b => (shortRelations C D).all (fun a => dotParity C.length a b == 0))).length
def hasRepresentation (C : List Nat) (chi cap : Nat) : Bool :=
  (List.range (2^C.length)).any (fun m => chooseXor C m == chi && weights C.length m ≤ cap)

def full2 : List Nat := [1,2,3]
def full3 : List Nat := [1,2,3,4,5,6,7]
def circuit3 : List Nat := [1,2,4,7]
def circuit4 : List Nat := [1,2,4,8,15]

theorem full2_relation : relationMasks full2 = [0,7] := by decide
theorem full2_sign_list : signCount full2 2=8 ∧ signCount full2 3=4 := by decide
theorem circuit3_relation : relationMasks circuit3=[0,15] := by decide
theorem circuit3_sign_list : signCount circuit3 3=16 ∧ signCount circuit3 4=8 := by decide
theorem circuit4_relation : relationMasks circuit4=[0,31] := by decide
theorem circuit4_cutoff : shortRelations circuit4 4=[0] ∧ shortRelations circuit4 5=[0,31] := by decide
theorem full3_cubic_span : (binarySpan (shortRelations full3 3)).length=16 ∧ (relationMasks full3).length=16 := by decide
theorem inactive_detectability : hasRepresentation [1,2] 3 1=false ∧ hasRepresentation [1,2] 3 2=true ∧ hasRepresentation [1,2] 4 2=false := by decide
end Bgs.ElementaryAbelianDeckCircuitFinite
#print axioms Bgs.ElementaryAbelianDeckCircuitFinite.full2_sign_list
#print axioms Bgs.ElementaryAbelianDeckCircuitFinite.circuit3_sign_list
#print axioms Bgs.ElementaryAbelianDeckCircuitFinite.full3_cubic_span
#print axioms Bgs.ElementaryAbelianDeckCircuitFinite.inactive_detectability
