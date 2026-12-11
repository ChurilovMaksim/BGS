import Std
namespace BGS.NativeSubleadingResonance
theorem widthFour (l n : Int) (h : l=8) (v : l≤n) : 8≤n := by omega
theorem noSecondInputBelowEight (l n k : Int) (h : l=4*k)
   (v : -n≤l ∧ l≤n) (hk : k≤ -2 ∨ 2≤k) : 8≤n := by omega
theorem fullCauchyBound :
 (6:Nat)*3000^9*10^49 < 12*10^80 := by decide
theorem secondMargin : (9:Nat)*4*100 < 10^4 := by decide
theorem eigPairSeparated : (96:Nat)*10 + 1110 > 2000 := by decide
#print axioms widthFour
#print axioms noSecondInputBelowEight
#print axioms fullCauchyBound
#print axioms secondMargin
#print axioms eigPairSeparated
end BGS.NativeSubleadingResonance
