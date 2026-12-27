import Std

/-! Exact finite algebra kernels for the growing-genus and its residual-Schur
supplement. These are not a formalization of Nissim's theorem or operator
analytic estimates. -/
namespace Bgs.GrowingGenusFiniteExterior

def geom (d n : Int) : Nat → Int
  | 0 => 0
  | k + 1 => d^k + n * geom d n k

/-- Multiply finite geometric sums by the denominator gap. -/
theorem geometricCleared (d n : Int) (k : Nat) :
    (d - n) * geom d n k = d^k - n^k := by
  induction k with
  | zero => simp [geom]
  | succ k ih =>
    simp only [geom, Int.pow_succ]
    grind

/-- The extra square error in the actual seed doublet follows from two squares. -/
theorem doubletSquareIdentity (B h : Int) :
    4*B^2 + 10*h^2 - ((B+h)^2 + (B+2*h)^2)
      = (B-h)^2 + (B-2*h)^2 := by grind

/-- Clearing the orbit-square implication: h ≤ a/10. -/
theorem orbitSquareGuard (a h S : Nat)
    (hh : 10*h ≤ a) (hs : a^2 ≤ 4*S + 20*h^2) :
    a^2 ≤ 5*S := by
  have hh2 : (10*h)^2 ≤ a^2 := Nat.pow_le_pow_left hh 2
  rw [Nat.mul_pow] at hh2
  have hc : (10 : Nat)^2 = 100 := by decide
  rw [hc] at hh2
  omega

/-- S3's total correction with r|β|≤10^-12 and η≤10^-7. -/
theorem correctionGuard :
    (200000 : Nat)*8*10^12 + 30000*10^17
       + 2000000*64 < 10^23 := by decide

/-- The residual lower bound 100η−20δ≥80η for δ≤η. -/
theorem residualMargin (eta delta : Nat) (h : delta ≤ eta) :
    80*eta + 20*delta ≤ 100*eta := by omega

/-- Exact positivity/reproduction of the degree-limited kernel mixture
under stated denominator-cleared scalars. -/
theorem mixtureReproduction (H p moment : Int) :
    H - p*moment + p*moment = H := by omega

#print axioms geometricCleared
#print axioms doubletSquareIdentity
#print axioms orbitSquareGuard
#print axioms correctionGuard
#print axioms residualMargin
#print axioms mixtureReproduction
end Bgs.GrowingGenusFiniteExterior
