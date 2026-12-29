import Lean

/-! Exact finite ingredients only: normalization and idempotence of orbit
averaging, zero and unit eigenspaces, cancellation of half-turn pairs and
the intersection length in the double-overlap regime. No functional CLT. -/
namespace Bgs.NativeCyclicBrownianProjectionFinite

def total : List Rat → Rat
  | [] => 0
  | a::xs => a + total xs

theorem total_append (xs ys : List Rat) : total (xs++ys)=total xs+total ys := by
  induction xs with
  | nil => simp [total] <;> grind
  | cons a xs ih => simp [total,ih]; grind

theorem cyclic_cut (xs ys : List Rat) : total (xs++ys)=total (ys++xs) := by
  rw [total_append,total_append]; grind

theorem mean_of_rotations (base : List Rat) (ys : List (List Rat))
    (h : ∀ row ∈ ys, ∃ l r, base=l++r ∧ row=r++l) :
    total (ys.map total) = ((ys.length : Nat) : Rat)*total base := by
  induction ys with
  | nil => simp [total] <;> grind
  | cons y ys ih =>
    obtain ⟨l,r,hbase,hy⟩ := h y (by simp)
    have hrow : total y = total base := by rw [hy,hbase,cyclic_cut]
    have hrest := ih (fun row hm => h row (by simp [hm]))
    simp only [List.map_cons,total,List.length_cons]
    rw [hrow,hrest]
    push_cast
    grind

theorem negate_total (xs : List Rat) : total (xs.map (fun x => -x)) = -(total xs) := by
  induction xs with
  | nil => simp [total] <;> grind
  | cons a xs ih => simp [total,ih]; grind

theorem half_turn_null (xs : List Rat) :
    total (xs ++ xs.map (fun x => -x)) = 0 := by
  rw [total_append,negate_total]; grind

theorem idempotent_eigenvalue (v t : Rat) (hv : v ≠ 0) (h : t*(t*v)=t*v) :
    t=0 ∨ t=1 := by grind

theorem circular_plateau (s t : Int) (m : Int) (ha : m-s ≤ t)
    (hb : t ≤ s) : max (s-t) 0 + max (s+t-m) 0 = 2*s-m := by omega

end Bgs.NativeCyclicBrownianProjectionFinite
#print axioms Bgs.NativeCyclicBrownianProjectionFinite.mean_of_rotations
#print axioms Bgs.NativeCyclicBrownianProjectionFinite.half_turn_null
#print axioms Bgs.NativeCyclicBrownianProjectionFinite.idempotent_eigenvalue
#print axioms Bgs.NativeCyclicBrownianProjectionFinite.circular_plateau
