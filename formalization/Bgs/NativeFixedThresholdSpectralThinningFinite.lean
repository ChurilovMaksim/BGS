import Lean

/-! BGS-TRACE-2018: finite arithmetic of Bernoulli thinning and the
signed-clock observation barrier.  These statements do not formalize the
quenched marking limit, inversion on point processes, or the native gap. -/
namespace Bgs.NativeFixedThresholdSpectralThinningFinite

/-- Per-site probability-generating substitutions compose at product
retention probability, without any point-process hypotheses. -/
theorem composeRetention (p q z : Rat) :
    1-p+p*(1-q+q*z) = 1-p*q+p*q*z := by grind

/-- The parity-difference polynomial contracts exactly by p^m. -/
theorem parityContraction (p z : Rat) (m : Nat) :
    (1-(1-p+p*z))^m = p^m*(1-z)^m := by
  induction m with
  | zero => simp <;> grind
  | succ n ih =>
    simp only [Rat.pow_succ]
    grind

/-- A common dilution scales the entire signed difference, not just
one mean. -/
theorem commonDilution (w a b base : Rat) :
    (w*a+(1-w)*base) - (w*b+(1-w)*base) = w*(a-b) := by grind

/-- For two Haar simplex threshold events the pair-base deficit is
exactly the square of a single normalized cutoff. -/
theorem simplexTwoSiteDefect (x : Rat) :
    (1-x)*(1-x)-(1-2*x)=x*x := by grind

/-- Any finite union of permutation-cycle monomials reads only its
cycle frequency sums; equality there implies exact equality of the
cycle product, even at signed or zero clocks. -/
theorem cycleProductEquality (F G : Int → Rat) (cycles : List (List Int))
    (h : ∀ c ∈ cycles, F c.sum = G c.sum) :
    (cycles.map (fun c => F c.sum)).prod =
    (cycles.map (fun c => G c.sum)).prod := by
  induction cycles with
  | nil => simp
  | cons c cs ih =>
    have hc := h c (by simp)
    have ht : ∀ b ∈ cs, F b.sum = G b.sum := by
      intro b hb
      exact h b (by simp [hb])
    simp [hc,ih ht]

/-- Every permutation of a finite label array preserves its per-site
multiplicity census; verified here at the basic three-index pattern
where two labels coincide (two stabilizers rather than six). -/
private def sixOrders (a b c : Nat) : List (List Nat) :=
  [[a,b,c],[a,c,b],[b,a,c],[b,c,a],[c,a,b],[c,b,a]]

theorem threeLabelStabilizer : ((sixOrders 0 0 1).filter
    (fun s => s == [0,0,1])).length = 2 := by decide

/-- Forty half-gaps plus one gap of length twenty-one fill one period;
void length above one is exactly twenty (cleared denominators). -/
theorem fortyOneVoid : 40+2*21=2*41 ∧ 21-1=20 := by decide

end Bgs.NativeFixedThresholdSpectralThinningFinite

#print axioms Bgs.NativeFixedThresholdSpectralThinningFinite.composeRetention
#print axioms Bgs.NativeFixedThresholdSpectralThinningFinite.parityContraction
#print axioms Bgs.NativeFixedThresholdSpectralThinningFinite.commonDilution
#print axioms Bgs.NativeFixedThresholdSpectralThinningFinite.simplexTwoSiteDefect
#print axioms Bgs.NativeFixedThresholdSpectralThinningFinite.cycleProductEquality
#print axioms Bgs.NativeFixedThresholdSpectralThinningFinite.threeLabelStabilizer
#print axioms Bgs.NativeFixedThresholdSpectralThinningFinite.fortyOneVoid
