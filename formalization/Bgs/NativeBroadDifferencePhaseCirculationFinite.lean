import Lean

/-! Exact finite ingredients of the broad mixed-sign difference
certificate. No statement about semiclassical leakage or the
Lindemann--Weierstrass rank transfer is formalized here. -/
namespace Bgs.NativeBroadDifferencePhaseCirculationFinite

/-- Gaussian integer numerator multiplication by the native ratio
numerator -7 + 24 i. -/
def phaseStep (z : Int × Int) : Int × Int :=
  (-7*z.1-24*z.2,24*z.1-7*z.2)

def phaseNumerator : Nat → Int × Int
  | 0 => (1,0)
  | j+1 => phaseStep (phaseNumerator j)

/-- The ring evaluation i ↦ 2 modulo five sends each phase numerator
power to one, whereas its denominator is a multiple of five. -/
theorem phaseStepModFive (z : Int × Int) :
    ((phaseStep z).1 + 2*(phaseStep z).2) % 5 =
    (z.1+2*z.2) % 5 := by
  unfold phaseStep
  omega

theorem phasePowersModFive (n : Nat) :
    ((phaseNumerator n).1+2*(phaseNumerator n).2)%5=1 := by
  induction n with
  | zero => decide
  | succ n ih =>
    simp only [phaseNumerator,phaseStepModFive,ih]

/-- A real Gaussian numerator cannot equal any real multiple of five.
In particular no positive power of (-7+24 i)/25 is +1 or -1. -/
theorem noSignedRealMultiple (n : Nat) (k : Int) :
    phaseNumerator n ≠ (5*k,0) := by
  intro h
  have hh := phasePowersModFive n
  rw [h] at hh
  omega

/-- The two carrier equations are nondegenerate for every odd
modulus, using only the supplied inverse of two. -/
theorem twoRailsAnnihilator (n x y k l inv2 m : Int)
    (hx : x=n*k) (hy : 2*y-3*x=n*l) (hinv : 2*inv2=1+n*m) :
    y=n*(inv2*(l+3*k)-m*y) := by
  grind

/-- Difference-coordinate source from the second leg and opposite
source from the first leg lead to exactly the same output labels. -/
theorem sharedMixedOutput (a b d : Int) :
    (a,a-d+b) = (a+b-b,a+b-d) := by
  congr 1 <;> omega

/-- Propagate multiplicative rail compatibility through an entire
finite cycle; no division by a possible zero coefficient. -/
theorem cyclePower (u : Nat → Rat) (a b : Rat) (n : Nat)
    (h : ∀ j, a*u j=b*u (j+1)) :
    a^n*u 0=b^n*u n := by
  induction n with
  | zero => simp
  | succ n ih =>
    have hn := h n
    rw [Rat.pow_succ,Rat.pow_succ]
    grind

end Bgs.NativeBroadDifferencePhaseCirculationFinite
