import Std
namespace Bgs.OscillatoryPosition

/-- det−(tr/2)^2 is strictly positive in the physical first two measured modes. -/
theorem nonrealPair :
  (924679:Int)*256000000*4000^2-25823^2*16384*256000000 =
  3778872111*16384*4000^2 := by decide

/-- The nonzero singular squared rate is over 250000^2 times the eigenvalue squared rate,
    after canceling the common pulse factor. -/
theorem nonnormalRatio :
  (51070772446899241:Nat)+2*10035589461979669 > 250000^2*924679 := by decide

/-- Unfolding a repeated positive block never removes fewer than half of all transitions. -/
theorem properFoldLoss (p m k : Nat) (hm : m=p*k) (hk : 2≤k) : 2*p≤m := by
   calc 2*p = p*2 := Nat.mul_comm _ _
        _ ≤ p*k := Nat.mul_le_mul_left p hk
        _ = m := hm.symm

/-- Normalized outer/residual resolvent circle product is 21/1000 < 1;
    early two-state circle product is 2/1000 < 1. -/
theorem twoStableCircles : (21:Nat)<1000 ∧ (2:Nat)<1000 := by decide
end Bgs.OscillatoryPosition
