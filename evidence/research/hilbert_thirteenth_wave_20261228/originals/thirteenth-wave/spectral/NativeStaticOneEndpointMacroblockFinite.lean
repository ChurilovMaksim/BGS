import Lean

/-! Scoped exact rank/scalar kernels for one-endpoint static macroblocks.
The native endpoint-local transfer, microscopic graph gap and Hilbert tensor
wire theorem are kept in the analytic companion note. -/
namespace Bgs.NativeStaticOneEndpointMacroblockFinite

/-- Within one orientation, merging equivalence classes cannot decrease
number of repeats. -/
theorem oneSignMerge (a b : Nat) : (a-1)+(b-1) ≤ a+b-1 := by omega

/-- For mixed classes, both within-sign repeat counters remain monotone. -/
theorem twoSignMerge (a b c d : Nat) :
    (a-1)+(b-1)+(c-1)+(d-1) ≤ (a+c-1)+(b+d-1) := by omega

/-- Any class of at least three has repeated-sign count bounded by twice
its strict-middle count. -/
theorem largeClassBound (a b : Nat) (hs : 3 ≤ a+b) :
    (a-1)+(b-1) ≤ 2*(a+b-2) := by omega

/-- Either a strict-middle count or the same-sign pair count pays a fixed
fraction of the repeat score. -/
theorem paidThreshold (R E b : Nat) (h : R ≤ b+2*E) :
    R ≤ 4*E ∨ R ≤ 2*b := by omega

/-- Count of two-step internal graph transitions in a macroscopic block. -/
theorem pairedInternalSteps (d : Nat) (h : 4 ≤ d) :
    d ≤ 4*((d-1)/2) := by omega

/-- The orthogonal-slice squared norm budget sums without a dimension
factor over the unacted-on other replica labels. -/
theorem sliceSumCap (xs : List (Rat × Rat)) (c : Rat)
    (h : ∀ a ∈ xs, a.1 ≤ c*a.2) :
    (xs.map Prod.fst).sum ≤ c*(xs.map Prod.snd).sum := by
  induction xs with
  | nil => simp
  | cons a xs ih =>
    have ha := h a (by simp)
    have ht : ∀ a ∈ xs, a.1 ≤ c*a.2 := by
      intro b hb
      exact h b (by simp [hb])
    have hi := ih ht
    simp [List.map_cons, List.sum_cons]
    grind

/-- The projection loss comparison uses a fixed gap-to-leakage margin. -/
theorem projectionMargin (rho eta leak : Rat)
    (h : eta+leak < 1-rho) : rho < 1-eta-leak := by grind

#print axioms oneSignMerge
#print axioms twoSignMerge
#print axioms largeClassBound
#print axioms paidThreshold
#print axioms pairedInternalSteps
#print axioms sliceSumCap
#print axioms projectionMargin
end Bgs.NativeStaticOneEndpointMacroblockFinite
