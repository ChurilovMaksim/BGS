import Std
/-! Scoped finite multiplicity/separation and entropy-budget kernels.
The literal periodic Gibbs tails and geometry are analytic inputs, not
formalized in these arithmetic/encoding checks. -/
namespace Bgs.ApproximateAffineHalfSymmetryFinite

/-- A fixed half-cylinder together with its bad/missing-date cell tuple
is injective once full-orbit uniqueness is supplied. -/
theorem combinedInjection {X A B : Type} (halfCode : X → A) (cells : X → B)
    (h : ∀ x y, halfCode x=halfCode y → cells x=cells y → x=y) :
    Function.Injective (fun x => (halfCode x,cells x)) := by
  intro x y heq
  exact h x y (congrArg Prod.fst heq) (congrArg Prod.snd heq)

/-- Within one fixed half-cylinder, cell tuples alone are injective. -/
theorem fiberInjection {X A B : Type} (halfCode : X → A) (cells : X → B)
    (h : ∀ x y, halfCode x=halfCode y → cells x=cells y → x=y)
    (a : A) : Function.Injective (fun x : {x : X // halfCode x=a} => cells x.val) := by
  intro x y heq
  apply Subtype.ext
  exact h x.val y.val (x.property.trans y.property.symm) heq

/-- Approximate symmetry has two endpoint errors and a middle-distance
bound; a common translation cancels, leaving the triangle budget. -/
theorem goodDateTriangle (dist error1 middle error2 eps D threshold : Nat)
    (h : dist≤error1+middle+error2) (h1 : error1≤eps)
    (h2 : error2≤eps) (hm : middle≤D) (ht : D+2*eps<threshold) :
    dist<threshold := by omega

/-- Removing at most b bad dates from q informative separated dates
leaves at least q−b dates. -/
theorem informativeAfterDiscard (q bad good : Nat)
    (h : q≤good+bad) : q-bad≤good := by omega

/-- If the midpoint mismatch exceeds the approximation error by a fixed
margin, the forward statistic still deviates in the required direction. -/
theorem midpointApproximation (am ap s sApprox err gap : Int)
    (hc : am-ap≥8*gap) (hm : 2*s≥am+ap)
    (he : s-sApprox≤err) (hb : err≤gap) : sApprox-ap≥3*gap := by omega

/-- Count a finite bad-set family by the number of terms times its uniform
weight bound (entropy estimate for the terms is analytic/combinatorial). -/
theorem uniformBadSetBudget (xs : List Nat) (B : Nat)
    (h : ∀ x∈xs,x≤B) : xs.sum≤xs.length*B := by
  induction xs with
  | nil => simp
  | cons a as ih =>
    have ha := h a (by simp)
    have ht : ∀ x∈as,x≤B := by intro x hx; exact h x (by simp [hx])
    have hh := ih ht
    simp only [List.sum_cons,List.length_cons,Nat.add_mul]
    omega

/-- Two missing cyclic dates at most, added to k unconstrained labels. -/
theorem missingDateBudget (m h k missing : Nat) (hh : 1≤h)
    (hm : m=2*h ∨ m=2*h+1) (hm' : missing≤m-(2*h-1)) :
    k+missing≤k+2 := by omega

end Bgs.ApproximateAffineHalfSymmetryFinite
#print axioms Bgs.ApproximateAffineHalfSymmetryFinite.combinedInjection
#print axioms Bgs.ApproximateAffineHalfSymmetryFinite.fiberInjection
#print axioms Bgs.ApproximateAffineHalfSymmetryFinite.goodDateTriangle
#print axioms Bgs.ApproximateAffineHalfSymmetryFinite.informativeAfterDiscard
#print axioms Bgs.ApproximateAffineHalfSymmetryFinite.midpointApproximation
#print axioms Bgs.ApproximateAffineHalfSymmetryFinite.uniformBadSetBudget
#print axioms Bgs.ApproximateAffineHalfSymmetryFinite.missingDateBudget
