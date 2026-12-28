import Std
namespace BGS.NativeMixedTensorEntropyFinite
/-- If the candidate overlap is below maximal conditional success, the local
uncertainty loss dominates the one-direction error. Denominators cleared. -/
theorem subuniformCap (tot overlap best : Nat) (h : overlap≤best) :
    tot-best ≤ tot-overlap := by omega
/-- Large priors carry at most twice their excess over dimension capacity. -/
theorem heavyTotal (r cap : Nat) (h : 2*cap≤r) : r≤2*(r-cap) := by omega
/-- In the moderate range r≤2cap, the contribution to the loss is paid by
twice the excess, after multiplying all terms by capacity. -/
theorem moderateCost (r cap : Nat) (h : r≤2*cap) :
    r*(r-cap) ≤ 2*cap*(r-cap) := Nat.mul_le_mul_right (r-cap) h
/-- Local attainable uncertainty before summing over the tensor coordinates.
Multiplying once by two clears the half factor from the proof pairing. -/
theorem volumeAndDecoder (g e eta k : Int) (h : e+eta≥k) (hv : g≥e-2*eta) :
    g≥k-3*eta := by omega
/-- Linear-cost bound for an arbitrary finite tensor degree; no union bound. -/
theorem sumLocal (xs : List (Int×Int)) (k : Int)
    (h : ∀p∈xs,k ≤ p.1 + 3*p.2) :
    (xs.length:Int)*k ≤ (xs.map Prod.fst).sum+3*(xs.map Prod.snd).sum := by
  induction xs with
  | nil => simp
  | cons p xs ih =>
    have hp := h p (by simp)
    have ht := ih (fun q hq => h q (by simp [hq]))
    simpa [Int.add_mul,Int.mul_add,Int.add_assoc,Int.add_comm,Int.add_left_comm] using Int.add_le_add hp ht
end BGS.NativeMixedTensorEntropyFinite
