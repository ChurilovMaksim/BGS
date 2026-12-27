import Std

/-! Narrow static transpose/Poisson arithmetic kernels. The actual native
operator matrix, conditional marginal bounds, analytic eigenvalue perturbation
and Poisson limit are not formalized by these constituent lemmas. -/
namespace Bgs.StaticTransposeWickPoissonFinite

/-- Four endpoint combinations for each unordered pair of copies. -/
theorem collisionTypeCount (q : Nat) (pairs : Nat)
    (h : 2*pairs=q*(q-1)) : 4*pairs=2*(q*(q-1)) := by omega

/-- Two distinct equality edges on separate coordinate variables yield
at least two fewer free count exponents (when n>=1). -/
theorem twoEqualityCount (n s : Nat) (hn : 1≤n) (hs : 2≤s) :
    n^(s-2)≤n^s := by
  have h : s-2+2=s := by omega
  calc
    n^(s-2) ≤ n^(s-2)*n^2 := by
      have hh : 1≤n^2 := Nat.one_le_pow _ _ hn
      simpa using Nat.mul_le_mul_left (n^(s-2)) hh
    _ = n^(s-2+2) := (Nat.pow_add ..).symm
    _ = n^s := by rw [h]

/-- Positive row mass bound: each coordinate ≤D gives squared Euclidean
mass ≤D times the total, in integer units. -/
theorem rareMassSquare (xs : List Nat) (D : Nat)
    (h : ∀ x∈xs, x≤D) : (xs.map (fun x=>x*x)).sum≤D*xs.sum := by
  induction xs with
  | nil => simp
  | cons a as ih =>
    have ha := h a (by simp)
    have hh : a*a≤D*a := Nat.mul_le_mul_right a ha
    have ht : ∀ x∈as, x≤D := by
      intro x hx
      exact h x (by simp [hx])
    have hr := ih ht
    simp only [List.map_cons,List.sum_cons,Nat.mul_add]
    omega

/-- Uniform two-block perturbation budget in multiplicative units. -/
theorem couplingProduct (b c B C : Nat) (hb : b≤B) (hc : c≤C) :
    b*c≤B*C := Nat.mul_le_mul hb hc

/-- At a cyclic edge with binary collision indicators and no adjacent
collisions, the switch indicator is the sum of endpoint indicators. -/
theorem isolatedSwitch (a b : Nat) (ha : a≤1) (hb : b≤1) (hab : a*b=0) :
    (if a=b then 0 else 1)=a+b := by
  have ha' : a=0 ∨ a=1 := by omega
  have hb' : b=0 ∨ b=1 := by omega
  rcases ha' with ha'|ha' <;> rcases hb' with hb'|hb' <;>
    subst a <;> subst b <;> simp_all

/-- In a calendar each isolated collision contributes two incident edges. -/
theorem cyclicEdgeBudget (before after J : Nat)
    (h1 : before=J) (h2 : after=J) : before+after=2*J := by omega

/-- Pointwise overcount by perfect matchings is at most the number of
pairwise overlaps, expressed without division by two. -/
theorem overlapBudget (k : Nat) (hk : 1≤k) : 2*(k-1)≤k*(k-1) := by
  by_cases h : k=1
  · simp [h]
  · have hh : 2≤k := by omega
    exact Nat.mul_le_mul_right _ hh

/-- A fixed rare-event mean increment plus pair corrections. -/
theorem meanErrorBudget (main pairError eigenError eps total : Nat)
    (h : total≤main+pairError+eigenError)
    (h1 : pairError≤eps) (h2 : eigenError≤eps) : total≤main+2*eps := by omega

end Bgs.StaticTransposeWickPoissonFinite
#print axioms Bgs.StaticTransposeWickPoissonFinite.collisionTypeCount
#print axioms Bgs.StaticTransposeWickPoissonFinite.twoEqualityCount
#print axioms Bgs.StaticTransposeWickPoissonFinite.rareMassSquare
#print axioms Bgs.StaticTransposeWickPoissonFinite.couplingProduct
#print axioms Bgs.StaticTransposeWickPoissonFinite.isolatedSwitch
#print axioms Bgs.StaticTransposeWickPoissonFinite.cyclicEdgeBudget
#print axioms Bgs.StaticTransposeWickPoissonFinite.overlapBudget
#print axioms Bgs.StaticTransposeWickPoissonFinite.meanErrorBudget
