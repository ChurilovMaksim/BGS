import Std
-- Four quadratic occurrences: centered Wick removes all fixed points.
def perms4 : List (List Nat) :=
  [ [0,1,2,3], [0,1,3,2], [0,2,1,3], [0,2,3,1], [0,3,1,2], [0,3,2,1],
    [1,0,2,3], [1,0,3,2], [1,2,0,3], [1,2,3,0], [1,3,0,2], [1,3,2,0],
    [2,0,1,3], [2,0,3,1], [2,1,0,3], [2,1,3,0], [2,3,0,1], [2,3,1,0],
    [3,0,1,2], [3,0,2,1], [3,1,0,2], [3,1,2,0], [3,2,0,1], [3,2,1,0] ]
def derangements4 : List (List Nat) :=
  perms4.filter (fun p => (List.range 4).all (fun i => p[i]! != i))
def pairings4 : List (List Nat) :=
  derangements4.filter (fun p => (List.range 4).all (fun i => p[p[i]!]! == i))
theorem derangementCount : derangements4.length=9 := by decide
theorem pairingCount : pairings4.length=3 := by decide
theorem connectedCount : derangements4.length-pairings4.length=6 := by decide
#print axioms derangementCount
#print axioms pairingCount
#print axioms connectedCount
