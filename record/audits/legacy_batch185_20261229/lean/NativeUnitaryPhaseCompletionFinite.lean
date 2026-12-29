import Lean

/-! Finite algebraic kernels for exact prefix fitting and a phase-only scalar
completion. They do not prove the actual W6 pressure or BGS asymptotics. -/
namespace Bgs.NativeUnitaryPhaseCompletionFinite

/-- The nonzero off-diagonal frequencies of the moment-fit Jacobian are
inside the larger vanished prefix. The only possible zero is k-j. -/
theorem frequency_range (L k j : Int) (hk : 1 ≤ k ∧ k ≤ L)
    (hj : 1 ≤ j ∧ j ≤ L) :
    1 ≤ k+j ∧ k+j ≤ 2*L ∧ -2*L ≤ k-j ∧ k-j ≤ 2*L ∧
      (k-j=0 ↔ k=j) := by omega

/-- Half of the contraction ball is reserved for the target. -/
theorem prefix_ball (r y remainder new : Rat) (hy : 2*y ≤ r)
    (he : 2*remainder ≤ r) (hn : new ≤ y+remainder) : new ≤ r := by grind

/-- An arbitrary increment of two N fits inside the radius-three N disc
once the residual is bounded by the remaining N. -/
theorem phase_ball (N a residual out : Rat) (ha : a ≤ 2*N)
    (hr : residual ≤ N) (ho : out ≤ a+residual) : out ≤ 3*N := by grind

/-- A positive gap rescaling preserves a strict lower gap bound. -/
theorem gap_positive (g t : Rat) (hg : 0 < g) (ht : (1:Rat)/2 ≤ t) :
    (0:Rat) < g*t := by
  have h0 : 0 < t := by grind
  exact Rat.mul_pos hg h0

/-- The excess unit-void gap in the 41-period motif is exactly 20. -/
theorem motif_excess : ((41+1:Rat)/2)-1 = 20 := by grind

end Bgs.NativeUnitaryPhaseCompletionFinite

#print axioms Bgs.NativeUnitaryPhaseCompletionFinite.frequency_range
#print axioms Bgs.NativeUnitaryPhaseCompletionFinite.prefix_ball
#print axioms Bgs.NativeUnitaryPhaseCompletionFinite.phase_ball
#print axioms Bgs.NativeUnitaryPhaseCompletionFinite.gap_positive
#print axioms Bgs.NativeUnitaryPhaseCompletionFinite.motif_excess
