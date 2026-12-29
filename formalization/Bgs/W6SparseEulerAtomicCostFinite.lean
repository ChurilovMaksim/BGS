import Lean

/-! Exact finite algebra isolated from sparse primitive Euler retuning.  These facts
do not assert the native W6 estimates, existence of a new spectrum, or a plateau. -/
namespace Bgs.W6SparseEulerAtomicCostFinite

/-- The rational vector identity behind a reflection of a genuine complex phasor. -/
theorem reflectionNormGap (x y u v t : Rat) (ht : t=x*u+y*v) :
    (x-2*t*u)^2+(y-2*t*v)^2-(x^2+y^2)=4*t^2*(u^2+v^2-1) := by
  subst t
  grind

/-- Reflecting in the hyperplane perpendicular to a unit vector preserves the modulus. -/
theorem reflectionKeepsRadius (x y u v t : Rat) (ht : t=x*u+y*v) (h : u^2+v^2=1) :
    (x-2*t*u)^2+(y-2*t*v)^2=x^2+y^2 := by
  have p := reflectionNormGap x y u v t ht
  grind

/-- The signed displacement has no transverse component; a half-turn usually does. -/
theorem exactDisplacementDirection (x y u v t : Rat) :
    ((x-2*t*u)-x)*v=((y-2*t*v)-y)*u := by grind

/-- In a unit direction the longitudinal signed displacement is exactly twice the
opposite projection, not the modulus of that projection with a preselected sign. -/
theorem exactSignedStep (x y u v t : Rat) (h : u^2+v^2=1) :
    ((x-2*t*u)-x)*u+((y-2*t*v)-y)*v = -2*t := by grind

/-- A positive first unknown difference leaves at most one step-sized scalar deficit. -/
theorem lastStepGap (target used nxt cap : Rat) (h1 : used≤target) (h2 : target≤used+nxt)
    (h3 : nxt≤cap) : 0≤target-used ∧ target-used≤cap := by grind

/-- Subtract all already assigned repeated laps before registering the new first lap. -/
theorem signedRepeatRestoration (actual target proper firstLap : Rat)
    (h : firstLap=target-actual-proper) : actual+firstLap+proper=target := by grind

/-- Exact two-clock Euler/Newton identity in trace and polynomial conventions. -/
theorem degreeTwoNewton (a b : Rat) :
   ((a+b)^2-(a^2+b^2))/2=a*b := by grind

/-- Multiplicity, not the number of distinct support sites, is what Parseval squares. -/
theorem twoAtomEnergy (q : Int) : q^2+(-q)^2=2*q^2 := by grind

/-- Distinct positive and negative integer atoms carry at least two squares. -/
theorem nonzeroPairCost (a b : Nat) (ha : 1≤a) (hb : 1≤b) :
  2≤a*a+b*b := by
  have aa : 1*1 ≤ a*a := Nat.mul_le_mul ha ha
  have bb : 1*1 ≤ b*b := Nat.mul_le_mul hb hb
  omega

/-- For a signed residual an additive error cannot be silently absorbed in the target. -/
theorem twoSidedCostTransfer (cost d w err tiny : Rat)
    (h1 : d-err≤w) (h2 : w≤d+err) (h3 : w≤cost) (h4 : cost≤w+tiny) :
    d-err≤cost ∧ cost≤d+err+tiny := by grind

end Bgs.W6SparseEulerAtomicCostFinite
