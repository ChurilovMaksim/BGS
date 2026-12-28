import Lean

/-! BGS-TRACE-2016 finite kernel. Formalizes the all-size rank-cube charge,
the cleared Schur dyad reduction and exact polynomial and power identities.
It does not formalize the native character-sum estimates, spectral inertia
readout, or the limiting third factorial statement. -/
namespace Bgs.NativeSparseCausticRankThirdFinite

def discr (k a b t z w : Int) : Int := (k*(t*w-z))^2-4*a*b*k*w

/-- Fixed source: second difference in the target has a unit square factor. -/
theorem targetSecondDifference (k a b t z w h : Int) :
    discr k a b t (z+2*h) w-2*discr k a b t (z+h) w+discr k a b t z w =
      2*k^2*h^2 := by unfold discr; grind

/-- Fixed target: the linear source increment modulo the positive depth
step t has coefficient -4abk; all remaining terms are multiples of t. -/
theorem sourceIncrement (k a b t z w h : Int) :
    discr k a b t z (w+h) - discr k a b t z w =
      -4*a*b*k*h+t*(2*k^2*(t*w-z)*h+k^2*t*h^2) := by unfold discr; grind

/-- At fixed gap the parameter t w-z remains constant. -/
theorem gapIncrement (k a b t z w h : Int) :
    discr k a b t (z+t*h) (w+h) - discr k a b t z w =
      -4*a*b*k*h := by unfold discr; grind

/-- Schur factor, after clearing denominators. -/
theorem schurFactor (A X Y : Nat) (ha : 1 ≤ A) (hx : 1 ≤ X) (hy : 1 ≤ Y) :
    (A+X)*(A+Y) ≤ A*A+3*A*X*Y := by
  have h₁ := Nat.mul_le_mul_left (A*X) hy
  have h₂ := Nat.mul_le_mul_left (A*Y) hx
  have h₃ := Nat.mul_le_mul_right (X*Y) ha
  grind

/-- Abstract charge r² ≤ XY on a rectangular exceptional block. -/
theorem rankCubeCharge (r x y : Nat) (hx : r ≤ x) (hy : r ≤ y) :
    r^3 ≤ (x*y)*r := by
  calc r^3 = (r*r)*r := by grind
       _ ≤ (x*y)*r := Nat.mul_le_mul_right r (Nat.mul_le_mul hx hy)

theorem sumRankCubeCharge (rs : List Nat) (x y : Nat)
    (h : ∀ r ∈ rs, r ≤ x ∧ r ≤ y) :
    (rs.map (fun r => r^3)).sum ≤ (x*y)*rs.sum := by
  induction rs with
  | nil => simp
  | cons a t ih =>
    have ha := h a (by simp)
    have ht : ∀ r ∈ t, r ≤ x ∧ r ≤ y := by
      intro r hr
      exact h r (by simp [hr])
    have hcube := rankCubeCharge a x y ha.1 ha.2
    have htail := ih ht
    simp only [List.map_cons, List.sum_cons, Nat.mul_add]
    omega

theorem higherCorridorExponent (k a : Rat) :
    4*a-2+(k-3)*(a-1/3)=(k+1)*a-(k+3)/3 := by grind

def roots125 : List Nat := (List.range 125).filter (fun x => x*x%125 == 25)

set_option maxRecDepth 8192 in
theorem doubleSquareResidues :
    roots125.length=10 ∧ roots125.all (fun x => x%25==5 || x%25==20)=true := by decide

def perm25 : List Int := (List.range 25).map (fun (w : Nat) => discr 1 1 1 5 3 (Int.ofNat w) % 25)

set_option maxRecDepth 8192 in
theorem uniqueSourceLiftControl : perm25.eraseDups.length=25 := by decide

end Bgs.NativeSparseCausticRankThirdFinite
#print axioms Bgs.NativeSparseCausticRankThirdFinite.targetSecondDifference
#print axioms Bgs.NativeSparseCausticRankThirdFinite.sourceIncrement
#print axioms Bgs.NativeSparseCausticRankThirdFinite.gapIncrement
#print axioms Bgs.NativeSparseCausticRankThirdFinite.schurFactor
#print axioms Bgs.NativeSparseCausticRankThirdFinite.rankCubeCharge
#print axioms Bgs.NativeSparseCausticRankThirdFinite.sumRankCubeCharge
#print axioms Bgs.NativeSparseCausticRankThirdFinite.higherCorridorExponent
#print axioms Bgs.NativeSparseCausticRankThirdFinite.doubleSquareResidues
#print axioms Bgs.NativeSparseCausticRankThirdFinite.uniqueSourceLiftControl
