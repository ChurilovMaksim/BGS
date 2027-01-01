import Std
import Std.Tactic

/-! Finite algebra in the one-state complete form-factor observation.
The analytic norm inequality, tower asymptotic and BGS are not formalized. -/
namespace Bgs.SinglePortFullFormFactor

/-- Rerouting the row/column pair in the equal-modulus phase contraction. -/
theorem covarianceContraction (direct crossed coincident : Rat) :
  (direct + crossed - coincident) - direct = crossed - coincident := by grind

/-- Centering a rank-one pair of spectral labels preserves every cross term. -/
theorem centeredBilinear (h x y : Rat) :
  (1+x)*h*(1+y) = h + h*x + h*y + x*h*y := by grind

/-- In a two-label subblock, the same-state real symmetric expansion. -/
theorem twoLabelExpansion (a b c x y : Rat) :
  a*(1+x)^2+2*b*(1+x)*(1+y)+c*(1+y)^2 =
  (a+2*b+c)+2*((a+b)*x+(b+c)*y)+(a*x^2+2*b*x*y+c*y^2) := by grind

/-- Uniform eigenangle density cannot remove the position-diagonal bias. -/
theorem adverseDiagonal (physical noise : Rat) :
  physical + noise - noise = physical := by grind

/-- After subtracting the matched and diagonal physical references. -/
theorem terminalAccounting (v d port noise err : Rat)
   (h : port = v+noise+err) : v-d = port-noise-d-err := by grind

/-- Numerical constants after the physical diagonal (4) and matched (8/3). -/
theorem matchedThreshold : (8:Rat)-3*4 = -4 ∧ (8:Rat)+8=16 := by grind

/-- A terminal digit of a zero lacunary word cannot hide an integer carry. -/
theorem zeroDigit (a b : Int) (lo : -8 ≤ a) (hi : a ≤ 8)
    (h : a+17*b=0) : a=0 ∧ b=0 := by omega

def val17 : List Int → Int
  | [] => 0
  | a::l => a + 17 * val17 l

/-- Exact, arbitrary-length dissociation for the one-seed fourth-moment rule. -/
theorem lacunaryExact (l : List Int) (hb : ∀ a ∈ l, -8 ≤ a ∧ a ≤ 8)
    (hz : val17 l = 0) : ∀ a ∈ l, a=0 := by
  induction l with
  | nil => simp
  | cons a t ih =>
    have hb' := hb a (by simp)
    have h := zeroDigit a (val17 t) hb'.1 hb'.2 (by simpa [val17] using hz)
    have ht : ∀ b ∈ t, b=0 := ih (fun b hbt => hb b (by simp [hbt])) h.2
    intro b hb
    simp only [List.mem_cons] at hb
    rcases hb with hab | hbt
    · simpa [hab] using h.1
    · exact ht b hbt

/-- One step of the Abel cumulative-mass decomposition for signed measures. -/
theorem prefixStep (s x f g : Rat) :
  f*s + g*x = g*(s+x) + (f-g)*s := by grind

#print axioms lacunaryExact
#print axioms twoLabelExpansion
end Bgs.SinglePortFullFormFactor
