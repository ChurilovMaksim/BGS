import Std

/-! Finite algebraic kernels for linear-density reader amplification and recorded random
control. These declarations are not a formalization of BGS, the analytic shear input,
or continuous quantum probability. -/
namespace Bgs.LinearCutRecordFinite

/-- The noncommuting reader matrices are centered in a Hilbert space; this is the
one-coordinate variance translation identity used after taking expected inner products. -/
theorem centeredShift (a m c : Rat) :
 (a-c)^2 = (a-m)^2 + 2*(a-m)*(m-c) + (m-c)^2 := by grind

/-- Every mixed term in the fluctuation of two independent symmetric signs cancels. -/
theorem independentCentered (a b : Rat) :
 (a+b)^2+(a-b)^2+(-a+b)^2+(-a-b)^2=4*(a^2+b^2) := by grind

/-- Misclassifying an upper-threshold value outside the edge requires an excursion
of at least the edge width (two possible orientations). -/
theorem oppositeAbove (s t y w : Rat) (h1 : t+w<s) (h2 : y<t) : w<s-y := by grind

theorem oppositeBelow (s t y w : Rat) (h1 : s<t-w) (h2 : t≤y) : w<y-s := by grind

/-- Balanced selected sum: the trace Cauchy estimate forces positive rank. -/
theorem balancedRank (x q : Rat) (h1 : 1/8 ≤ x) (h2 : x^2 ≤ 16*q) :
  1/1024 ≤ q := by
  have ha : 0 ≤ x-1/8 := by grind
  have hb : 0 ≤ x+1/8 := by grind
  have hc := Rat.mul_nonneg ha hb
  grind

/-- Product binary readers, possibly with different biases. -/
theorem disagreement (a d : Rat) :
 a*(1-d)+(1-a)*d = a*(1-a)+d*(1-d)+(a-d)^2 := by grind

theorem disagreement_ge_variance (a d : Rat) (d0 : 0≤d) (d1 : d≤1) :
 a*(1-a) ≤ a*(1-d)+(1-a)*d := by
 have hd : 0≤1-d := by grind
 have hp := Rat.mul_nonneg d0 hd
 by_cases h : 0≤a-d
 · have hq := Rat.mul_nonneg h h
   grind
 · have h' : 0≤d-a := by grind
   have hq := Rat.mul_nonneg h' h'
   grind

/-- Expected matched mass contracts on every next step, by conditional expectation;
its abstract scalar recurrence costs one factor per step, not one per transcript. -/
theorem repeatedSurvival (v : Nat → Rat) (q : Rat) (hq : 0≤q)
 (h0 : v 0 ≤ 1) (hs : ∀j, v (j+1) ≤ q*v j) (n : Nat) : v n ≤ q^n := by
 induction n with
 | zero => simpa using h0
 | succ n ih =>
   have h : 0≤q^n-v n := by grind
   have hh := Rat.mul_nonneg hq h
   have hs' := hs n
   rw [Rat.pow_succ]
   grind

/-- Finite counting version of the delayed-guess bound: any one atom squared
is bounded by the whole collision sum, without guessing online. -/
theorem atomSquare (a : Nat) (xs : List Nat) (ha : a ∈ xs) :
 a^2 ≤ (xs.map (fun x => x^2)).sum := by
 induction xs with
 | nil => simp at ha
 | cons q qs ih =>
   simp only [List.mem_cons] at ha
   rcases ha with he | ht
   · subst q; simp
   · have h := ih ht
     simp only [List.map_cons, List.sum_cons]
     omega

/-- Squared coherent sum ≤ twice the incoherent sum; explicit real/imag pair. -/
theorem twoBranchGap (a b c d : Rat) :
 2*(a^2+b^2+c^2+d^2)-((a+c)^2+(b+d)^2)=(a-c)^2+(b-d)^2 := by grind

/-- Positive-order interpolation between the coherent and recorded branches. -/
theorem partialReadout (c d x : Rat) (hh : c≤2*d) (hx : 0≤x) :
 (1-x)*d+x*c ≤ (1+x)*d := by
 have h : 0≤2*d-c := by grind
 have hp := Rat.mul_nonneg hx h
 grind

#print axioms centeredShift
#print axioms independentCentered
#print axioms oppositeAbove
#print axioms oppositeBelow
#print axioms balancedRank
#print axioms disagreement
#print axioms disagreement_ge_variance
#print axioms repeatedSurvival
#print axioms atomSquare
#print axioms twoBranchGap
#print axioms partialReadout
end Bgs.LinearCutRecordFinite
