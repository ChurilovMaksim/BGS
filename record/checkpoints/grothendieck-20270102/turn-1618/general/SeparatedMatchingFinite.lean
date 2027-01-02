import Std.Tactic

theorem nontrivialBlockRank (s : Nat) (hs : 2 ≤ s) : s ≤ 2*(s-1) := by omega

theorem unionIncidentBound (u a b r s : Nat) (hu : u ≤ a+b) (ha : a ≤ 2*r) (hb : b ≤ 2*s) : u ≤ 2*(r+s) := by omega

theorem largeIncidentRank (u k r : Nat) (hu : u ≤ 2*r) (hk : k < 2*u) : k < 4*r := by omega

theorem residualGoodCount (a q k : Nat) (ha : q ≤ a) : q-k ≤ a-k := by omega

theorem activeBinGap (s t x y b : Nat) (hst : s+2*b ≤ t) (hx : x < s+b) (hy : t ≤ y) : x+b < y := by omega

#print axioms nontrivialBlockRank
#print axioms unionIncidentBound
#print axioms largeIncidentRank
#print axioms residualGoodCount
#print axioms activeBinGap
