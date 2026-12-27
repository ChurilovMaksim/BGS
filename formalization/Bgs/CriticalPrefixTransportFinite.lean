import Std

/-! Finite arithmetic controls; no claim to mechanize Fourier large sieve or native transport. -/
namespace CriticalPrefixTransport

/-- Coefficients in the combined short/long octave bound, using π²<10. -/
theorem octaveConstants : (27:Nat)*10+288=558 ∧ 18*10+216=396 := by decide

/-- Summing the sorted source bounds for long arcs gives the indicated second-moment cap. -/
theorem longCell (q n costs : Int) (h:q*(q+1)≤2*n*q+4*costs) (hq:0≤q) :
  q*q≤2*n*q+4*costs := by grind

/-- Integer strict endpoints identify precisely 175 dyadic prefix octaves at N=41^33. -/
theorem literalClock : 4*(2:Nat)^174<41^33 ∧ 41^33<4*2^175 ∧ 8*33+1=265 := by decide

/-- Cross-multiplied literal mixed W2/W1 two-leg upper, decimal arithmetic entirely exact. -/
theorem literalMixedNumerator :
  (8:Nat)*(279+33*265)*233^2+2*(558*175+198*265)*16140=8765105088 := by decide

/-- Safe rational square-root bounds at the true level 33, relevant to the advertised <9500 cap. -/
theorem finalLiteralCap : (8765105088:Nat)<937^2*10000 ∧ (14:Nat)*16<15^2 ∧
  (4*937+10*15:Nat)^2<9500*40^2 := by decide

#print axioms octaveConstants
#print axioms longCell
#print axioms literalClock
#print axioms literalMixedNumerator
#print axioms finalLiteralCap
end CriticalPrefixTransport
