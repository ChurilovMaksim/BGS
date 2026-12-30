import Std
/- Finite arithmetic used by the measured-mass and block-synthesis argument.
   Coherent propagation and analytic estimates are proved in the manuscript. -/
namespace BGS.NativeAllRankMovingOrdinaryWeylDictionaryFinite
def hit (xs : List Bool) : Nat := (xs.filter id).length
theorem hit_le_len (xs : List Bool) : hit xs ≤ xs.length := by
  induction xs with
  | nil => simp [hit]
  | cons a xs ih =>
    cases a <;> simp [hit] at * <;> omega
theorem scalar_or_paid (xs : List Bool) : xs.any id = false ↔ hit xs = 0 := by
  induction xs with
  | nil => simp [hit]
  | cons a xs ih =>
    cases a <;> simp [hit] at *
theorem marginal_budget (p x r : Nat) (hr : 0<r) (h : r*x≤p) :
    x≤p := Nat.le_trans (by simpa using Nat.mul_le_mul_right x hr) h
theorem partial_block_length (h r q : Nat) (h₁ : r<h) :
    q*h ≤ q*h+r ∧ q*h+r < (q+1)*h := by
    constructor
    · omega
    · rw [Nat.add_mul, Nat.one_mul];omega
theorem gram_row_bound (a b e : Int) (h : 0≤e) :
    2*a*b*e ≤ (a*a+b*b)*e := by
    have hh : 0≤(a-b)^2 := Int.sq_nonneg _
    have ht : 2*a*b ≤ a*a+b*b := by grind
    exact Int.mul_le_mul_of_nonneg_right ht h
theorem disjoint_outlier_subtraction (a b c : Nat) (h : a=b+c) :
    a-b=c := by omega
theorem core_to_permutation_loss (core all err : Nat)
    (hh : core≤all+err) (small : 2*err≤core) : core≤2*all := by omega
theorem approximate_charge_triangle (a root err : Nat)
    (h : root≤a+err) (g : 2*err≤root) : root≤2*a := by omega
theorem congruent_alias_difference (x k u n : Int) :
    (x+k+u*n) - (x+u*n) = k := by omega
theorem center_square_identity (x a b : Int) :
    2*((x-a)^2+(x-b)^2)=(2*x-a-b)^2+(a-b)^2 := by grind
theorem covered_points (old extra disjointCount : Nat) (h : extra≤disjointCount) :
    old+extra ≤old+disjointCount := by omega
theorem divide_two_constant (a r : Nat) (h:r≤a) : a ≤ 2*a-r := by omega
end BGS.NativeAllRankMovingOrdinaryWeylDictionaryFinite
