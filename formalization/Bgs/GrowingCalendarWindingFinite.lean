import Std

/-! Finite natural-number algebra kernels only: divisor-floor term,
complex decoder budget, conditional averaging and exponential-secant
bookkeeping. Native dynamical estimates and analytic Chernoff/entropy
conclusions are not formalized by these statements. -/
namespace Bgs.GrowingCalendarWindingFinite

/-- A single totient-floor summand is bounded by the calendar radius. -/
theorem divisorFloorTerm (phi d L : Nat) (h : phi ≤ d) :
    phi * (L / d) ≤ L := by
  calc
    phi * (L / d) ≤ d * (L / d) := Nat.mul_le_mul_right _ h
    _ = (L / d) * d := Nat.mul_comm _ _
    _ ≤ L := Nat.div_mul_le_self _ _

/-- A sum of one term per divisor costs at most radius times divisor count. -/
theorem divisorFloorSum (xs : List Nat) (L : Nat)
    (h : ∀ x ∈ xs, x ≤ L) : xs.sum ≤ xs.length * L := by
  induction xs with
  | nil => simp
  | cons a as ih =>
    have ha := h a (by simp)
    have ht : ∀ x ∈ as, x ≤ L := by
      intro x hx
      exact h x (by simp [hx])
    have hy := ih ht
    simp only [List.sum_cons, List.length_cons, Nat.add_mul, Nat.one_mul]
    omega

/-- Both sides of a nearby calendar cost only twice the one-sided gcd sum. -/
theorem twoSidedCalendar (left right L d : Nat)
    (hl : left ≤ L*d) (hr : right ≤ L*d) : left+right ≤ 2*(L*d) := by omega

/-- The selected maximum term charges the lost square probability to one
ordered cross-amplitude comparison (cleared integer units). -/
theorem maxCharge (a b : Nat) (h : a ≤ b) : a*a ≤ a*b :=
  Nat.mul_le_mul_left a h

/-- The actual complex decoder residual budget uses only nonmax diagonal
mass and the ordered nonmax off-diagonal charge. -/
theorem complexDecoderBudget (loss cross offdiag total residual : Nat)
    (hl : loss ≤ cross) (ht : total = 2*cross+offdiag)
    (hr : residual ≤ loss+offdiag) : residual ≤ total := by omega

/-- A normalized intensity error and the point-decoder loss combine. -/
theorem intensityDecoderBudget (total tv loss decoded : Nat)
    (htv : tv ≤ 2*total) (hl : 2*loss ≤ total)
    (hd : decoded ≤ tv+2*loss) : decoded ≤ 3*total := by omega

/-- Finite conditional probability factors can be bounded without
independence: the nonnegative weighted sum bound is termwise. -/
theorem weightedMeanBound (weights means : List Nat) (B : Nat)
    (h : ∀ x ∈ means, x ≤ B) :
    (List.zipWith Nat.mul weights means).sum ≤ B * weights.sum := by
  induction weights generalizing means with
  | nil => simp
  | cons w ws ih =>
    cases means with
    | nil => simp
    | cons m ms =>
      have hm := h m (by simp)
      have ht : ∀ x ∈ ms, x ≤ B := by
        intro x hx
        exact h x (by simp [hx])
      have hi := ih ms ht
      have hmw : w*m ≤ B*w := by
        rw [Nat.mul_comm B w]
        exact Nat.mul_le_mul_left w hm
      simp only [List.zipWith, List.sum_cons, Nat.mul_add]
      change w*m + (List.zipWith Nat.mul ws ms).sum ≤ B*w + B*ws.sum
      omega

/-- Indicator exponential factor 1+(u−1)I, for I in {0,1}; u^I
coincides with this expression in natural-number units. -/
theorem indicatorMgf (u i : Nat) (hu : 1 ≤ u) (hi : i ≤ 1) :
    u^i = 1+(u-1)*i := by
  have h : i=0 ∨ i=1 := by omega
  rcases h with h | h <;> subst i <;> simp <;> omega

/-- Sum the secant bounds in cleared nonnegative integer units. -/
theorem secantAggregate (xs : List (Nat × Nat)) (B cap : Nat)
    (h : ∀ x ∈ xs, B*x.1 ≤ B+cap*x.2) :
    B*(xs.map Prod.fst).sum ≤ B*xs.length+cap*(xs.map Prod.snd).sum := by
  induction xs with
  | nil => simp
  | cons a as ih =>
    have ha := h a (by simp)
    have ht : ∀ x ∈ as, B*x.1 ≤ B+cap*x.2 := by
      intro x hx
      exact h x (by simp [hx])
    have hr := ih ht
    simp only [List.map_cons, List.sum_cons, List.length_cons, Nat.mul_add, Nat.mul_one]
    omega

end Bgs.GrowingCalendarWindingFinite
#print axioms Bgs.GrowingCalendarWindingFinite.divisorFloorTerm
#print axioms Bgs.GrowingCalendarWindingFinite.divisorFloorSum
#print axioms Bgs.GrowingCalendarWindingFinite.twoSidedCalendar
#print axioms Bgs.GrowingCalendarWindingFinite.maxCharge
#print axioms Bgs.GrowingCalendarWindingFinite.complexDecoderBudget
#print axioms Bgs.GrowingCalendarWindingFinite.intensityDecoderBudget
#print axioms Bgs.GrowingCalendarWindingFinite.weightedMeanBound
#print axioms Bgs.GrowingCalendarWindingFinite.indicatorMgf
#print axioms Bgs.GrowingCalendarWindingFinite.secantAggregate
