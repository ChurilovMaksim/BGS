import Std
import Init.Omega

/-! Exact finite guards for the colored block matching identity. -/
namespace Bgs.NativeGinibreMatchingGuard

abbrev Pairing := List (Nat × Nat)

def pairs : Nat → List Nat → List Pairing
  | 0, xs => if xs.isEmpty then [[]] else []
  | _+1, [] => []
  | h+1, a :: xs =>
    xs.flatMap (fun b => (pairs h (xs.erase b)).map (fun ps => (a,b) :: ps))

def shifted (N : Nat) (ps : Pairing) : Pairing :=
  ps.map (fun p => ((p.1+1)%N,(p.2+1)%N))

def adjacent (edges : Pairing) (a b : Nat) : Bool :=
  edges.any (fun p => (p.1 == a && p.2 == b) || (p.1 == b && p.2 == a))

def expand (N : Nat) (edges : Pairing) (xs : List Nat) : List Nat :=
  (List.range N).filter (fun b => xs.contains b || xs.any (fun a => adjacent edges a b))

def closure (N : Nat) (edges : Pairing) (a : Nat) : List Nat :=
  (List.range N).foldl (fun xs _ => expand N edges xs) [a]

def components (N : Nat) (edges : Pairing) : Nat :=
  ((List.range N).filter (fun a => !(closure N edges a).any (fun b => b < a))).length

def wick (H n : Nat) : Nat :=
  (pairs H (List.range (2*H))).foldl (fun t ps =>
    t+n^(components (2*H) (ps ++ shifted (2*H) ps))) 0

def productValue (H n : Nat) : Nat :=
  (List.range H).foldl (fun t j => t*(n+2*j)) 1

theorem wickSmallTable : (List.range 5).all (fun h => (List.range 7).all (fun n =>
    decide (wick h (n+1) = productValue h (n+1)))) = true := by decide +kernel

theorem pairingCountTable : (List.range 6).map (fun h => (pairs h (List.range (2*h))).length)
    = [1,1,3,15,105,945] := by decide +kernel

theorem signedComplement (full selected cap magnitude : Int)
    (hFull : full ≤ cap) (hSelected : cap + magnitude ≤ selected) :
    full-selected ≤ -magnitude := by omega

theorem paidEdges (good deficient D H : Nat) (h : good + D = H)
    (hd : deficient ≤ D) : good + deficient ≤ H := by omega

#print axioms wickSmallTable
#print axioms pairingCountTable

end Bgs.NativeGinibreMatchingGuard
