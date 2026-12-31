import Lean

/-! Exact parity and native constants only. -/
namespace Bgs.PhysicalParityCompleteCanonicalFinite

theorem single_flip (n : Nat) : (n+1)%2=1-n%2 := by omega

theorem one_odd_survives (o removed : Nat) (h : o ≤ 1) : o+removed ≤ 1+removed := by omega

theorem bad_partner_bound (g u b : Nat) (h : g+u ≤ b) :
 1+b+g+u ≤ 1+2*b := by omega

theorem threshold_tail_bound (n k r b : Nat) (hn : n=2*r+1)
 (hk : k≤r) (h : n-2*k≤1+2*b) : r-k≤b := by omega

theorem column_square_budget (a : Rat) (h : 0 ≤ a) (hh : a ≤ 2) :
 a*a ≤ 2*a := Rat.mul_le_mul_of_nonneg_right hh h

theorem total_budget (A B h : Rat) (hh : B≤4*h) : A+2*B≤A+8*h := by grind

theorem almost_all_fraction : 1000*4*41 < 20*10000 := by decide

theorem total_nuclear_factor : (22*41+8*10)*41 < 202*200 := by decide

theorem restricted_factor : (22*41)*41*1000 < 186*200*999 := by decide

theorem cubic_small : 15*10^52*1000*186^3 < 999*10^60 := by decide

theorem cubic_middle : 7*10^26*1000*(186*6)^3 < 999*10^36 := by decide

theorem cubic_upper : 17*10^4*1000*(186*965)^3 < 999*10^21 := by decide

theorem first_max : 20*(7*41^2)^2 < 52630^2 := by decide

theorem first_cubic : 6*10^227*(7*41^2)^3 < 10^240 := by decide

theorem disk_threshold : 41^(2*24)*1000 < 3*10^80 := by decide

end Bgs.PhysicalParityCompleteCanonicalFinite
