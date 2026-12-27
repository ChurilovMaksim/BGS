import Mathlib.Tactic

/-! Narrow elementary algebra for TRACE024–027.
No oscillatory/parametrix, determinant-tree, stochastic, or BGS proof is formalized. -/
namespace Bgs.Trace024027Elementary

/-- TRACE024: bare Schur derivative margin once the quadratic form is
bounded between -1/8 and zero by the inverse Hessian estimate. -/
theorem phase_margin (q : ℝ) (hq0 : -(1:ℝ)/8 ≤ q) (hq1 : q ≤ 0)
    (err : ℝ) (he0 : -(1:ℝ)/100 ≤ err) (he1 : err ≤ 1/100) :
    1/10 ≤ 1/4+q+err ∧ 1/4+q+err ≤ 1/3 := by
  constructor <;> linarith

/-- TRACE027: alias-safe positive increments may exceed 1/2, but both
distances to 0 and to 1 stay at least d/3. -/
theorem alias_margin (d x : ℝ) (hd0 : 0 ≤ d) (hd1 : d ≤ 1)
    (hx0 : d/3 ≤ x) (hx1 : x ≤ 2*d/3) :
    d/3 ≤ x ∧ d/3 ≤ 1-x := by
  constructor <;> linarith

/-- TRACE027: exact low-degree normalized generator polynomial coefficient
after pairing the off-diagonal cotangent terms. -/
theorem ward_diagonal (m N : ℝ) :
    m^2 + m*(N-m) = m*N := by ring

/-- TRACE026: inclusion-exclusion is nonnegative from the union size
hypothesis (word symmetry-count semantics not supplied by this lemma). -/
theorem union_subtraction (total cyc rev overlap : ℕ)
    (h : cyc+rev ≤ total+overlap) :
    cyc+rev-overlap ≤ total := by omega

end Bgs.Trace024027Elementary
