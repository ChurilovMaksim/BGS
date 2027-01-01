import Std
namespace SingleClock
/-- Cross-multiplied uniform upper bound for EK: 1/2+(6/41+6/35)/16 = 746/1435. -/
def numK : Nat := 8*41*35+6*35+6*41
def denK : Nat := 16*41*35
/-- The nonuniform Haar bare comb's coherent real return exceeds 0.847. -/
theorem bare : 2*denK*1000>(3*1000+847)*numK := by decide
/-- Rational upper on the unpowered n=33 transport cost after inverse-mark improvement. -/
theorem lastCost :
  4*22*5*24914*3491*4*41*1000*1000 <
      726*(7*41*100000*1000*5)*(41*1000+35*554) := by decide
/-- Cruder small-transport version using e<2.72. -/
theorem prefixCost : 4*22*5*82*272*100000 < 343*7*41*100000*100 := by decide
/-- The preserved positive phase-aligned mean gives the two displayed thresholds. -/
theorem p33 : (847-726)^2>14*1000 := by decide
theorem p32 : (84700-343)^2>71*100000000 := by decide
/-- Exact elementary second-order expansion at a positive rational point p/q. -/
theorem reciprocalRemainder (p q : Int) :
    4*q*q=(3*q-p)*(q+p)+(p-q)*(p-q) := by grind
end SingleClock
