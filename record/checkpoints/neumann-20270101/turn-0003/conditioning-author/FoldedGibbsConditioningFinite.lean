import Std
/-! Genuine finite combinatorial gates for 01d10db1. Neither a formal thermodynamic limit nor cold Sine. -/
namespace FoldedGibbsConditioningFinite

def diff (a b : Bool) : Nat := if a=b then 0 else 1

/-- Proper vertex cuts of the actual half-turn matched square. -/
theorem squareCut (x y z w : Bool) (h : ¬ (x=y ∧ y=z ∧ z=w)) :
  2 ≤ diff x z + diff x w + diff y z + diff y w := by
 revert h
 cases x <;> cases y <;> cases z <;> cases w <;> decide

theorem finiteGraphMarginPersists (f e step full gamma eps : Int)
 (h : f+gamma ≤ e+full) (h1 : step≤eps) (h2 : 3*eps+1≤gamma) (h3 : 0≤eps) :
 f+step+1 ≤ (e+full)-eps := by omega

theorem trueWeightedMixedPenalty (empty full mixed gain : Int)
 (hne : 0≤mixed) (hg : 0≤gain) :
 empty+full-gain*mixed ≤ empty+full := by
 have hp := Int.mul_nonneg hg hne
 omega

theorem wholeDateFrequency (f mix d E : Int) (h : E≤d*(f+mix))
 (h2 : d*f≤E) : 0≤E-d*f ∧ E-d*f≤d*mix := by grind

theorem antisymmetricDiagonal {h : Int → Int} (x : Int) : h x - h x = 0 := by omega

theorem meanMixture (raw free joint mass FreeN JointN : Int)
 (hf : raw=free*FreeN+joint*JointN) (ht : mass=FreeN+JointN) :
 raw = free*mass + (joint-free)*JointN := by grind

theorem negligibleShorts (x : Nat) (l : List Nat) (fn : Nat→Nat)
 (h : ∀ t ∈ l, t ≤ fn t+x) : l.sum ≤ (l.map fn).sum + l.length*x := by
 induction l with
 | nil => simp
 | cons a t ih =>
   have ha := h a (by simp)
   have ht := ih (fun n hn => h n (by simp [hn]))
   simp only [List.sum_cons, List.map_cons, List.length_cons, Nat.succ_mul]
   omega

theorem extraDemandRate (p k theta d : Int) :
 2*(k-theta-d)*p-(2*(k-theta)*p)= -(2*p*d) := by grind

theorem exactAllowedCosets (n b m : Nat) (h : m = n*b) : m = b*n := by
 simpa [Nat.mul_comm] using h

theorem positiveRateGap (p err : Int) (h : 12*err<p) : 2*p-24*err>0 := by omega

#print axioms squareCut
#print axioms finiteGraphMarginPersists
#print axioms trueWeightedMixedPenalty
#print axioms wholeDateFrequency
#print axioms antisymmetricDiagonal
#print axioms meanMixture
#print axioms negligibleShorts
#print axioms extraDemandRate
#print axioms exactAllowedCosets
#print axioms positiveRateGap
end FoldedGibbsConditioningFinite
