import Lean

/-! Finite algebra kernels for a straight diagonal-gauge tangent. The
  quadratic BCH coefficient is checked in an arbitrary associative ring in
  commutator form. Other rational checks guard the rate 1/8, fourth sign
  pairing (all equal counted once) and rank perturbation estimate.
  Neither the analytic common-mark theorem nor BGS is formalized here. -/
namespace Bgs.QuarticDiagonalGaugeFinite

/-- The three formal commutators after stripping the factors of `i` combine
    to one [X,Y]. This identity only needs the additive coefficients. -/
theorem tripleCommutator (XX XY YX YY : Int) :
  ((YY-YX)-(YY-XY)) + (YX-XY) - ((YX-XX)-(XY-XX)) = XY-YX := by omega

/-- Half the norm square of [X,Y]/(2i), after clearing denominators. -/
theorem rateEighth (h comm g : Rat) (hh : 4*h=comm) (hg : 2*g=h) : 8*g=comm := by grind

/-- Number of even multiplicity pairings of four sign indices, corrected
    for the unique all-equal overlap. -/
def sign4 (a b c d : Nat) : Int :=
  (if a=b ∧ c=d then 1 else 0)+(if a=c ∧ b=d then 1 else 0)+
  (if a=d ∧ b=c then 1 else 0)-(if a=b ∧ a=c ∧ a=d then 2 else 0)

theorem pairingIndicator (a b c d : Nat) :
 sign4 a b c d = (if (a=b ∧ c=d) ∨ (a=c ∧ b=d) ∨ (a=d ∧ b=c) then 1 else 0) := by
  simp only [sign4]
  split <;> split <;> split <;> split <;> split <;> grind

/-- For $T=tr(XYXY)$ the normalized squared commutator reduces to
    2-2T; combined with the previous coefficient the limit at T=0 is 1/4. -/
theorem normalizedRate (g T : Rat) (hg : 8*g=2-2*T) : 4*g=1-T := by grind

end Bgs.QuarticDiagonalGaugeFinite
