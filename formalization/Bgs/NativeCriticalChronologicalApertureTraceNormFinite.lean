import Lean

/-! Exact finite mixed-boundary determinant, rank-one minor arithmetic and
column-error totals. Analytic complex graph and WKB estimates remain analytic. -/
namespace Bgs.NativeCriticalChronologicalApertureTraceNormFinite

theorem mixedBoundaryDet (a b c d t : Int) :
    a*d - (b*t)*(c*t) = a*d - (b*c)*(t*t) := by
  simp [Int.mul_comm, Int.mul_left_comm]

theorem separatedRankOneMinor (u v x y : Int) :
    (u*x)*(v*y) = (u*y)*(v*x) := by
  simp [Int.mul_comm, Int.mul_left_comm]

theorem columnErrorTotal (xs : List Nat) (E : Nat)
    (h : ∀ a ∈ xs, a ≤ E) : xs.sum ≤ xs.length*E := by
  induction xs with
  | nil => simp
  | cons a xs ih =>
    have ha := h a (by simp)
    have ht : ∀ b ∈ xs, b ≤ E := by
      intro b hb
      exact h b (by simp [hb])
    have hh := ih ht
    simp [Nat.add_mul] at hh ⊢
    omega

theorem firstOrderErrorStep (n E : Nat) :
    n*E+E=(n+1)*E := by simp [Nat.add_mul]

theorem criticalRankScale (n : Nat) : n*n = n^2 := by simp [Nat.pow_succ]

end Bgs.NativeCriticalChronologicalApertureTraceNormFinite
#print axioms Bgs.NativeCriticalChronologicalApertureTraceNormFinite.mixedBoundaryDet
#print axioms Bgs.NativeCriticalChronologicalApertureTraceNormFinite.separatedRankOneMinor
#print axioms Bgs.NativeCriticalChronologicalApertureTraceNormFinite.columnErrorTotal
