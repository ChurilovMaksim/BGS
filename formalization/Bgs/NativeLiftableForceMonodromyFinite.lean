import Std
/- The deck cocycle is integral. Core elementary identities only; continuous
   spectral perturbation calculus is not asserted formally here. -/
namespace BGS.NativeLiftableForceMonodromyFinite

theorem smallMultipleIsZero (n t x : Int) (hn : 0 < n) (eq : x = n*t)
    (lo : -n < x) (hi : x < n) : t = 0 := by
  by_cases hp : 0 < t
  · have h : n ≤ n*t := by
      have := Int.mul_le_mul_of_nonneg_left (show 1 ≤ t by omega)
         (show 0 ≤ n by omega)
      simpa using this
    omega
  · by_cases hm : t < 0
    · have h : n*t ≤ -n := by
        have := Int.mul_le_mul_of_nonneg_left (show t ≤ -1 by omega)
          (show 0 ≤ n by omega)
        simpa using this
      omega
    · omega

/-- Two possible source horizontals compatible with one actual memory imply
    identical old vertical innovation modulo four. -/
theorem hiddenDeckUnique (w w' t : Int) (eq : w-w'+4*t=0) :
    w % 4 = w' % 4 := by omega

/-- Register update after the true previous innovation's coboundary. -/
theorem deckGauge (u e₁ e₂ f₂ : Int) :
    (3*u+(-4*e₁+3*e₂-f₂)+f₂)%4=(3*(u+e₂))%4 := by omega

theorem weightedDeckGauge (u n e₁ e₂ f₂ : Int) :
    3*u+n*(-4*e₁+3*e₂-f₂)+n*f₂
       = 3*(u+n*e₂)-4*(n*e₁) := by
  grind

/-- Fixed states of the register for one odd clock. -/
theorem oneClock (w : Nat) (hw : w < 4) :
    3*w%4=w ↔ w=0 ∨ w=2 := by omega
/-- The two-step permutation is the identity modulo four. -/
theorem twoClocks (w : Nat) : (3*(3*w))%4=w%4 := by omega
/-- One swapped pair and two fixed points contribute the 3 positive / 1
    negative copy of every physical pole. -/
theorem plusMinusMultiplicity : [(3*0)%4,(3*1)%4,(3*2)%4,(3*3)%4] =
    ([0,3,2,1] : List Nat) := by decide
end BGS.NativeLiftableForceMonodromyFinite
