import Lean

/-! Scoped finite kernels for the positive-edge microscopic localization
lemma. They verify the adjacent amplitude and finite half-band index
inequalities. The inversion, signed Fourier gap and kernel integration
are analytic, not formalized here. -/
namespace Bgs.PositiveEdgeLocalizationFinite

/-- At least one of the two incident positive edges has at least half the
node amplitude. -/
theorem incidentEdgeLarge (a l r : Rat) (h : a=l+r) :
    a ≤ 2*l ∨ a ≤ 2*r := by
  have hle : l ≤ r ∨ r ≤ l := Rat.le_total
  rcases hle with hlr | hrl
  · right
    grind
  · left
    grind

/-- The other endpoint of an edge has total amplitude at least the edge. -/
theorem adjacentAmplitude (a b c : Rat) (ha : a=b+c) (hc : 0 ≤ c) :
    b ≤ a := by grind

/-- Multiplying a nonnegative order-m integer-frequency kernel by the
half-frequency cosine fits doubled frequency indices in [-(N-2),N-2]
under the stated degree budget. -/
theorem halfBandUpper (N m L k : Int)
    (hdeg : 2*m*(L-1) ≤ N-3)
    (hk : k ≤ m*(L-1)) :
    2*k+1 ≤ N-2 := by grind

theorem halfBandLower (N m L k : Int)
    (hdeg : 2*m*(L-1) ≤ N-3)
    (hk : -(m*(L-1)) ≤ k) :
    -(N-2) ≤ 2*k-1 := by grind

/-- The factor m/(2m-1) in the integrated exterior-tail bound is at most
one, in the cross-multiplied natural-integer form. -/
theorem integratedTailFactor (m : Nat) (hm : 1 ≤ m) :
    m ≤ 2*m-1 := by omega

end Bgs.PositiveEdgeLocalizationFinite
