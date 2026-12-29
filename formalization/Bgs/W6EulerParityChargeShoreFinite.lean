import Lean

/-! Exact finite identities underlying the two physical Euler parity shores.
No asymptotic W6 input, infinite product, or BGS conjecture is asserted here. -/
namespace Bgs.W6EulerParityChargeShoreFinite

/-- Neutral and charged weights are assigned per *distinct* label. -/
def shores : List (Rat × Rat) → Rat × Rat
  | [] => (1,0)
  | (a,b)::t =>
      let p := shores t
      (a*p.1+b*p.2,a*p.2+b*p.1)

/-- The marked polynomial evaluated at +1 or -1. -/
def marker (z : Rat) : List (Rat × Rat) → Rat
  | [] => 1
  | (a,b)::t => (a+z*b)*marker z t

/-- Exact projector for all finite label systems, including signed weights. -/
theorem sumOfShores (xs : List (Rat × Rat)) :
    (shores xs).1 + (shores xs).2 = marker 1 xs := by
  induction xs with
  | nil => simp only [shores,marker]; grind
  | cons p t ih =>
    rcases p with ⟨a,b⟩
    simp only [shores,marker]
    grind

theorem differenceOfShores (xs : List (Rat × Rat)) :
    (shores xs).1 - (shores xs).2 = marker (-1) xs := by
  induction xs with
  | nil => simp only [shores,marker]; grind
  | cons p t ih =>
    rcases p with ⟨a,b⟩
    simp only [shores,marker]
    grind

theorem evenProjector (xs : List (Rat × Rat)) :
    (shores xs).1 = (marker 1 xs + marker (-1) xs)/2 := by
  have hp := sumOfShores xs
  have hm := differenceOfShores xs
  grind

theorem oddProjector (xs : List (Rat × Rat)) :
    (shores xs).2 = (marker 1 xs - marker (-1) xs)/2 := by
  have hp := sumOfShores xs
  have hm := differenceOfShores xs
  grind

/-- Equal on-origin and neutral second moments give the required quadratic germ. -/
theorem fullQuadraticMarker (z s : Rat) :
    -(z-z^2)*(2*s)/2 - (1-z)*(2*s)/2 = (z^2-1)*s := by grind

/-- Keeping the two errors separate prevents using a positive square as a
replacement for an unconjugated doubled harmonic. -/
theorem quadraticErrors (z s a b : Rat) :
    -(z-z^2)*(2*s+a)/2 - (1-z)*(2*s+b)/2 - (z^2-1)*s =
       -(z-z^2)*a/2-(1-z)*b/2 := by grind

/-- The nonneutral quadratic coefficient does not in general vanish at z=-1. -/
theorem minusOneQuadraticResidual (v q : Rat) :
    -((-1 : Rat)-(-1)^2)*v/2-(1-(-1 : Rat))*q/2 = v-q := by grind

/-- Real part squared is the sum of neutral and genuine doubled-charge terms. -/
theorem squareSplitting (x y : Rat) :
    x^2 = ((x^2+y^2)+(x^2-y^2))/2 := by grind

/-- All laps carry their actual integer charge; a second lap is not a new
primitive. A neutral mixed monomial can have an odd number of lap insertions. -/
theorem mixedRepeatChargeIsNeutral (r : Int) :
    r+r-2*r=0 := by grind

/-- The numerator identity behind positivity of the two-radius kernel. -/
theorem twoRadiusPositiveNumerator (ch ct : Rat) :
    2*(2*ch^2-1-ct)-2*ch*(ch-ct)=2*(ch-1)*(ch+1+ct) := by grind

/-- Count parity under a common shift: a positive mean number of points controls
the probability of odd counts without any higher-moment bound. -/
theorem intensityParityLowerBound (oddMass mean : Rat) (h : oddMass≤mean) :
    1-2*mean≤(1-oddMass)-oddMass := by grind

/-- Combining the two real parts of opposite saddles keeps the cosine and
kills the sine in the even sector. -/
theorem evenSaddleRealImag (x y : Rat) :
    (x+x)/2=x ∧ (y+(-y))/2=0 := by grind

theorem oddSaddleRealImag (x y : Rat) :
    (x-x)/2=0 ∧ (y-(-y))/2=y := by grind

end Bgs.W6EulerParityChargeShoreFinite
