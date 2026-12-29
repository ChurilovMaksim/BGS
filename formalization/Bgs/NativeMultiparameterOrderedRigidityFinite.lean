import Lean

/-! Finite kernel: cut normalization, common drift cancellation, quadratic
cost of lag transport, cyclic relabelling budget and swept intervals. No
claim to formalize Rellich, Morrey, Anosov pressure or the limiting law. -/
namespace Bgs.NativeMultiparameterOrderedRigidityFinite

def total (x : Nat → Rat) : Nat → Rat
 | 0 => 0
 | n+1 => total x n + x n

theorem cutMassStep (x : Nat → Rat) (n : Nat) :
  total (fun j => x (j+1)) n + x 0 = total x n + x n := by
  induction n with
  | zero => simp [total]
  | succ n ih => simp only [total]; grind

theorem compatibleCutUnique (S P : Rat) (hP : P ≠ 0) (k l : Rat)
   (h:S+k*P=S+l*P) : k=l := by grind

/-- Unit-normalized scalar drift cancels in each actual ordered lag. -/
theorem lagDrift (yj yh xj xh shift : Rat) :
 (yh-yj)-(xh-xj) = (yh-xh-shift)-(yj-xj-shift) := by grind

theorem ratSquareNonnegative (u : Rat) : 0 ≤ u*u := by
  by_cases hu : 0 ≤ u
  · exact Rat.mul_nonneg hu hu
  · have hn : 0 ≤ -u := by grind
    have H := Rat.mul_nonneg hn hn
    grind

theorem lagSquare (a b : Rat) : (a-b)*(a-b) ≤ 2*(a*a + b*b) := by
  have h := ratSquareNonnegative (a+b)
  grind

/-- Finite sum including potential negative increments, before cyclic relabelling. -/
theorem allLagSum (a b : Nat → Rat) (n : Nat) :
 total (fun j => (a j-b j)*(a j-b j)) n ≤
 2*(total (fun j => a j*a j) n + total (fun j => b j*b j) n) := by
 induction n with
 | zero => change (0 : Rat) ≤ 2*(0+0); grind
 | succ n ih => have h := lagSquare (a n) (b n); simp only [total]; grind

theorem cyclicCost (a b : Nat → Rat) (n : Nat)
 (h: total (fun j => a j*a j) n = total (fun j => b j*b j) n) :
 total (fun j => (a j-b j)*(a j-b j)) n ≤ 4*total (fun j => a j*a j) n := by
 have H := allLagSum a b n
 grind

/-- Range swept by a path meeting a compact test interval (before periodization). -/
theorem sweptLength (x low high a b : Rat) :
  (x+high-a)-(x+low-b) = (b-a)+(high-low) := by grind

#print axioms cutMassStep
#print axioms compatibleCutUnique
#print axioms lagDrift
#print axioms ratSquareNonnegative
#print axioms lagSquare
#print axioms allLagSum
#print axioms cyclicCost
#print axioms sweptLength
end Bgs.NativeMultiparameterOrderedRigidityFinite
