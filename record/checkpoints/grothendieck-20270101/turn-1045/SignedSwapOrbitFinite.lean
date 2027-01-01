import Lean

namespace Bgs.SignedSwapOrbitFinite

/-- For an odd modulus the common winding has no nonzero 2-torsion.
    These elementary bounded kernels check the orbit and torsion arithmetic
    only; not the heat, spectral-angle, or variational statements. -/
def doubleZero (n : Nat) : List Nat :=
  (List.range n).filter (fun k => (2*k)%n == 0)

def centerZero (n : Nat) : List Nat :=
  (List.range n).filter (fun d => (2*d)%n == 0)

def step (p : Nat) (z : Nat × Nat) : Nat × Nat :=
  (z.2 % p, (p + z.2 - (z.1 % p)) % p)

def labels (p : Nat) : List (Nat × Nat) :=
  (List.range p).flatMap (fun x => (List.range p).map (fun y => (x,y)))

def iterateStep (p : Nat) (z : Nat × Nat) : Nat → Nat × Nat
  | 0 => z
  | k+1 => step p (iterateStep p z k)

def orbitSize (p : Nat) (z : Nat × Nat) : Nat :=
  ((List.range 6).map (iterateStep p z)).eraseDups.length

def allNonzeroSix (p : Nat) : Bool :=
  (labels p).all (fun z => if z == (0,0) then orbitSize p z == 1 else orbitSize p z == 6)

def negAfterThree (p : Nat) : Bool :=
  (labels p).all (fun z => step p (step p (step p z)) == ((p-z.1)%p,(p-z.2)%p))

theorem oddSwapThree : doubleZero 3 = [0] := by decide
theorem oddSwapFortyOne : doubleZero 41 = [0] := by decide
theorem evenSwapAdverse : doubleZero 6 = [0,3] := by decide
theorem oddCenterFortyOne : centerZero 41 = [0] := by decide
theorem evenCenterAdverse : centerZero 10 = [0,5] := by decide
set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem localSelfDualFive : allNonzeroSix 5 = true ∧ negAfterThree 5 = true := by decide
set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem localSelfDualEleven : allNonzeroSix 11 = true ∧ negAfterThree 11 = true := by decide

#print axioms oddSwapThree
#print axioms oddSwapFortyOne
#print axioms evenSwapAdverse
#print axioms oddCenterFortyOne
#print axioms evenCenterAdverse
#print axioms localSelfDualFive
#print axioms localSelfDualEleven
end Bgs.SignedSwapOrbitFinite
