import Std

/-! Exact prequantum deck polynomial, parity, and a finite random-phase word
identity in Std only. Does not formalize Hamiltonian perturbation, LW, or CLT. -/
namespace Bgs.ExplicitProbeOddDeck20261211
def pos (q p : Int) := 3*q-4*p
def mom (q p : Int) := -2*q+3*p
def B (q p : Int) := -3*q*q+8*q*p-6*p*p

theorem doubled_action (q p : Int) :
  2*B q p = pos q p * mom q p - p*q := by
  unfold B pos mom
  grind

theorem deck_lift (q p a b : Int) :
  B (q+a) (p+b) - B q p = mom a b * pos q p - b*q + B a b := by
  unfold B pos mom
  grind

theorem deck_parity (a b : Int) :
  pos a b * mom a b - a*b = 2*B a b := by
  unfold B pos mom
  grind

theorem odd_half_cancels (a b j : Int) :
  (1-(2*j+1))*a*b = 2*(-j*a*b) := by grind

theorem four_independent_bare_fixed :
  (2:Nat) * 4^2 - 4 = 7*4 := by decide
theorem two_clock_bare_diagonal :
  (4+14*4 : Nat)*8=15*32 := by decide
#print axioms doubled_action
#print axioms deck_lift
#print axioms deck_parity
#print axioms odd_half_cancels
#print axioms four_independent_bare_fixed
#print axioms two_clock_bare_diagonal
end Bgs.ExplicitProbeOddDeck20261211
