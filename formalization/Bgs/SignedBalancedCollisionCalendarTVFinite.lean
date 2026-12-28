import Std
/-! Scoped finite coefficient/cyclic excursion kernels for signed calendar TV.
The multivariate matrix operator norms, static eigenbasis and asymptotic
analytic estimates are proved in the source text, not formalized here. -/
namespace Bgs.SignedBalancedCollisionCalendarTVFinite

/-- Coefficientwise comparison by product norms, in common nonnegative units. -/
theorem excursionProduct (b c d B C D : Nat)
    (hb : b≤B) (hc : c≤C) (hd : d≤D) : b*c*d≤B*C*D :=
  Nat.mul_le_mul (Nat.mul_le_mul hb hc) hd

/-- A nonempty center run has exactly one entry and one exit coupling,
with the other h−1 factors internal; h is its number of centered dates. -/
theorem runFactors (h : Nat) (hh : 1≤h) : 1+(h-1)+1=h+1 := by omega

/-- If the start and end are scalar, there is no dimension factor in the
excursion contraction. Algebraic two-factor budgets multiply. -/
theorem scalarExcursionBudget (ab bc scalar boundA boundBC boundS : Nat)
    (ha : ab≤boundA) (hb : bc≤boundBC) (hs : scalar≤boundS) :
    ab*bc*scalar≤boundA*boundBC*boundS :=
  Nat.mul_le_mul (Nat.mul_le_mul ha hb) hs

/-- Categorical mass at one date consists of N−J zero-event units and
J single-type units (each single-type has one unit). -/
theorem categoricalMass (N J : Nat) (h : J≤N) : (N-J)+J=N := by omega

/-- Tiny date-specific polynomial replacement errors telescope additively. -/
theorem localErrorSum (xs : List Nat) (E : Nat) (h : ∀ x∈xs,x≤E) :
    xs.sum≤xs.length*E := by
  induction xs with
  | nil => simp
  | cons a as ih =>
    have ha := h a (by simp)
    have htail : ∀ x∈as,x≤E := by
      intro x hx
      exact h x (by simp [hx])
    have ht:=ih htail
    simp only [List.sum_cons,List.length_cons,Nat.add_mul]
    omega

/-- On isolated binary event dates, the two distinct cyclic incident switches
are counted by the sum of incoming and outgoing event indicators. -/
theorem isolatedSwitch (a b : Nat) (ha : a≤1) (hb : b≤1) (hab : a*b=0) :
    (if a=b then 0 else 1)=a+b := by
  have ha' : a=0 ∨ a=1 := by omega
  have hb' : b=0 ∨ b=1 := by omega
  rcases ha' with ha'|ha' <;> rcases hb' with hb'|hb' <;>
    subst a <;> subst b <;> simp_all

/-- Twice-per-date crossing budget. -/
theorem cyclicSwitchBudget (incoming outgoing events : Nat)
    (hi : incoming=events) (ho : outgoing=events) : incoming+outgoing=2*events := by omega

end Bgs.SignedBalancedCollisionCalendarTVFinite
#print axioms Bgs.SignedBalancedCollisionCalendarTVFinite.excursionProduct
#print axioms Bgs.SignedBalancedCollisionCalendarTVFinite.runFactors
#print axioms Bgs.SignedBalancedCollisionCalendarTVFinite.scalarExcursionBudget
#print axioms Bgs.SignedBalancedCollisionCalendarTVFinite.categoricalMass
#print axioms Bgs.SignedBalancedCollisionCalendarTVFinite.localErrorSum
#print axioms Bgs.SignedBalancedCollisionCalendarTVFinite.isolatedSwitch
#print axioms Bgs.SignedBalancedCollisionCalendarTVFinite.cyclicSwitchBudget
