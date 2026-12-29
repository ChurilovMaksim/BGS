import Std
namespace BGS.NativeWindingHammingFinite

/-- Cancel the last posterior-success factor after squared Cauchy.
All scaled positive-denominator factors are already cleared. -/
theorem cubicCancel (g a : Nat) (hg : g>0) (h : g^3*g ≤ a*g) : g^3 ≤ a :=
  Nat.le_of_mul_le_mul_right h hg

/-- Proper tracial row-mass cap at its breakpoint via exact integral
cross-products; rowMass, not cardinality of an outcome group, matters. -/
theorem rowCapAtBreak (r cap v m : Nat) (hm : cap ≤ m) (hv : v ≤ r) :
    v-m ≤ r-cap := by omega

/-- Lower half before the cap is saturated. Equivalent to
w*(w*m-m)≤w-1 for 0≤w*m≤1, w≥1, after rescaling. -/
theorem capBelow (excess z den : Nat) (hz : z ≤ den) :
    excess*z ≤ excess*den := Nat.mul_le_mul_left excess hz

/-- Combining the row-cap excess and one-direction error costs two
prior excesses, with no numerical precision or alphabet dependence. -/
theorem correctedOverlapCost (loss error excess floor : Int)
    (h : error+excess ≥ floor) (k : loss ≥ error-excess) :
    loss ≥ floor-2*excess := by omega

/-- Products over all subsets, multiplicities retained. -/
def subsetTerms : List Nat → List Nat
  | [] => [1]
  | x :: xs => subsetTerms xs ++ (subsetTerms xs).map (fun n => x*n)

theorem sumScale (x : Nat) (xs : List Nat) :
    ((xs.map (fun n => x*n)).sum) = x*xs.sum := by
  induction xs with
  | nil => simp
  | cons y ys ih => simp [ih, Nat.mul_add]

/-- Exact elementary-symmetric expansion underlying the subset mgf step. -/
theorem allSubsetMgf (xs : List Nat) :
    (subsetTerms xs).sum = (xs.map (fun x => 1+x)).prod := by
  induction xs with
  | nil => simp [subsetTerms]
  | cons x xs ih => simp [subsetTerms, List.sum_append, sumScale, ih, Nat.add_mul]

/-- If a group of detector outcomes uses the same guess, positivity allows
replacing the group's posterior contribution by its full tracial mass. -/
theorem groupedBudget (masses : List (Nat×Nat))
    (le : ∀p∈masses, p.1≤p.2) :
    (masses.map Prod.fst).sum ≤ (masses.map Prod.snd).sum := by
  induction masses with
  | nil => simp
  | cons p xs ih =>
    have h₁ := le p (by simp)
    have h₂ := ih (fun u hu => le u (by simp [hu]))
    simpa using Nat.add_le_add h₁ h₂

/-- Cube-root benchmark cost: z=x/(x+y), then 1−z³≤3(1−z).
The positive remainder is explicit. -/
theorem cubicDeficitRemainder (x y : Nat) :
    3*y*(x+y)^2 + x^3 = (x+y)^3 + 3*x*y^2 + 2*y^3 := by
  grind

/-- Fourth moment is trapped between twice the directional MAP success
defect and the defect itself, using p² ≥ 2p−1. -/
theorem fourthMomentDirection (d z : Int) :
    d^2-z^2 ≤ 2*d*(d-z) := by
  have h := Int.sq_nonneg (d-z)
  grind

/-- Exact midpoint cancellation for the zeroth temporal gap in the
single-free-pulse cylinder: one long gap, no logarithmic number of surcharges. -/
theorem oneWideGuard (g w s endGuard m : Nat) (hs : 2≤s) (hw : g≤w)
    (h : w+(s-2)*g+endGuard≤m) :
    (s-1)*g+(w-g)+endGuard ≤ m := by
  have hs' : s-1 = (s-2)+1 := by omega
  rw [hs',Nat.add_mul]
  simp
  omega

end BGS.NativeWindingHammingFinite
