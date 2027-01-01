import Lean
namespace Bgs.HorizonFinite

def changed (a b : List Nat) : Nat :=
  match a, b with
  | [], [] => 0
  | [], _ => b.length
  | _, [] => a.length
  | x::xs, y::ys => (if x=y then 0 else 1)+changed xs ys

def hist (k : Nat) (xs : List Nat) : Nat :=
  (xs.filter (·==k)).length

theorem hist_append (k : Nat) (xs ys : List Nat) :
    hist k (xs++ys) = hist k xs + hist k ys := by
  simp [hist, List.filter_append, List.length_append]

theorem one_edit_histogram (k t : Nat) (xs : List Nat) :
    hist k (t::xs) - hist k xs ≤ 1 := by
  by_cases h : t=k
  · simp [hist,h]
  · have hb : (t==k)=false := by simp [h]
    simp [hist,hb]

def tripleBudget (step : Nat) (support : List Nat) : Nat :=
  match support with
  | [] => 0
  | _::xs => step+tripleBudget step xs

theorem union_edit_root_budget (step : Nat) (support : List Nat) :
    tripleBudget step support = step*support.length := by
  induction support with
  | nil => simp [tripleBudget]
  | cons a xs ih => simp [tripleBudget,ih,Nat.mul_succ,Nat.add_comm]

/- For a bin of integer endpoints [a,a+δ], histogram-equal paired observations
have bottleneck distance at most δ irrespective of their rank within that bin. -/
theorem one_bin_bottleneck (a δ x y : Nat)
    (hx : a ≤ x ∧ x ≤ a+δ) (hy : a ≤ y ∧ y ≤ a+δ) :
    x-y ≤ δ ∧ y-x ≤ δ := by omega

theorem point_count_repair (raw required : Nat) :
    (raw+(required-raw))-(raw-required)=required := by omega

theorem histogram_rank_count (b c : Nat) :
    b ≤ b+c := by omega

end Bgs.HorizonFinite
