import Lean

/-! Finite nonnegative accounting of ordered pair weights and root tails;
not a formalization of native eigenvalue velocities, Hölder, or asymptotic
moment stability. -/
namespace Bgs.NativeSignedPairMomentFinite

theorem pairEndpointBound (x y b : Nat) (hx : x ≤ b) (hy : y ≤ b) :
    x+y ≤ 2*b := by omega

theorem weightedTerm (z h cap : Nat) (hh : h ≤ cap) :
    z*h ≤ z*cap := Nat.mul_le_mul_left z hh

theorem weightedRootBound (ps : List (Nat × Nat)) (cap : Nat)
    (h : ∀ p ∈ ps, p.2 ≤ cap) :
    (ps.map (fun p=>p.1*p.2)).sum ≤ (ps.map Prod.fst).sum*cap := by
  induction ps with
  | nil => simp
  | cons p rest ih =>
    simp only [List.map_cons, List.sum_cons, Nat.add_mul]
    apply Nat.add_le_add
    · exact weightedTerm p.1 p.2 cap (h p (by simp))
    · exact ih (by intro x hx; exact h x (by simp [hx]))

theorem tailSplit (z h cutoff cap : Nat) (hh : h ≤ cap) :
    z*h ≤ cutoff*h + (if z > cutoff then z*cap else 0) := by
  split
  · have t := weightedTerm z h cap hh
    omega
  · have hz : z ≤ cutoff := by omega
    simpa using Nat.mul_le_mul_right h hz

end Bgs.NativeSignedPairMomentFinite

#print axioms Bgs.NativeSignedPairMomentFinite.pairEndpointBound
#print axioms Bgs.NativeSignedPairMomentFinite.weightedTerm
#print axioms Bgs.NativeSignedPairMomentFinite.weightedRootBound
#print axioms Bgs.NativeSignedPairMomentFinite.tailSplit
