import Std
namespace BGS.NativeDihedralResonance

theorem fareyAdjacent :
 (41101795207422555659666:Int)*78993058924161992954307
 -32747385534148057004551*99145518878847354461411=1 := by decide

theorem rationalDenominator (p q : Int)
 (hL : 32747385534148057004551*q < 78993058924161992954307*p)
 (hU : 99145518878847354461411*p < 41101795207422555659666*q) :
  10^23 < q := by omega

theorem rankTwoTraceNumerator :
 (2:Int)*(33201^2*(150)^2+1323^2*(2400)^2+25823^2*(1000)^2-343^2*(48000)^2) > 0 := by decide

theorem mixedDeckSupport (p l : Int) (hl : l=4) (h : 4*p-3*l=116) :
  p=32 ∧ l≠116 := by omega

theorem fourthHJFactor : (24389:Nat) = 29^3 := by decide

theorem wideCauchy : (6:Nat)*3000^5*10^62 < 15*10^79 := by decide
#print axioms fareyAdjacent
#print axioms rationalDenominator
#print axioms rankTwoTraceNumerator
#print axioms mixedDeckSupport
#print axioms fourthHJFactor
#print axioms wideCauchy
end BGS.NativeDihedralResonance
