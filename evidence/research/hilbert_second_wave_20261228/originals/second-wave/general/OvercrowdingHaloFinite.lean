import Std

/-! Finite kernels of the orbital-moment and interpolation-halo estimates.
The continuous DPP identities, divided-difference analytic remainder,
unitary Weingarten integration, asymptotics, and TV convergence are outside
this module's formalization. -/
namespace Bgs.OvercrowdingHaloFinite

/-- All cycle lengths after centering are at least two. -/
theorem cycles_two_bound (ls : List Nat) (h : ∀ l ∈ ls, 2 ≤ l) :
    2*ls.length ≤ ls.sum := by
  induction ls with
  | nil => simp
  | cons a xs ih =>
    have ha := h a (by simp)
    have ht : ∀ l ∈ xs, 2≤l := by
      intro l hl
      exact h l (by simp [hl])
    have hh := ih ht
    simp only [List.length_cons,List.sum_cons]
    omega

/-- Only pairings can reach the leading equal-cycle-number power. -/
theorem equality_all_pairs (ls : List Nat) (h : ∀ l ∈ ls, 2≤l)
    (he : ls.sum=2*ls.length) : ∀ l ∈ ls, l=2 := by
  induction ls with
  | nil => simp
  | cons a xs ih =>
    have ha := h a (by simp)
    have ht : ∀ l ∈ xs, 2≤l := by
      intro l hl
      exact h l (by simp [hl])
    have hb := cycles_two_bound xs ht
    simp only [List.sum_cons,List.length_cons] at he
    have htwo : a=2 := by omega
    have hsum : xs.sum=2*xs.length := by omega
    intro l hl
    have hs : l=a ∨ l∈xs := by simpa using hl
    rcases hs with hl | hl
    · exact hl.trans htwo
    · exact ih ht hsum l hl

/-- For odd total degree the centered cycle bound is strict. -/
theorem odd_no_pairing (ls : List Nat) (h : ∀ l ∈ ls, 2≤l)
    (ho : ls.sum%2=1) : 2*ls.length < ls.sum := by
  have hb := cycles_two_bound ls h
  omega

/-- Clearing a common rational denominator: bounding each distance bounds
the Newton/Lagrange error product. -/
theorem remainder_product (xs : List Nat) (d : Nat)
    (h : ∀ x∈xs, x≤d) : xs.prod≤d^xs.length := by
  induction xs with
  | nil => simp
  | cons a xs ih =>
    have ht : ∀ x∈xs, x≤d := by
      intro x hx
      exact h x (by simp [hx])
    calc
      (a::xs).prod = a*xs.prod := by simp
      _ ≤ d*d^xs.length := Nat.mul_le_mul (h a (by simp)) (ih ht)
      _ = d^(a::xs).length := by simp [Nat.pow_succ,Nat.mul_comm]

/-- If the retained Janossy weight is at least half the factorial weight,
passing to its conditional probability loses at most a factor two.
All quantities are cross-multiplied nonnegative integer weights. -/
theorem halo_conditional_half (factorial jan extra bound : Nat)
    (hj : factorial≤2*jan) (he : extra≤bound*factorial) :
    extra≤2*bound*jan := by
  calc
    extra ≤ bound*factorial := he
    _ ≤ bound*(2*jan) := Nat.mul_le_mul_left bound hj
    _ = 2*bound*jan := by ac_rfl

end Bgs.OvercrowdingHaloFinite
#print axioms Bgs.OvercrowdingHaloFinite.cycles_two_bound
#print axioms Bgs.OvercrowdingHaloFinite.equality_all_pairs
#print axioms Bgs.OvercrowdingHaloFinite.odd_no_pairing
#print axioms Bgs.OvercrowdingHaloFinite.remainder_product
#print axioms Bgs.OvercrowdingHaloFinite.halo_conditional_half

