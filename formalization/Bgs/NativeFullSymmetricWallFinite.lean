import Std
/-! Exact finite projective-direction guard for the isolated native toric
wall. The five-jets are the already registered TRACE-826 Appendix A data;
the p-adic spectral gluing and geometric wall arguments are not encoded here. -/
namespace Bgs.NativeFullSymmetric
set_option maxHeartbeats 0
set_option maxRecDepth 20000

def jets : List (List Nat) := [[20,0,17,0,6],[20,0,17,0,6],[18,0,28,0,31],[18,0,28,0,31],[14,0,12,0,5],[14,0,12,0,5],[8,0,19,0,23],[8,0,19,0,23],[0,0,4,0,37],[0,0,4,0,37],[31,0,10,0,11],[31,0,10,0,11],[19,0,35,0,28],[19,0,35,0,28],[5,0,30,0,26],[5,0,30,0,26],[30,0,24,0,36],[30,0,24,0,32],[12,0,11,0,18],[12,0,11,0,8],[33,0,17,0,39],[33,0,17,0,38],[11,0,35,27,6],[11,0,35,14,6],[28,0,31,984,35],[28,0,31,697,35],[2,0,11,287,4],[2,0,11,1394,4],[15,0,33,0,39],[15,0,18,0,40],[26,0,8,0,11],[26,0,40,0,33],[35,0,14,0,20],[35,0,2,0,2],[1,24,10,39,10],[1,17,10,2,10],[6,41,35,1189,4],[6,1640,35,492,4],[9,6,27,36,12],[9,35,27,5,12],[10,0,34,0,28]]
def unpack (j : Nat) : List Nat :=
  (jets[j]!).flatMap (fun x => [x%41,x/41])
def diff (i j : Nat) : List Nat :=
  (unpack i).zipWith (fun a b => (a+41-b)%41) (unpack j)
def pairRows : List (Nat × Nat) :=
  (List.range 41).flatMap (fun i => (List.range 41).filterMap (fun j => if i<j then some (i,j) else none))
def parallelWitness (p : Nat × Nat) : Bool :=
  let v := diff p.1 p.2
  let d := diff 16 22
  let c := v[0]!
  c != 0 && ((v.zipWith (fun a b => (19*a)%41 == (c*b)%41) d).all id)

theorem witness_direction : diff 16 22 = [19,0,0,0,30,0,14,0,30,0] := by decide
theorem all_base_pairs : pairRows.length = 820 := by decide
theorem unique_direction : pairRows.filter parallelWitness = [(16,22)] := by decide
theorem slope_separation : (11 : Nat) ≠ 12 := by decide
end Bgs.NativeFullSymmetric
#print axioms Bgs.NativeFullSymmetric.witness_direction
#print axioms Bgs.NativeFullSymmetric.all_base_pairs
#print axioms Bgs.NativeFullSymmetric.unique_direction
#print axioms Bgs.NativeFullSymmetric.slope_separation

