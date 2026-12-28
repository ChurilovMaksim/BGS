import Std

/-! Exact narrow, elementary kernel for the half-open cell accounting in the
cyclic dual-port example. This does not formalize operators or spectral flow. -/

namespace Bgs.DualPortCarrier

def closedCount (k u : Nat) : Nat := if 0 < k ∧ k ≤ u then 2 else 1
def exteriorCount (k v : Nat) : Nat := if 0 < k ∧ k ≤ v then 1 else 0

/-- At the origin, the outer endpoint is included only by the closed system.
This exact kernel also handles either threshold, not just almost every carrier. -/
theorem classifiedDeficit (k u v : Nat) (huv : u ≤ v) :
    closedCount k u - exteriorCount k v =
      (if k ≤ u ∨ v < k then 1 else 0) := by
  simp only [closedCount, exteriorCount]
  split <;> split <;> split <;> omega

/-- Continuous cells use natural endpoint coordinates [0, q h);
the extreme set has length h at each end. -/
theorem exceptionalCellLength (q h : Nat) (hq : 1 ≤ q) :
    h + (q*h - (q-1)*h) = 2*h := by
  obtain ⟨p, hp⟩ : ∃ p, q = p+1 := ⟨q-1, by omega⟩
  subst q
  simp [Nat.succ_mul]

theorem halfTouched (s : Nat) :
    (2*s+1)-1=2*s ∧ (2*s+1)+1-2=2*s := by omega

example : (List.range 10).map (fun k => closedCount k 2 - exteriorCount k 8)
    = [1,1,1,0,0,0,0,0,0,1] := by decide

end Bgs.DualPortCarrier

-- Named axiom disclosures for the existing finite proofs; no proposition changes.
set_option pp.fullNames true
#print axioms Bgs.DualPortCarrier.classifiedDeficit
#print axioms Bgs.DualPortCarrier.exceptionalCellLength
#print axioms Bgs.DualPortCarrier.halfTouched
