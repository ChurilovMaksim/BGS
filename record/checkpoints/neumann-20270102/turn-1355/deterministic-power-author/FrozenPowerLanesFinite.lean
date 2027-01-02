import Std
/-! Mathematical kernels of the deterministic comparison, not a proof of the underlying weak limit. -/
namespace Bgs.FrozenPowerLanes

theorem residual_nonneg (N b : Int) (h:2*b≤N) : 0≤N-2*b := by omega
theorem residual_upper (N b P : Int) (h:N<2*b+2*P) : N-2*b<2*P := by omega
theorem track_sum_half (a b : Int) (h:a+b=2) : a+b=2 := h
theorem common_phase_mixed (p m x y : Int) :
 (x+y)*p*m=x*(p*m)+y*(p*m) := by grind
theorem equal_opposite_leaves_slope (a h : Int) :
  h*a+(-h)*(1-a)=h*(2*a-1) := by grind
theorem exact_old_grid (z k a : Int) :
 k*(z+a)=k*z+k*a := by grind
theorem true_two_origin_relative (k X v : Int) : k*X+k*v=k*(X+v) := by grind
theorem no_zero_atom_on_sum (a b : Int) (h:a+b=1) : (a+b)^2=1 := by rw[h]; decide
theorem two_tracks_gcd (r k v : Nat) (h : k ∣ r) : Nat.gcd k (1+r*v)=1 := by
  rw [Nat.gcd_rec]
  have hc : k ∣ r*v := Nat.dvd_trans h (Nat.dvd_mul_right ..)
  have hm : (1+r*v)%k = 1%k := by
    rw [Nat.add_mod, Nat.mod_eq_zero_of_dvd hc, Nat.add_zero, Nat.mod_mod]
  rw [hm, ← Nat.gcd_rec k 1]
  exact Nat.gcd_one_right k
theorem factor_two_fundamental_period (P b a : Int) (h : 2*a=b) : P*(2*a)=P*b := by rw[h]
theorem filler_two_track_conservation (N r b : Int) (h : N=r+2*b) : N-2*b=r := by omega
#check two_tracks_gcd
#check equal_opposite_leaves_slope
#check filler_two_track_conservation
end Bgs.FrozenPowerLanes
