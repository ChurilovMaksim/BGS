import Lean
theorem lower_seam_q_range (N p l : Int) (_hp : 1 ≤ p) (hl : 0 ≤ l)
    (hup : l ≤ 2*p-2) :
    N-p+1 ≤ N+p-1-l ∧ N+p-1-l ≤ N+p-1 := by omega
theorem lower_seam_no_center (N p l : Int) (hp : 2*p < N)
    (hl : l ≤ 2*p-2) : l < N-1 := by omega
theorem moving_h_rectangle (S d u h : Int) (_hd : 0 ≤ d)
    (hu1 : 100-d ≤ u) (hu2 : u ≤ 100+d)
    (hh1 : S*(100+d) ≤ h) (hh2 : h ≤ 2*S*(100-d))
    (hS : 0 ≤ S) : S*u ≤ h ∧ h ≤ 2*S*u := by
  constructor
  · exact Int.le_trans (Int.mul_le_mul_of_nonneg_left hu2 hS) hh1
  · exact Int.le_trans hh2 (Int.mul_le_mul_of_nonneg_left hu1 (by omega))
theorem low_endpoint_jensen (u y : Int) (_hu : u ≤ 1) :
    u - min u y = max 0 (u-y) := by omega
theorem high_endpoint_jensen (u y : Int) :
    y - min u y = max 0 (y-u) := by omega
