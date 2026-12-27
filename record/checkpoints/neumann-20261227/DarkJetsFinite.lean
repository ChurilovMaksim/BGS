import Mathlib

/-!
Independent kernel candidates for the physical dark-jet bound. The first
theorem is the entire all-orders Pascal inequality behind the operator
Taylor bound, not a check of one finite expansion. To apply it, fix q,z,w
and set X(k,t) = ‖A^t(A-z)^(q-k)w - U^t(U-z)^(q-k)w‖ for k ≤ q and
zero above q. At k=0 use the q-th spectral/restriction-size bound C;
at k>0 the initial jets agree; |z|=1 and the triangle inequality give
the Pascal recurrence. The notes supply those operator facts separately.
The rational guards are arithmetic certificates, not a native spectrum run.
-/

namespace Bgs.DarkJets

theorem pascal_majorant (X : ℕ → ℕ → ℝ) (C : ℝ)
    (base : ∀ t, X 0 t ≤ C)
    (init : ∀ k, X (k + 1) 0 ≤ 0)
    (step : ∀ k t, X (k + 1) (t + 1) ≤ X (k + 1) t + X k t) :
    ∀ t k, X k t ≤ (t.choose k : ℝ) * C := by
  intro t
  induction t with
  | zero =>
    intro k
    cases k with
    | zero => simpa using base 0
    | succ k => simpa using init k
  | succ t ih =>
    intro k
    cases k with
    | zero => simpa using base (t + 1)
    | succ k =>
      calc
        X (k + 1) (t + 1) ≤ X (k + 1) t + X k t := step k t
        _ ≤ (t.choose (k + 1) : ℝ) * C + (t.choose k : ℝ) * C :=
          add_le_add (ih (k + 1)) (ih k)
        _ = ((t + 1).choose (k + 1) : ℝ) * C := by
          rw [Nat.choose_succ_succ]
          push_cast
          ring

theorem spectral_cut_fraction (x b f : ℝ) (hb : 0 ≤ b) (hb1 : b < 1)
    (h : x^2 ≤ b^2 + (1 - b^2) * f) :
    (x^2 - b^2) / (1 - b^2) ≤ f := by
  have hp : 0 < (1 - b)*(1+b) :=
    mul_pos (sub_pos.mpr hb1) (by linarith)
  have hd : 0 < 1-b^2 := by nlinarith
  apply (div_le_iff₀ hd).mpr
  nlinarith [h]

private def err (eps : ℚ) (t q : ℕ) : ℚ :=
  2 * (2 * (22/7 : ℚ) * eps * (41/5 : ℚ) * (t : ℚ))^q / (q.factorial : ℚ)

private def packetFloor (D eps : ℚ) (r t q : ℕ) : ℚ :=
  (1-D-(r : ℚ)*(q : ℚ)*(5/41 : ℚ)) * (1-err eps t q)^2

private def bad31 : ℚ := (3/100000 : ℚ)*249*(5/41 : ℚ)

theorem n31_rank_two :
    (0:ℚ) < 1-bad31-2*3*(5/41 : ℚ) ∧
    err (1/1600) 30 3 < 1 ∧
    (13068/100000 : ℚ) < packetFloor bad31 (1/1600) 2 30 3 := by decide

theorem other_finite_guards :
    (26134/100000 : ℚ) < packetFloor bad31 (1/1600) 1 50 5 ∧
    (7133/100000 : ℚ) < packetFloor bad31 (1/1600) 1 80 7 ∧
    (23741/100000 : ℚ) < packetFloor (122/1000) (1/200) 1 5 5 ∧
    (12460/100000 : ℚ) < packetFloor (122/1000) (1/200) 1 7 5 := by decide

theorem cue_benchmark :
    (31/81000 : ℚ) < (13068/100000 : ℚ)/341 ∧
    (31/81000 : ℚ)/(13068/100000 : ℚ) < (293/100000 : ℚ) := by decide

end Bgs.DarkJets
