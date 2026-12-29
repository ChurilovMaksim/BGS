import Lean
/-! Exact finite ingredients of the collision clock, one-use discriminator, and
two-use fixed witness. No formalization of TRACE1513, spectral calculus,
or quantum-channel norm duality is claimed. -/
namespace Bgs.NativeHeisenbergChargeCollisionFinite

def sm (p : List Rat) := p.foldr (· + ·) 0
def sq (p : List Rat) := sm (p.map (fun x => x*x))

theorem sm_append (p q : List Rat) : sm (p++q)=sm p+sm q := by
 induction p with
 | nil => simp [sm]; grind
 | cons x xs ih => simp only [List.cons_append]; change x+sm (xs++q)=(x+sm xs)+sm q; rw [ih]; grind

theorem sq_append (p q : List Rat) : sq (p++q)=sq p+sq q := by
 simp [sq,List.map_append,sm_append]

/-- Short-time cap times total probability bounds the collision mass. -/
theorem square_cap (p : List Rat) (c : Rat)
 (h : ∀ x∈p, 0≤x ∧ x≤c) : sq p ≤ c*sm p := by
 induction p with
 | nil => simp [sq,sm]
 | cons x xs ih =>
   have hx:=h x (by simp)
   have hs:= ih (fun y hy => h y (by simp [hy]))
   have hp := Rat.mul_nonneg hx.1 (show 0≤c-x by grind)
   change x*x+sq xs≤c*(x+sm xs)
   grind

/-- Admissible charge-support cardinality bound after clearing positive factors. -/
theorem cauchy_pair (x y : Rat) : 2*(x*x+y*y)-(x+y)*(x+y)=(x-y)*(x-y) := by grind

theorem covariance_bias (targetAccept falseAccept dist : Rat)
 (h : targetAccept=1) (hd : 2*(targetAccept-falseAccept)≤dist) :
 2-2*falseAccept ≤ dist := by grind

theorem centered_swap_bias (n p : Rat) (h : n=1-p) :
 (1+n/2)/2-1/2=(1-p)/4 := by grind

theorem all_late_triangle (t c h v : Rat)
 (hh : v/2≤t) (ht : t≤h) (hc : h≤c) : v≤2*c := by grind

theorem expurgation_cost (p n t : Rat) (hp : p≤1) :
 (n-1)*(t*p-1)≤(n-1)*p*(t-1) ∨ n<1 := by
 by_cases hn : 1≤n
 · left
   have h:=Rat.mul_nonneg (show 0≤n-1 by grind) (show 0≤1-p by grind)
   grind
 · right;grind

theorem positive_capacity_loss (eps ok : Rat) (h : 1-ok≤eps) : 1-eps ≤ ok := by grind
end Bgs.NativeHeisenbergChargeCollisionFinite
#print axioms Bgs.NativeHeisenbergChargeCollisionFinite.sm_append
#print axioms Bgs.NativeHeisenbergChargeCollisionFinite.sq_append
#print axioms Bgs.NativeHeisenbergChargeCollisionFinite.square_cap
#print axioms Bgs.NativeHeisenbergChargeCollisionFinite.cauchy_pair
#print axioms Bgs.NativeHeisenbergChargeCollisionFinite.covariance_bias
#print axioms Bgs.NativeHeisenbergChargeCollisionFinite.centered_swap_bias
#print axioms Bgs.NativeHeisenbergChargeCollisionFinite.all_late_triangle
#print axioms Bgs.NativeHeisenbergChargeCollisionFinite.expurgation_cost
#print axioms Bgs.NativeHeisenbergChargeCollisionFinite.positive_capacity_loss
