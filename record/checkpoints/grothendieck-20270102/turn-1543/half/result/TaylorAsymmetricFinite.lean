import Std
namespace TaylorAsymmetric
-- Numerical inequalities in rational fixed-point form.
theorem taylor_exponent : (1001 : Nat) * (176000-1) - 1000*176000 > 174944 := by decide
-- Direct rational calculation: 2(.494*3.08−1.012)>1.015.
theorem all_large_dates : (2 : Nat) * (494*3080-1012000) > 1015000 := by decide
-- .8118 + .223 > 1.015.
theorem asymmetric_25 : (8118 : Nat) + 2230 > 10150 := by decide
-- .5544 + .47 > 1.015.
theorem asymmetric_30 : (5544 : Nat) + 4700 > 10150 := by decide
-- .015 loss exceeds .00228 + .00003 + .005.
theorem canonical_margin : (15000 : Nat) > 2280 + 30 + 5000 := by decide
#print axioms taylor_exponent
#print axioms all_large_dates
#print axioms asymmetric_25
#print axioms asymmetric_30
#print axioms canonical_margin
end TaylorAsymmetric
