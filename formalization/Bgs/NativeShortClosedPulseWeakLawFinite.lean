import Lean

/-! BGS-TRACE-2011: finite algebra inside the quenched common-origin
Laplace comparison.  Haar/design asymptotics and moment determinacy are
not formalized by these statements. -/
namespace Bgs.NativeShortClosedPulseWeakLawFinite

/-- Exact general telescope behind the simplex normalization error. -/
theorem simplexProductDefect (xs : List Rat)
    (h : ∀ q ∈ xs, 0 ≤ q ∧ q ≤ 1) :
    0 ≤ xs.prod ∧ xs.prod ≤ 1 ∧ 1-xs.prod ≤ (xs.map (fun q => 1-q)).sum := by
  induction xs with
  | nil => simp <;> grind
  | cons a t ih =>
    have ha := h a (by simp)
    have ht : ∀ q ∈ t, 0 ≤ q ∧ q ≤ 1 := by
      intro q hq
      exact h q (by simp [hq])
    obtain ⟨hl,hu,hd⟩ := ih ht
    have hprod := Rat.mul_nonneg ha.1 hl
    have hcap := Rat.mul_le_mul_of_nonneg_right ha.2 hl
    have hs := Rat.mul_nonneg (show 0 ≤ 1-a by grind) (show 0 ≤ 1-t.prod by grind)
    simp only [List.prod_cons, List.map_cons, List.sum_cons]
    grind

/-- Saving overlap covariances plus the simplex-normalization defect is
the exact difference between the Haar second moment and the square of
the independent-exponential first moment. -/
theorem overlapVarianceIdentity (c₁ c₂ mu ov : Rat) :
    c₂*(mu*mu+ov)-2*c₁*mu*mu+mu*mu =
      c₂*ov+(c₂-2*c₁+1)*mu*mu := by grind

/-- Finite exact origin integration distributing disjoint and overlapping
cell-pair contributions; no stochastic independence is inserted here. -/
theorem splitCellContributions (z : List (Bool × Rat)) :
    (z.map (fun a => a.2)).sum =
      (z.map (fun a => if a.1 then a.2 else 0)).sum +
      (z.map (fun a => if a.1 then 0 else a.2)).sum := by
  induction z with
  | nil => simp <;> grind
  | cons x t ih =>
    cases x with
    | mk flag v =>
      cases flag <;> simp_all <;> grind

/-- Mean-one-exponential labels must be marked separately even at a
coincident eigenphase.  Product denominator differs from a shared mark. -/
theorem coincidentIndependentLabels (t : Rat) :
    (1+t)*(1+t)-(1+2*t)=t*t := by grind

/-- Exact rational separator in the unit-clock equal-weights adverse fixture:
a partial exponential sum exceeds 5/2, hence e^-1<2/5<1/2. -/
theorem clockSeparator : 5*6 < 2*(6+6+3+1) ∧ 2*2 < 5*1 := by decide

end Bgs.NativeShortClosedPulseWeakLawFinite

#print axioms Bgs.NativeShortClosedPulseWeakLawFinite.simplexProductDefect
#print axioms Bgs.NativeShortClosedPulseWeakLawFinite.overlapVarianceIdentity
#print axioms Bgs.NativeShortClosedPulseWeakLawFinite.splitCellContributions
#print axioms Bgs.NativeShortClosedPulseWeakLawFinite.coincidentIndependentLabels
#print axioms Bgs.NativeShortClosedPulseWeakLawFinite.clockSeparator
