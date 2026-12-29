import Lean

/-! Scoped finite spectral-weight arithmetic. Positivity of the actual completely
positive projection and the quantitative Fejér/Jackson estimates are analytic. -/
namespace Bgs.CriticalWeylSpectralDiagonalFinite

def measured (c d : Rat) (diag : Bool) : Rat := 1+c*((if diag then 1 else 0)-d)

theorem diagonalWeight (c d : Rat) : measured c d true=(1+c)-c*d := by simp [measured]; grind

theorem offWeight (c d : Rat) : measured c d false=1-c*d := by simp [measured]; grind

/-- The diagonal varies only by the explicit positive same-state color overlap. -/
theorem trueDiagonalTrap (d e : Rat) (hd : 0≤d) (he : d≤e) :
  2-e ≤ measured 1 d true ∧ measured 1 d true ≤ 2 := by simp [measured]; grind

/-- A signed local difference is the exact diagonal atom less a positive
probability, with no bound assumed on the original ordinary measure. -/
theorem localError (m n a c e : Rat) (h : m=n+c*(a-e)) (hc : 0≤c) (he : 0≤e) :
   m-n-c*a = -(c*e) ∧ m-n ≤ c*a := by
  have hz := Rat.mul_nonneg hc he
  grind

theorem criticalDiagonalConstants :
  (8:Rat)/3*(1+1)=16/3 ∧ (8:Rat)/3*(1+41)=112 ∧ (8:Rat)/3*(1+1/41)=112/41 := by grind

end Bgs.CriticalWeylSpectralDiagonalFinite
