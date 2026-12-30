import Mathlib.Data.Fintype.Pi
import Mathlib.Tactic

/-!
Finite components of the quantization-dimension echo obstruction. The semiclassical
trace, graph resonance, continuum law and fixed-window Sine₂ are NOT formalized here.
-/
namespace Bgs.DimensionEcho

/-- Pigeonhole in a full torus grid, with an ordered pair supplying a positive lag. -/
theorem boxReturn (r Q : ℕ) (f : Fin (Q ^ r + 1) → (Fin r → Fin Q)) :
    ∃ i j, i < j ∧ f i = f j := by
  have hcard : Fintype.card (Fin r → Fin Q) < Fintype.card (Fin (Q^r+1)) := by simp
  obtain ⟨i, j, hne, heq⟩ := Fintype.exists_ne_map_eq_of_card_lt f hcard
  rcases lt_or_gt_of_ne hne with h | h
  · exact ⟨i, j, h, heq⟩
  · exact ⟨j, i, h, heq.symm⟩

/-- A common rational box of width `1/Q` bounds the distance of two residues. -/
theorem sameCell (x y b d Q : ℕ) (hx : b*d ≤ Q*x) (hx' : Q*x < (b+1)*d)
    (hy : b*d ≤ Q*y) (hy' : Q*y < (b+1)*d) : Q*x < Q*y + d ∧ Q*y < Q*x + d := by
  simp only [Nat.add_mul, Nat.one_mul] at hx' hy'
  omega

/-- The selected echo dimension has exactly the reference residue. -/
theorem echoResidue (d k L q s : ℕ) : (d + (k*s)*L*q) % k = d % k := by
  simpa only [Nat.mul_assoc] using (Nat.add_mul_mod_self_left d k (s*(L*q)))

/-- Stable upper edge of the triangular frequency weight, without loss of M. -/
theorem upperEdge (M k : ℝ) (hM : 0 < M) (hk : k ≤ M/2) :
    M*(1-|2*((2*M-k)/M)-3|)=2*k := by
  have h : 0 ≤ 2*((2*M-k)/M)-3 := by
    field_simp
    linarith
  rw [abs_of_nonneg h]
  field_simp
  ring

/-- Distinct nonnegative integer clocks in the band always obey the Haar moment cutoff. -/
theorem stableDegree (M k N : ℕ) (h : 2*k*M ≤ N) (a : Fin k → ℕ)
    (ha : ∀ i, a i ≤ 2*M) : ∑ i, a i ≤ N := by
  calc
    ∑ i, a i ≤ ∑ _i : Fin k, 2*M := Finset.sum_le_sum (fun i _ ↦ ha i)
    _ ≤ N := by simpa [Nat.mul_comm, Nat.mul_left_comm, Nat.mul_assoc] using h

/-- Exact first-difference identity underlying the nonzero double-pole kernel. -/
theorem edgeSumStep (z : ℂ) (K : ℕ) :
    (z-(K+1)*z^(K+1)+K*z^(K+2))+(1-z)^2*(K+1)*z^(K+1) =
      z-(K+2)*z^(K+2)+(K+1)*z^(K+3) := by
  simp only [pow_succ]
  ring

/-- Finite truncation of the rational edge profile; no positivity assumptions. -/
theorem finiteEdgeSum (z : ℂ) (K : ℕ) :
    (1-z)^2*∑ k ∈ Finset.range (K+1), (k:ℂ)*z^k =
      z-(K+1)*z^(K+1)+K*z^(K+2) := by
  induction K with
  | zero => simp
  | succ K ih =>
    rw [Finset.sum_range_succ, mul_add, ih]
    push_cast
    convert edgeSumStep z K using 1 <;> ring

end Bgs.DimensionEcho

#print axioms Bgs.DimensionEcho.boxReturn
#print axioms Bgs.DimensionEcho.sameCell
#print axioms Bgs.DimensionEcho.echoResidue
#print axioms Bgs.DimensionEcho.upperEdge
#print axioms Bgs.DimensionEcho.stableDegree
#print axioms Bgs.DimensionEcho.edgeSumStep
#print axioms Bgs.DimensionEcho.finiteEdgeSum
