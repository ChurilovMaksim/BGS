import Std
/-! Narrow finite arithmetic behind the uniform affinity and exceptional-count
estimates. Not a formalization of native W6, Haar Hölder smoothing, or BGS. -/
namespace Bgs.UniformCompleteDisplacementAffinityEntropyFinite

def q (x y : Int) : Int := 2*x*x-y*y

/-- Actual dual bare matrix (3,-2;-4,3) preserves Q=2x²−y². -/
theorem quadraticInvariant (x y : Int) : q (3*x-2*y) (-4*x+3*y)=q x y := by
  unfold q
  grind

/-- The nonzero annihilator norm lower follows from the quadratic identity
and nonzero integer product after it is established. -/
theorem annihilatorFloor (D m u : Nat) (hu : 1≤u) (h : D*u≤m) : D≤m := by
  calc D = D*1 := by simp
       _ ≤ D*u := Nat.mul_le_mul_left D hu
       _ ≤ m := h

/-- Excising a fixed bad set preserves all but its known size. -/
theorem fiberDeletion (total retained lost budget : Nat)
    (h : total=retained+lost) (hl : lost≤budget) : total≤retained+budget := by omega

/-- A positive threshold and affinity floor multiply to a squared energy
lower bound for a bad cell. -/
theorem weightedBadCell (w wmin excess tau : Nat) (hw : wmin≤w) (he : tau≤excess) :
    (wmin*tau)*(wmin*tau)≤(w*excess)*(w*excess) := by
  have h : wmin*tau≤w*excess := Nat.mul_le_mul hw he
  exact Nat.mul_le_mul h h

/-- Pointwise excess over the origin-uniform hard-grid collar costs only
the smoothed error, not the number of bins. -/
theorem hardExcess (error collar smooth : Nat) (h : error≤collar+smooth) :
    error-collar≤smooth := by omega

/-- A uniform bad-cell lower energy times count bounds accumulated budget. -/
theorem countEnergy (xs : List Nat) (b : Nat) (h : ∀ a∈xs,b≤a) :
    xs.length*b≤xs.sum := by
  induction xs with
  | nil => simp
  | cons a as ih =>
    have ha := h a (by simp)
    have ht : ∀ x∈as,b≤x := by intro x hx; exact h x (by simp [hx])
    have hh := ih ht
    simp only [List.sum_cons,List.length_cons,Nat.add_mul]
    omega

end Bgs.UniformCompleteDisplacementAffinityEntropyFinite
#print axioms Bgs.UniformCompleteDisplacementAffinityEntropyFinite.quadraticInvariant
#print axioms Bgs.UniformCompleteDisplacementAffinityEntropyFinite.annihilatorFloor
#print axioms Bgs.UniformCompleteDisplacementAffinityEntropyFinite.fiberDeletion
#print axioms Bgs.UniformCompleteDisplacementAffinityEntropyFinite.weightedBadCell
#print axioms Bgs.UniformCompleteDisplacementAffinityEntropyFinite.hardExcess
#print axioms Bgs.UniformCompleteDisplacementAffinityEntropyFinite.countEnergy
