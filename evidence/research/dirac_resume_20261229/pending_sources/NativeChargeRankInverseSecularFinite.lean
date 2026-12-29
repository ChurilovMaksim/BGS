import Lean

/-! Finite algebra of the projective residue differential, balanced charges
and conditional rank cutoff. The infinite native Galois action, exterior
irreducibility, Kähler differential rank theorem and asymptotic BGS are
not formalized by these controls. -/
namespace Bgs.NativeChargeRankInverseSecularFinite

/-- Finite rational row pairing, with nodes indexed from zero. -/
def rowPair (w u : Nat → Rat) : Nat → Rat
  | 0 => 0
  | n+1 => rowPair w u n + w n * u n

/-- An arbitrary finite row commutes with the linear logarithmic residue pencil. -/
theorem rowPencil (w u v : Nat → Rat) (a b : Rat) (n : Nat) :
    rowPair w (fun j => a*u j-b*v j) n =
    a*rowPair w u n-b*rowPair w v n := by
  induction n with
  | zero => simp only [rowPair]; grind
  | succ n ih =>
    simp only [rowPair, ih]
    grind

/-- If the differentiated Lagrange row has the Euler moment identity,
the eigenvalue of that row in the pencil is exactly a-b*l. -/
theorem residuePencilEigenvalue (w u v : Nat → Rat) (a b l : Rat) (n : Nat)
    (h : rowPair w v n = l*rowPair w u n) :
    rowPair w (fun j => a*u j-b*v j) n = (a-b*l)*rowPair w u n := by
  rw [rowPencil, h]
  grind

/-- Odd-dimensional inverse-squared secular derivatives cannot hit a zero
of this residue pencil, for any integer row (including all admissible rows). -/
theorem oddSlopeNoResonance (s l : Int) :
    (2*s+1)-2-2*l ≠ 0 := by omega

/-- The expected even-dimensional exceptional row. -/
theorem evenSlopeResonance (s : Int) :
    2*s-2-2*(s-1)=0 := by omega

/-- The exact one-symmetric-scalar rank cost in the underdetermined range. -/
theorem canonicalIndependentThreshold (d r : Nat) (h : r<d) :
    (1+min (d-1) r) = 1+min d r := by omega

/-- Conditional algebraicity at and above the threshold, assuming positive
full dimension; there is no conditional transdeg one at the boundary. -/
theorem canonicalAlgebraicThreshold (d r : Nat) (hd : 0<d) (h : d≤r) :
    (1+min (d-1) r) = min d r := by omega

/-- Rational transposition score for exterior degree is injective as
a function of the degree after scaling by the common ambient factor. -/
theorem hookScoresSeparate (n a b : Int) (h : n-1-2*a=n-1-2*b) : a=b := by omega

/-- Allocation bookkeeping for the eight verified valuation classes at each
new digit of the native 41-power tower. -/
theorem valuationQuota (n : Nat) (hn : 1≤n) :
    8+8*(n-1)=8*n := by omega

/-- Strictly lower or higher adjacent numerator bands cannot collide. -/
theorem separatedNumeratorBands (x y m l : Int)
    (hgap : x+8≤y) (hm' : m≤15)
    (hl : 8≤l) : x+m+1 < y+l+1 := by omega

end Bgs.NativeChargeRankInverseSecularFinite

#print axioms Bgs.NativeChargeRankInverseSecularFinite.rowPencil
#print axioms Bgs.NativeChargeRankInverseSecularFinite.residuePencilEigenvalue
#print axioms Bgs.NativeChargeRankInverseSecularFinite.oddSlopeNoResonance
#print axioms Bgs.NativeChargeRankInverseSecularFinite.evenSlopeResonance
#print axioms Bgs.NativeChargeRankInverseSecularFinite.canonicalIndependentThreshold
#print axioms Bgs.NativeChargeRankInverseSecularFinite.canonicalAlgebraicThreshold
#print axioms Bgs.NativeChargeRankInverseSecularFinite.hookScoresSeparate
#print axioms Bgs.NativeChargeRankInverseSecularFinite.valuationQuota
#print axioms Bgs.NativeChargeRankInverseSecularFinite.separatedNumeratorBands
