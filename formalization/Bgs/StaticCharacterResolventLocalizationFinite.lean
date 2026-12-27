import Std

/-! Finite algebraic kernels for Jacobi and collision resolvent localization.
Analytic matrix logarithm, Weyl/scattering gap and Cauchy estimates remain
in the mathematical proof. -/
namespace Bgs.StaticCharacterResolventLocalizationFinite

/-- Denominator-cleared real part of scalar unitary resolvent. -/
theorem accretivity_numerator (x y : Int) :
  2*(1-x)-((1-x)*(1-x)+y*y)=1-x*x-y*y := by grind

/-- The determinant identity behind the 2-by-2 scalar Schur reduction,
written without division or invertibility side conditions. -/
theorem schur_cleared (a b c d : Int) :
  a*d-b*c=d*a-c*b := by grind

/-- Multiplicity cancellation for a two-character regular orbit. -/
theorem regular_character_cancellation (q : Int) : q+(-1)*q=0 := by omega

/-- Boolean inclusion-exclusion of two persistent-window events counts the
intersection once, for arbitrary numerical underlying path weight. -/
theorem event_union (a b : Bool) (x : Int) :
    (if a then x else 0)+(if b then x else 0)-(if a && b then x else 0)
      =(if a || b then x else 0) := by cases a <;> cases b <;> simp

/-- Exact normalization of C(w)+wB when the bad and good bits partition a
single transition, without assuming the complementary operator contracts. -/
theorem weighted_bit_partition (v b w : Int) : (v-b)+w*b=v+(w-1)*b := by grind

/-- Character-weighted error can always be bounded using total rank, but
this is not a claim that the rank budget suffices for the pin. -/
def lhs : List (Rat×Rat) → Rat
 | [] => 0
 | a::xs => a.1+lhs xs

def rhs : List (Rat×Rat) → Rat
 | [] => 0
 | a::xs => a.2+rhs xs

theorem rank_error (eps : Rat) (xs : List (Rat×Rat))
    (h : ∀ a∈xs,a.1≤eps*a.2) : lhs xs≤eps*rhs xs := by
  induction xs with
  | nil => simp [lhs,rhs]
  | cons a xs ih =>
    have ha := h a (by simp)
    have ht : ∀ b∈xs,b.1≤eps*b.2 := by
      intro b hb
      exact h b (by simp [hb])
    have hh := ih ht
    simp only [lhs,rhs]
    grind

end Bgs.StaticCharacterResolventLocalizationFinite
#print axioms Bgs.StaticCharacterResolventLocalizationFinite.accretivity_numerator
#print axioms Bgs.StaticCharacterResolventLocalizationFinite.schur_cleared
#print axioms Bgs.StaticCharacterResolventLocalizationFinite.regular_character_cancellation
#print axioms Bgs.StaticCharacterResolventLocalizationFinite.event_union
#print axioms Bgs.StaticCharacterResolventLocalizationFinite.weighted_bit_partition
#print axioms Bgs.StaticCharacterResolventLocalizationFinite.rank_error
