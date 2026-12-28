import Std

/-! Finite order/counting kernels for the logarithmic-arc Palm localization. These
are not a formalization of the FUP, Gibbs estimates, W6 transfer, or a spectral
limit. Natural counts use cleared integer thresholds. -/
namespace Bgs.NativeLogArcPalm

/-- Two partial tiles (length at most 2L each) and one reserved date can be lost. -/
theorem whole_tile_coverage (u L kept lost : Nat) (hc : 10*L ≤ u)
    (hL : 1 ≤ L) (hl : lost ≤ 4*L+1) (hs : u = kept+lost) : u ≤ 2*kept := by
  omega

/-- If all complete tiles have lower hit fraction 1/k, the enclosing arc
inherits fraction 1/(2k) without a boundary rounding error. -/
theorem arc_floor_transfer (u kept hits k : Nat) (hu : u ≤ 2*kept)
    (hh : kept ≤ k*hits) : u ≤ 2*(k*hits) := by omega

/-- Each pair of visits in one ball is an independent-date encounter. -/
theorem palm_cross_multiplier (m n a b k : Nat) (ha : m ≤ k*a)
    (hb : m ≤ k*b) (hn : a*b ≤ n) : m*m ≤ (k*k)*n := by
  have d := Nat.mul_le_mul ha hb
  calc m*m ≤ (k*a)*(k*b) := d
       _ = (k*k)*(a*b) := by ac_rfl
       _ ≤ (k*k)*n := Nat.mul_le_mul_left _ hn

/-- The same factor works for differently sized arcs on opposite shores. -/
theorem rectangular_multiplier (u v n a b k : Nat) (ha : u ≤ k*a)
    (hb : v ≤ k*b) (hn : a*b ≤ n) : u*v ≤ (k*k)*n := by
  calc u*v ≤ (k*a)*(k*b) := Nat.mul_le_mul ha hb
       _ = (k*k)*(a*b) := by ac_rfl
       _ ≤ (k*k)*n := Nat.mul_le_mul_left _ hn

/-- A witness exists whenever both visit sets are nonempty. -/
theorem positive_denominator (a b n : Nat) (ha : 0 < a) (hb : 0 < b)
    (hn : a*b ≤ n) : 0 < n := Nat.lt_of_lt_of_le (Nat.mul_pos ha hb) hn

/-- Disjoint hard clipping tests use the same integer threshold. -/
theorem clips_disjoint (inner outer threshold : Nat) (hi : inner ≤ outer)
    (hz : outer ≤ threshold) : ¬ threshold < inner := by omega

/-- With more hits than the number of dates in the outer ball, at least
one counted hit came from outside. -/
theorem outside_hit (hits inside outside physicalInside threshold : Nat)
    (h : hits = inside+outside) (i : inside ≤ physicalInside)
    (j : physicalInside ≤ threshold) (hhigh : threshold < hits) : 0 < outside := by omega

/-- Conversely a failed high count on enough plateau dates forces a missed inner hit. -/
theorem missed_inner (plateau successes missed hits threshold : Nat)
    (h : plateau = successes+missed) (hgood : threshold < plateau)
    (i : successes ≤ hits) (j : hits ≤ threshold) : 0 < missed := by omega

/-- A rooted full period has at most m same-orbit partners. -/
theorem diagonal_cost (d m mass : Nat) (h : d ≤ m) : d*mass ≤ m*mass :=
  Nat.mul_le_mul_right mass h

/-- For integer sample counts, positive second-moment loss at value zero is exact. -/
theorem centered_zero_square (sum center : Int) (h : sum = 0) :
    (sum-center)*(sum-center) = center*center := by simp [h, Int.neg_mul_neg]

#print axioms whole_tile_coverage
#print axioms arc_floor_transfer
#print axioms palm_cross_multiplier
#print axioms rectangular_multiplier
#print axioms positive_denominator
#print axioms clips_disjoint
#print axioms outside_hit
#print axioms missed_inner
#print axioms diagonal_cost
#print axioms centered_zero_square
end Bgs.NativeLogArcPalm
