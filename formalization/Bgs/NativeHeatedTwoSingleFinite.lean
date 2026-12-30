import Mathlib

/-! Finite algebra/rational kernels; no formalization of native W6, heat
characters, Riemann limits, or conditional limiting sign compensation. -/
namespace Bgs.NativeHeatedTwoSingleFinite

def angular (d L : ℤ) : ℤ := max 0 (min (L+1) (2*d-1-L))

theorem angular_shift (d L k : ℤ) (hk : 0 ≤ k) :
    |angular d L - angular d (L-k)| ≤ k := by
  rw [abs_le]
  unfold angular
  simp only [max_def, min_def]
  split_ifs at * <;> omega

theorem angular_saturated (d N L : ℤ) (h1 : d ≥ N) (h2 : 0 ≤ L) (h3 : L ≤ N-2) :
    angular d L = L+1 := by
  unfold angular
  simp only [max_def, min_def]
  split_ifs at * <;> omega

theorem persistent_sign_constants :
    (1/8 : ℚ)*(40/169)*(1/16)=5/2704 ∧
    (11/16 : ℚ)*(1/16)*4*(8/81)*(1/16)=11/10368 := by norm_num

theorem separated_energy_certificate :
    (1/32 : ℚ)*(1/16)*(21/32)*(32/1089)=7/185856 ∧
    (8/3 : ℚ)*(12/49)*(1/2)=16/49 ∧
    (25/16 : ℚ)-187/128=13/128 ∧
    (4*9*3 : ℚ)*13/128>10 ∧
    (5/2 : ℚ)^10>(16/49)/(7/185856) := by norm_num

theorem half_time_certificate :
    (1/16 : ℚ)*(7/16)*(16/289)=7/4624 ∧
    (12/49 : ℚ)*(4/5)=48/245 ∧
    (18 : ℚ)*(25/4)*(3/2)>48*4624/(245*7) := by norm_num

theorem matched_division (L E A : ℝ) :
    L*(1+A*E)-1 = (L-1)+A*(L*E) := by ring

end Bgs.NativeHeatedTwoSingleFinite
