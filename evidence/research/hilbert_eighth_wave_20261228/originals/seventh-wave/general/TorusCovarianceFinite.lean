import Std

/-! Narrow kernels: period-divisor argument for finite character orbits
and transfer of invariant values under a uniform error. Toral irrational
eigenspaces, Fourier covariance, and W1 are analytic proof ingredients. -/
namespace Bgs.TorusCovarianceFinite

/-- A proper positive integer divisor of m is at most m/2. -/
theorem proper_period_half (d m : Nat) (hd : 0<d) (hm : d<m)
    (hdiv : d ∣ m) : 2*d≤m := by
  obtain ⟨q,hq⟩ := hdiv
  have hq2 : 2≤q := by
    by_cases hn : q<2
    · have hh : q=0 ∨ q=1 := by omega
      rcases hh with hh|hh
      · subst q
        simp at hq
        omega
      · subst q
        simp at hq
        omega
    · omega
  calc
    2*d = d*2 := Nat.mul_comm _ _
    _ ≤ d*q := Nat.mul_le_mul_left d hq2
    _ = m := hq.symm

/-- A test whose reference value is exactly invariant transfers that
same value, at every orbit point, under a uniform error.
Integer difference form with cleared denominators. -/
theorem persistent_value (r q q0 e : Int)
    (hinv : q=q0) (hlo : -e≤r-q) (hhi : r-q≤e) :
    -e≤r-q0 ∧ r-q0≤e := by omega

/-- Distinct restrictions to a subgroup imply distinct whole-group
characters. The actual character restriction map is in the analytic proof. -/
theorem distinct_restrictions {α β : Type} (res : α → β) (a b : α)
    (h : res a ≠ res b) : a ≠ b := by
  intro he
  exact h (congrArg res he)

end Bgs.TorusCovarianceFinite
#print axioms Bgs.TorusCovarianceFinite.proper_period_half
#print axioms Bgs.TorusCovarianceFinite.persistent_value
#print axioms Bgs.TorusCovarianceFinite.distinct_restrictions
