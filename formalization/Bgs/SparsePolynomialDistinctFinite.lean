import Std

/-! Discrete arithmetic guards for circular support compression.
The infinite/native toral determinant and analytic Cauchy arguments remain the
independently reviewed mathematical proof, not a claimed Lean formalization. -/
namespace Bgs.SparsePolynomialDistinctFinite

theorem sum_le_mul_bound (xs : List Nat) (g : Nat)
    (h : ∀ x ∈ xs, x ≤ g) : xs.sum ≤ xs.length * g := by
  induction xs with
  | nil => simp
  | cons a xs ih =>
    have ha : a ≤ g := h a (by simp)
    have htail : ∀ x ∈ xs, x ≤ g := by
      intro x hx
      exact h x (by simp [hx])
    have hh := Nat.add_le_add ha (ih htail)
    simpa [List.sum_cons, List.length_cons, Nat.succ_mul, Nat.add_comm] using hh

theorem largest_gap_span (m h g T : Nat)
    (hh : 0 < h) (hg : m ≤ h*g) (hs : T+g=m) :
    h*T ≤ (h-1)*m := by
  have hp : h*T+h*g=h*m := by rw [← Nat.mul_add, hs]
  have h1 : h = (h-1)+1 := by omega
  have hsplit : h*m = (h-1)*m+m := by
    calc
      h*m = ((h-1)+1)*m := congrArg (fun x : Nat => x*m) h1
      _ = (h-1)*m+m := by simp [Nat.add_mul]
  omega

theorem largest_gap_from_list (xs : List Nat) (g T : Nat)
    (hn : 0 < xs.length) (h : ∀ x ∈ xs, x ≤ g)
    (hs : T+g=xs.sum) :
    xs.length*T ≤ (xs.length-1)*xs.sum :=
  largest_gap_span xs.sum xs.length g T hn (sum_le_mul_bound xs g h) hs

theorem pair_gain_margin (H k h : Int) (_hk : k ≥ 0)
    (_hh : h ≥ 1) (hm : h*k < H) : 0 < H-h*k := by omega

#print axioms sum_le_mul_bound
#print axioms largest_gap_span
#print axioms largest_gap_from_list
#print axioms pair_gain_margin
end Bgs.SparsePolynomialDistinctFinite
