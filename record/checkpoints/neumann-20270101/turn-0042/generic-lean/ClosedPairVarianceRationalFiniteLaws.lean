import Std
/-! An arbitrary-size finite weighted positive energy identity from 72a5eb48. This
is the algebraic core of the aperture-free readout, not the Cauchy/Sine process limit. -/
namespace ClosedPairVarianceFiniteLaw
structure Atom where
  x : Rat
  w : Rat
  positive : 0 ≤ w

def m0 : List Atom → Rat
  | [] => 0
  | a::r => a.w+m0 r
def m1 : List Atom → Rat
  | [] => 0
  | a::r => a.w*a.x+m1 r
def m2 : List Atom → Rat
  | [] => 0
  | a::r => a.w*a.x^2+m2 r
def cross (x : Rat) : List Atom → Rat
  | [] => 0
  | a::r => a.w*(x-a.x)^2+cross x r
def pairs : List Atom → Rat
  | [] => 0
  | a::r => a.w*cross a.x r+pairs r
theorem crossExpands (x : Rat) (r : List Atom) :
    cross x r = x^2*m0 r - 2*x*m1 r + m2 r := by
  induction r with
  | nil => simp [cross,m0,m1,m2]; grind
  | cons a t ih => simp only [cross,m0,m1,m2]; grind
/-- Genuine unordered pair energy including all labels, with repeats allowed. -/
theorem weightedPairIdentity (r : List Atom) :
    pairs r = m0 r*m2 r-(m1 r)^2 := by
  induction r with
  | nil => simp [pairs,m0,m1,m2]; grind
  | cons a t ih =>
    simp only [pairs,m0,m1,m2]
    have h := crossExpands a.x t
    grind
theorem sqNonnegative (x : Rat) : 0 ≤ x*x := by
  by_cases hx : 0 ≤ x
  · exact Rat.mul_nonneg hx hx
  · have hn : 0 ≤ -x := by grind
    have hh := Rat.mul_nonneg hn hn
    grind
theorem crossNonnegative (x : Rat) (r : List Atom) : 0 ≤ cross x r := by
  induction r with
  | nil => simp [cross]
  | cons a t ih =>
    have h := sqNonnegative (x-a.x)
    have h0 : 0≤(x-a.x)^2 := by grind
    have hp := Rat.mul_nonneg a.positive h0
    simp [cross]
    grind
theorem pairsNonnegative (r : List Atom) : 0≤pairs r := by
  induction r with
  | nil => simp [pairs]
  | cons a t ih =>
    have hp := Rat.mul_nonneg a.positive (crossNonnegative a.x t)
    simp [pairs]
    grind
theorem exactCauchySchwarz (r : List Atom) : (m1 r)^2≤m0 r*m2 r := by
  have h := weightedPairIdentity r
  have h0 := pairsNonnegative r
  grind
theorem tangentFactorization (x a : Rat) :
    a^3-3*a*x^2+2*x^3=(x-a)^2*(2*x+a) := by grind
/-- The pointwise convex tangent used for the genuine random denominator,
with positive factors cleared, holding for all nonnegative rational arguments. -/
theorem genuineDenominatorTangent (x a : Rat) (hx : 0≤x) (ha : 0≤a) :
    3*a*x^2 - 2*x^3 ≤ a^3 := by
  have hc : 0≤2*x+a := by grind
  have hh := sqNonnegative (x-a)
  have hs : 0≤(x-a)^2 := by grind
  have hp := Rat.mul_nonneg hs hc
  have he := tangentFactorization x a
  grind
#print axioms crossExpands
#print axioms weightedPairIdentity
#print axioms sqNonnegative
#print axioms crossNonnegative
#print axioms pairsNonnegative
#print axioms exactCauchySchwarz
#print axioms tangentFactorization
#print axioms genuineDenominatorTangent
end ClosedPairVarianceFiniteLaw
