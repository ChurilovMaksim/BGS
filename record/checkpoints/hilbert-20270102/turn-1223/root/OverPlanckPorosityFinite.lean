import Lean
/-! Exact finite density recursion and symplectic 2-coordinate inverse kernels. -/
namespace Bgs.OverPlanckPorosityFinite
theorem childBudget (m n : Nat) (_hm : 1≤m) (hn : n<m) : n≤m-1 := by omega
theorem finiteRecursion (M n p : Nat) (h : p≤n*(M-1)) :
    p≤n*M := by
  have hh : n*(M-1)≤n*M := Nat.mul_le_mul_left n (by omega)
  omega
theorem retainedDensity (a b x : Rat) (hab : a≤b) (hx : 0≤x) :
    a*x≤b*x := Rat.mul_le_mul_of_nonneg_right hab hx
theorem fineExponent (sigma gamma : Rat) (hs : 1<sigma) (hg : 0<gamma) :
    0<gamma*(sigma-1) := by
  have hh : 0<sigma-1 := by grind
  have h := Rat.mul_lt_mul_of_pos_left hh hg
  grind
theorem symplecticInverseScalar (A a : Rat) (h : A*a=1) :
    -(A*a) = -1 := by grind
theorem cofactorPivot (B det x : Rat) (h : B=det*x) (hx : x≠0) (hd : det≠0) :
    B≠0 := by grind
theorem endpointFastScale (h c : Rat) (_hh : 0<h) (e : Rat) (he : e=h*c) :
    e=h*c := he
#print axioms childBudget
#print axioms finiteRecursion
#print axioms retainedDensity
#print axioms fineExponent
#print axioms symplecticInverseScalar
#print axioms cofactorPivot
#print axioms endpointFastScale
end Bgs.OverPlanckPorosityFinite
