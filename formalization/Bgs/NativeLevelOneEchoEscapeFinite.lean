import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic

/-!
Bounded finite components of the unmarked level-one echo escape theorem.
The contour/transfer, analytic recurrence and limits are not formalized here.
-/
namespace Bgs.LevelOneEchoEscape

/-- Box colliding ordered pairs dominate the square of the total mass. -/
theorem boxCauchy (K : ℕ) (c : Fin K → ℕ) :
    (∑ i, c i)^2 ≤ K * ∑ i, (c i)^2 := by
  simpa using
    (Finset.sum_mul_sq_le_sq_mul_sq (R := ℕ) (Finset.univ : Finset (Fin K))
      (fun _ => 1) c)

/-- Deduce the distinct positive-lag count from ordered collision multiplicities. -/
theorem distinctLagBound (n K C L : ℝ) (hn : 0 < n) (hK : 0 ≤ K)
    (hcoll : n*n ≤ K*C) (hcap : C ≤ n + 2*n*L) :
    n ≤ K*(1+2*L) := by
  have hh : n*n ≤ n*(K*(1+2*L)) := calc
    n*n ≤ K*C := hcoll
    _ ≤ K*(n+2*n*L) := mul_le_mul_of_nonneg_left hcap hK
    _ = n*(K*(1+2*L)) := by ring
  exact le_of_mul_le_mul_left hh hn

/-- Folding the deck sign into a half-action is exact for every odd dimension. -/
theorem oddHalfSign (n t d : ℕ) :
    ((2*n+1)*(t+d)) % (2*d) = ((2*n+1)*t+d) % (2*d) := by
  have h : (2*n+1)*(t+d) = ((2*n+1)*t+d) + n*(2*d) := by ring
  rw [h]
  exact Nat.add_mul_mod_self_right ((2*n+1)*t+d) n (2*d)

/-- The true complete band weight, including both sides of the tent. -/
theorem tentFull (M k : ℝ) (hM : 0 < M) :
    M*(1-|2*((2*M-k)/M)-3|) = 2*min k (M-k) := by
  by_cases hk : k ≤ M-k
  · have h : 0 ≤ 2*((2*M-k)/M)-3 := by field_simp; linarith
    rw [abs_of_nonneg h, min_eq_left hk]
    field_simp
    ring
  · have hk' : M-k ≤ k := by linarith
    have h : 2*((2*M-k)/M)-3 ≤ 0 := by field_simp; linarith
    rw [abs_of_nonpos h, min_eq_right hk']
    field_simp
    ring

/-- Exact finite squared moment geometric identity (no convergence assumption). -/
theorem secondMomentFinite (q : ℝ) (n : ℕ) :
    (1-q)^3*(∑ k ∈ Finset.range (n+1), (k:ℝ)^2 * q^k) =
      q*(1+q)-q^(n+1)*(((n:ℝ)+1)^2+(1-2*(n:ℝ)*((n:ℝ)+1))*q+(n:ℝ)^2*q^2) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ, mul_add, ih]
    push_cast
    simp only [pow_succ]
    ring

/-- The selected common residue modulo any divisor, not an external phase. -/
theorem selectedResidue (D h : ℕ) : (1+D*h)%D=1%D := by simp

/-- Character orthogonality has no low-degree obstruction for a moving high clock. -/
theorem characterNonzero (a b M : ℤ) (hb : b ≠ 0) (hM : |a| < 2*M) :
    a + 2*M*b ≠ 0 := by
  intro h
  have hpos : 0 < |b| := abs_pos.mpr hb
  have hb' : (1:ℤ) ≤ |b| := by omega
  have hnonneg : 0 ≤ |a| := abs_nonneg a
  have h2M : 0 ≤ 2*M := by omega
  have hr : 2*M ≤ 2*M*|b| := by simpa using mul_le_mul_of_nonneg_left hb' h2M
  have heq : a = -(2*M*b) := by linarith
  rw [heq, abs_neg, abs_mul, abs_of_nonneg h2M] at hM
  linarith

end Bgs.LevelOneEchoEscape

#print axioms Bgs.LevelOneEchoEscape.boxCauchy
#print axioms Bgs.LevelOneEchoEscape.distinctLagBound
#print axioms Bgs.LevelOneEchoEscape.oddHalfSign
#print axioms Bgs.LevelOneEchoEscape.tentFull
#print axioms Bgs.LevelOneEchoEscape.secondMomentFinite
#print axioms Bgs.LevelOneEchoEscape.selectedResidue
#print axioms Bgs.LevelOneEchoEscape.characterNonzero
