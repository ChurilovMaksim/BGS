import Lean

/-! Scoped finite covariance, replacement-of-one-binary-coordinate, and explicit
rational endpoint bookkeeping. This does not formalize the sine process in Lean. -/
namespace Bgs.SparseSineColorCalibrationFinite

/-- The nonmonotone covariance is trapped after the opposing count cross terms cancel. -/
theorem covarianceFromAssociation (c x y n : Rat)
    (hpp : n+x+y+c≤0) (hmm : n-x-y+c≤0) (hpm : n+x-y-c≤0) (hmp : n-x+y-c≤0) :
    n≤c ∧ c≤-n := by grind

/-- Real two-valued replacement works for every event of the entire preceding vector. -/
theorem splitEvent (a b : Rat) (y : Bool) :
  (if y then b else a) = a + (if y then (1:Rat) else 0)*(b-a) := by cases y <;> simp <;> grind

theorem targetedPositiveNegative (d g b : Rat) (hb : 0≤b) (hcut : b≤1655/100000000)
    (hg : g≤758/100000000) (hcost : d≤b*(1+b)+g) : d<2414/100000000 := by
  have hz := Rat.mul_nonneg (show 0≤1655/100000000-b by grind) (show 0≤1+b+1655/100000000 by grind)
  grind

theorem threeSampleWitness (d s : Rat) (hd : d≤181591/1000000) (hs : s≤250134/1000000) :
    1-3*d-s>2050/10000 := by grind

/-- Sum of pair distances to the inverse square for the real four-position lattice. -/
theorem squareGapSumFour : (3:Rat)/1^2+2/2^2+1/3^2=65/18 := by grind

end Bgs.SparseSineColorCalibrationFinite
