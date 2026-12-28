import Init

namespace Bgs.NativeAllTowerJointCharge

/-- Finite charge constancy kernel. The separated group-field argument
supplies a three-cycle carrying any chosen distinct i to j. -/
theorem constantFromMoves {n : Nat} (u : Fin n → Int)
    (h : ∀ i j : Fin n, i ≠ j → ∃ p : Fin n → Fin n,
      p i = j ∧ ∀ x : Fin n, u (p x) = u x) :
    ∀ i j, u i = u j := by
  intro i j
  by_cases hij : i = j
  · exact congrArg u hij
  · obtain ⟨p,hp,hfix⟩ := h i j hij
    have hh := hfix i
    rw [hp] at hh
    exact hh.symm

/-- Equal block totals and a constant charge difference give n*c = 0.
The nonempty block condition forces that constant to vanish. -/
theorem constantDifferenceZero (n c : Int) (hn : 0 < n)
    (h : n*c = 0) : c = 0 := by
  exact (Int.mul_eq_zero.mp h).resolve_left (Int.ne_of_gt hn)

/-- Two equal-size parity classes form the full pattern orbit.
Analytic monodromy and local-clock limits are not formalized here. -/
theorem equalParityCardinality (a b : Nat) (ha : a = b) :
    2*a = a+b := by omega

end Bgs.NativeAllTowerJointCharge
