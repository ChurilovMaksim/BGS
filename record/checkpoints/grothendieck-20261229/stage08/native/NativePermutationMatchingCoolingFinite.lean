import Std
/-! Exact finite kernels for true primitive multiset identity, two-shift
resolvents, partial-pair number, the signed dimension-cap subtraction
and the second Bonferroni bound. Not a formal proof of the W6 asymptotics. -/
namespace Bgs.NativePermutationMatchingCooling

/-- Adding two missing labels to an already matched multiset can restore a
perfect matching if and only if the two missing labels agree. -/
theorem missing_label {α : Type} [DecidableEq α] (x y : α) (xs ys : List α)
    (h : xs.Perm ys) : (x::xs).Perm (y::ys) ↔ x=y := by
  constructor
  · intro H
    by_cases hxy : x=y
    · exact hxy
    · have a := H.count_eq x
      have b := h.count_eq x
      simp [Ne.symm hxy] at a
      omega
  · intro hxy; subst y; exact h.cons x

/-- Order divisibility on two toral powers implies the gcd fibre restriction. -/
theorem true_common_duration (m k d : Nat) (hm : d∣m) (hk : d∣k) :
    d∣Nat.gcd m k := Nat.dvd_gcd hm hk

/-- The nonzero offset below the full clock cannot have a gcd bigger than m/2. -/
theorem proper_gcd_at_most_half (m k : Nat) (kh : 0<k) (lk : k<m) :
    2*Nat.gcd m k≤m := by
  let d := Nat.gcd m k
  have dk : d≤k := Nat.le_of_dvd kh (Nat.gcd_dvd_right m k)
  have dh : d<m := Nat.lt_of_le_of_lt dk lk
  obtain ⟨j,hj⟩ := Nat.gcd_dvd_left m k
  change 2*d≤m
  have jj : 2≤j := by
    by_cases jz : j=0
    · simp [jz] at hj; omega
    · by_cases jo : j=1
      · simp [jo] at hj; change m=d at hj; omega
      · omega
  have := Nat.mul_le_mul_left d jj
  rw [Nat.mul_comm 2 d]
  exact Nat.le_trans this (Nat.le_of_eq hj.symm)

def fact : Nat → Nat
 | 0 => 1
 | n+1 => (n+1)*fact n

/-- Two independent missing-index choices and a bijection of the remainder. -/
theorem partial_ways (n : Nat) : (n+1)^2*fact n=(n+1)*fact (n+1) := by
  simp only [fact,Nat.pow_succ,Nat.pow_zero,Nat.one_mul]; ac_rfl

/-- Positive exact hard subtotal minus the nonnegative full moment. -/
theorem signed_cap (total hard unmatched cap : Int)
    (a : total=hard+unmatched) (b : 0≤total) (c : total≤cap) :
    -hard≤unmatched ∧ unmatched≤cap-hard := by omega

theorem finite_negative (total hard unmatched cap : Int) (a : total=hard+unmatched)
    (b:total≤cap) (c:cap<hard) : unmatched<0 := by omega

/-- Probability union via the product of missed weights. -/
def miss : List Rat → Rat
| [] => 1
| t::xs => (1-t)*miss xs

def total : List Rat → Rat
| [] => 0
| t::xs => t+total xs

def pairs : List Rat → Rat
| [] => 0
| t::xs => t*total xs+pairs xs

theorem miss_range (xs : List Rat) (h : ∀ t∈xs, 0≤t ∧ t≤1) :
    0≤miss xs ∧ miss xs≤1 := by
  induction xs with
  | nil => decide
  | cons t xs ih =>
    have H := h t (by simp)
    have T := ih (fun q hq => h q (by simp [hq]))
    have Tt : 0 ≤ 1 - t := (Rat.le_iff_sub_nonneg _ _).mp H.2
    have Ut : 1 - t ≤ (1 : Rat) := by grind only
    simp only [miss]
    constructor
    · exact Rat.mul_nonneg Tt T.1
    · have kk := Rat.mul_le_mul_of_nonneg_right Ut T.1
      rw [Rat.one_mul] at kk
      exact Rat.le_trans kk T.2

/-- Both finite Bonferroni inequalities for fractional masks, with every pair
of dates appearing exactly once; no stochastic independence assumption. -/
theorem two_bonferroni (xs : List Rat) (H : ∀ t∈xs, 0≤t ∧ t≤1) :
    0≤total xs-(1-miss xs) ∧ total xs-(1-miss xs)≤pairs xs := by
  induction xs with
  | nil =>
    simp only [total,miss,pairs,Rat.sub_self]
    constructor <;> exact Rat.le_refl
  | cons t xs ih =>
    have h := H t (by simp)
    have h' : ∀ u∈xs, 0≤u ∧ u≤1 := fun u hu => H u (by simp [hu])
    have T := miss_range xs h'
    have G := ih h'
    have h1 : t*miss xs ≤ t := by
      have v := Rat.mul_le_mul_of_nonneg_left T.2 h.1
      rwa [Rat.mul_one] at v
    have hh : 1 - miss xs ≤ total xs := by grind only
    have h2 := Rat.mul_le_mul_of_nonneg_left hh h.1
    simp only [miss,total,pairs]
    constructor <;> grind only

/-- Summing all true one-offset weights, correcting overlaps, and subtracting the
geometric mass yields the exact signed error combination needed in (5). -/
theorem corrected_offset_subtraction (mark z geom diag ov : Rat)
    (q : Rat) (h : 0≤q*z-mark ∧ q*z-mark≤ov) :
    (q*diag-geom)-ov ≤ (mark-geom)-q*(z-diag) ∧
    (mark-geom)-q*(z-diag) ≤ q*diag-geom := by constructor <;> grind only

theorem matched_tv_complement (u hard : Rat) :
   (1-u)-(1-hard)= -(u-hard) := by grind only

#print axioms missing_label
#print axioms true_common_duration
#print axioms proper_gcd_at_most_half
#print axioms partial_ways
#print axioms signed_cap
#print axioms finite_negative
#print axioms miss_range
#print axioms two_bonferroni
#print axioms corrected_offset_subtraction
#print axioms matched_tv_complement
end Bgs.NativePermutationMatchingCooling
