import Std
import Init.Omega

/-! Exact finite/algebraic guards for the multiset sector.
The analytic one-copy gap, interchange input and Hilbert norm comparison are not formalized here. -/

namespace Bgs.NativeMultisetSector

def counter (tag : Nat) (w : List Nat) : Nat := w.count tag

def rotation (v : Int × Int) : Int × Int := (-v.2, v.1 - v.2)

theorem rotation_three (a b : Int) :
    rotation (rotation (rotation (a,b))) = (a,b) := by
  apply Prod.ext <;> simp only [rotation] <;> omega

theorem fixed_rotation_constraint (a b : Int) (h : rotation (a,b) = (a,b)) :
    a = -b ∧ 3*b = 0 := by
  have ha := congrArg Prod.fst h
  have hb := congrArg Prod.snd h
  change -b = a at ha
  change a - b = b at hb
  omega

theorem defect_link_count (m k adj : Nat) (h : adj ≤ 2*k) (hm : 4*k ≤ m) :
    2*(m-adj) ≥ m := by omega

theorem telescope_factor_count (m used : Nat) (h : used ≤ m) :
    2*used + 1 ≤ 2*(m+1) := by omega

theorem no_zero_count_mix {l r : List Nat} (h : counter 0 l ≠ counter 0 r) :
    ¬ (∀ k, counter k l = counter k r) := by
  intro hc
  exact h (hc 0)

def factorial : Nat → Nat
  | 0 => 1
  | k+1 => (k+1) * factorial k

def choose : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _+1 => 0
  | n+1, k+1 => choose n k + choose n (k+1)

def full_constant (r : Nat) : Nat :=
  (List.range (r+1)).foldl (fun s j => s + (choose r j)^2 * factorial j) 0

example : (List.range 7).map full_constant = [1,2,7,34,209,1546,13327] := by
  decide

private def count_fixed (n : Nat) : Nat :=
  ((List.range n).flatMap (fun x => (List.range n).map (fun y => (x,y)))).countP
    (fun p => decide ((p.1+p.2)%n=0 ∧ (3*p.2)%n=0))

theorem fixedRotationCountTable : ((List.range 35).map (fun n => decide (count_fixed (n+1)=Nat.gcd (n+1) 3))).all id = true := by
  decide +kernel

#print axioms fixedRotationCountTable

end Bgs.NativeMultisetSector
