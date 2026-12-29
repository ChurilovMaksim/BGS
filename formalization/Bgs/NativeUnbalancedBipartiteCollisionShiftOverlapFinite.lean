import Lean

namespace NativeUnbalancedBipartiteCollisionShiftOverlapFinite

theorem imbalanceExponent (k l : Nat) (h : k < l) : 2*k+1 ≤ k+l := by omega

theorem stripCounts (k : Nat) : (k+2)-(k+1)=1 := by omega

theorem twoPhases (d b : Nat) (h : b ≤ d) :
    d ≤ 2*max b (d-b) := by
  by_cases hb : b ≤ d-b
  · rw [Nat.max_eq_right hb]
    omega
  · have hh : d-b ≤ b := by omega
    rw [Nat.max_eq_left hh]
    omega

end NativeUnbalancedBipartiteCollisionShiftOverlapFinite
