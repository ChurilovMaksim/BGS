import Std
namespace Bgs.ResonantInteriorGuard

def bareSeries (z : Rat) : Rat :=
  (56 / 9) / (1 - 7*z) - (32 / 7) / (1-z/7) +
    ((-80)/(1-z/49) - 360/(1+z/49))/441

theorem growing_one_date_canonical :
    ((48 : Rat)/49)^2 *
      ((343/48)*bareSeries (1/49) - (14/3)*bareSeries (1/343)) =
    (80600387828744 : Rat)/10071566693925 := by native_decide

theorem diagonal_two_date_canonical :
    (1-(1 : Rat)/7^4)*bareSeries (1/7^4)/2 =
    (48755638960 : Rat)/145385420427 := by native_decide

theorem scalar_return_star_weight :
    16*(1-4*((12:Rat)/7-3/2))^2*((12:Rat)/7) =
      (192:Rat)/343 := by native_decide

theorem clock_pair (m k L t : Int) (hk : k=m+1)
    (ht : t=L*(m/(2*L))) (hL : 0 < L) :
    2*t ≤ k := by
  have hh : m % (2*L) + (2*L)*(m/(2*L)) = m := Int.emod_add_mul_ediv m (2*L)
  have hr : 0 ≤ m % (2*L) := Int.emod_nonneg _ (by omega)
  rw [ht, hk]
  have h : (2*L)*(m/(2*L)) ≤ m := by omega
  have e : 2*(L*(m/(2*L)))=(2*L)*(m/(2*L)) := by grind
  rw [e]
  omega

end Bgs.ResonantInteriorGuard
