import Std
/-! Exact constituent finite charge-count bounds and centered Fejer mass.
No analytic gap, Casimir or external interchange theorem is formalized here. -/
namespace Bgs.NativePrimitiveCollectiveChargeFinite
set_option maxHeartbeats 0
set_option maxRecDepth 10000
def words (n : Nat) : Nat → List (List Nat)
 | 0 => [[]]
 | r+1 => (words n r).flatMap fun w => (List.range n).map fun i => i::w
def cnt (w:List Nat) (i:Nat) : Int := (w.filter fun j=>j==i).length
def charge (n:Nat) (u v:List Nat) : List Int := (List.range n).map fun i=>cnt u i-cnt v i
def absSum (q:List Int) := (q.map Int.natAbs).sum
def squareSum (q:List Int) := (q.map fun i=>i.natAbs^2).sum
def charges (n r:Nat) : List (List Int) :=
 (words n r).flatMap fun u => (words n r).map (charge n u)
def check (n r:Nat) : Bool :=
 (charges n r).all fun q=>q.sum==0 && absSum q≤2*r && squareSum q≤4*r*r &&
   (squareSum q == 0 || squareSum q≥2)
theorem balancedSmall : (List.range 3).all (fun r => check 3 (r+1)) = true := by decide
-- Numerator of height-one Fejer with integer triangular coefficients.
def fejerMass (h : Nat) := (List.range (2*h-1)).foldl (fun s j =>
 s+(if j<h then j+1 else 2*h-1-j)) 0
theorem fejerExact : (List.range 50).all (fun j => fejerMass (j+1)==(j+1)^2) = true := by decide
#print axioms balancedSmall
#print axioms fejerExact
end Bgs.NativePrimitiveCollectiveChargeFinite
