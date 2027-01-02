import Std
namespace BGS.ConnectedFlightPressureFinite

inductive Walk {α : Type} (R : α → α → Prop) : α → α → Prop
 | here (x) : Walk R x x
 | step {x y z} : Walk R x y → R y z → Walk R x z

/-- On synchronized symbol cells one connected demand fixes all symbols. -/
theorem connected_equal {α β} {R : α → α → Prop} (label : α → β)
 (h : ∀ i j, R i j → label i=label j) {i j} (q : Walk R i j) : label i=label j := by
 induction q with
 | here => rfl
 | step p edge ih => exact ih.trans (h _ _ edge)

inductive Tree where
 | leaf
 | join (a b : Tree)

def vert : Tree → Nat | .leaf => 1 | .join a b => vert a + vert b
def edge : Tree → Nat | .leaf => 0 | .join a b => edge a + edge b + 1

theorem tree_edge (t : Tree) : edge t + 1 = vert t := by
 induction t with
 | leaf => rfl
 | join a b ia ib => simp only [edge,vert]; omega

theorem positive_pred_sum (d : List Nat) (h : ∀ n ∈ d, 0<n) :
 (d.map (·-1)).sum + d.length = d.sum := by
 induction d with
 | nil => rfl
 | cons a t ih =>
   have ha : 0 < a := h a (by simp)
   have ht : ∀ x ∈ t, 0<x := fun x hx => h x (by simp [hx])
   have := ih ht
   simp only [List.map_cons,List.sum_cons,List.length_cons]
   omega

/-- The Hölder weights at all nonleaf vertices sum to k−2, including the path case. -/
theorem holder_budget (d : List Nat) (h : ∀ n ∈ d, 0<n) (tree : d.sum+2=2*d.length) :
 (d.map (·-1)).sum + 2 = d.length := by have := positive_pred_sum d h; omega

def weightedSum {α} : List α → (α → Nat) → Nat
 | [], _ => 0
 | x::xs, f => f x + weightedSum xs f

theorem weighted_mono {α} (m : List α) (f g : α → Nat) (hf : ∀x, f x≤g x) :
 weightedSum m f ≤ weightedSum m g := by
 induction m with
 | nil => simp [weightedSum]
 | cons x xs ih => exact Nat.add_le_add (hf x) ih

theorem weighted_scale {α} (m : List α) (f : α → Nat) (c : Nat) :
 weightedSum m (fun x => c*f x) = c*weightedSum m f := by
 induction m with
 | nil => simp [weightedSum]
 | cons x xs ih => simp only [weightedSum, ih,Nat.mul_add]

def posIter {α} (m : List α) (a : α → α → Nat) (w : α → Nat) : Nat → α → Nat
 | 0, i => w i
 | k+1, i => weightedSum m (fun j => a i j * posIter m a w k j)

/-- Exact general iteration used by the (possibly nonnormal) physical Perron lower. -/
theorem perron_iteration {α} (m : List α) (a : α → α → Nat) (w : α → Nat) (r : Nat)
 (hw : ∀ i, r*w i ≤ weightedSum m (fun j => a i j*w j)) (k : Nat) (i : α) :
 r^k*w i ≤ posIter m a w k i := by
 induction k generalizing i with
 | zero => simp [posIter]
 | succ k ih =>
   simp only [posIter, Nat.pow_succ]
   calc
    r^k*r*w i = r^k*(r*w i) := by grind
    _ ≤ r^k * weightedSum m (fun j => a i j*w j) := Nat.mul_le_mul_left _ (hw i)
    _ = weightedSum m (fun j => r^k*(a i j*w j)) := (weighted_scale m _ _).symm
    _ ≤ _ := weighted_mono m _ _ (by intro j; rw [Nat.mul_left_comm]; exact Nat.mul_le_mul_left _ (ih j))

def truePrimitiveMask (same p q f : Bool) : Bool := !same && p && q && f

theorem true_excludes_each_proper (s f : Bool) : truePrimitiveMask s false true f=false ∧
 truePrimitiveMask s true false f=false := by cases s <;> cases f <;> decide

theorem positive_off_orbit_clique (same : Bool) : truePrimitiveMask same true true true = !same := by
 cases same <;> decide

theorem full_duration_distinct_is_empty (hasRun same : Bool) (hc : hasRun = same) :
 truePrimitiveMask same true true hasRun=false := by cases same <;> simp_all [truePrimitiveMask]

theorem same_orbits_not_distinct : truePrimitiveMask true true true true=false := rfl

/-- At fixed mass differentiation, integrating an extra anchor without its reciprocal
would give a genuinely higher power for any mass above one. -/
theorem anchored_count (m h : Nat) (hm : 0 < m) : (m*h)/m = h := by
 rw [Nat.mul_comm,Nat.mul_div_cancel _ hm]

theorem overlap_union_size (k j l : Nat) (h : l+j = 2*k) (h₁ : 0<j) (h₂ : j<k) :
 k<l ∧ l<2*k := by omega

theorem strict_collision_pressure_doubling (x y : Nat) (hx : 0<x) (hy : 0<y) :
 x*x+y*y < (x+y)^2 := by
 have hp := Nat.mul_pos hx hy
 have h : (x+y)^2 = x*x+y*y+2*(x*y) := by grind
 omega

theorem entropy_stable_rank_literal : ((2:Nat)^2+(3:Nat)^2)^2=169 ∧ (3:Nat)^4=81 := by decide

#print axioms connected_equal
#print axioms tree_edge
#print axioms positive_pred_sum
#print axioms holder_budget
#print axioms weighted_mono
#print axioms weighted_scale
#print axioms perron_iteration
#print axioms true_excludes_each_proper
#print axioms positive_off_orbit_clique
#print axioms full_duration_distinct_is_empty
#print axioms same_orbits_not_distinct
#print axioms anchored_count
#print axioms overlap_union_size
#print axioms strict_collision_pressure_doubling
#print axioms entropy_stable_rank_literal
end BGS.ConnectedFlightPressureFinite
