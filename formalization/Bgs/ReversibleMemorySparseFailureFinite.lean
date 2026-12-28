import Lean

/-! Exact finite algebraic kernels for BGS-TRACE-2022: literal failure
coefficients, two-point contour orthogonality and heterogeneous partition
weights. Native row gaps and the analytic operator proof are not
formalized by these statements. -/
namespace Bgs.ReversibleMemorySparseFailureFinite

def ϕ (b : Bool) : Int := if b then 1 else 0

def selector : List Bool → List Bool → Int
  | [], [] => 1
  | [], _::_ => 0
  | _::_, [] => 0
  | b::bs, s::ss => (if s then 1-ϕ b else ϕ b)*selector bs ss

/-- On every individual history, the success/complement polynomial
coefficient is exactly the indicator of its requested failure mask. -/
theorem selectorExact (bs ss : List Bool) :
    selector bs ss = if ss = bs.map (fun b => !b) then 1 else 0 := by
  induction bs generalizing ss with
  | nil => cases ss <;> simp [selector]
  | cons b bs ih =>
    cases ss with
    | nil => simp [selector]
    | cons s ss =>
      cases b <;> cases s <;> simp [selector, ϕ, ih]

/-- The factor 1-lambda/2 is a valid uniform contraction on the
chosen radius rho=lambda/4, with explicit nonnegative slack. -/
theorem contourSlack (a : Rat) :
    (1-a/2)-(1-a+(a/4)*(2-a)) = a*a/4 := by grind

/-- Exact two-point Parseval for each affine contour variable;
orthogonality of all mask monomials follows by iteration. -/
theorem affineParseval (a b r : Rat) :
    (a+r*b)*(a+r*b)+(a-r*b)*(a-r*b) =
       2*(a*a+r*r*b*b) := by grind

theorem finiteTwoPointParseval (xs : List (Rat × Rat)) (r : Rat) :
    (xs.map (fun p => (p.1+r*p.2)*(p.1+r*p.2)+(p.1-r*p.2)*(p.1-r*p.2))).sum =
    2*(xs.map (fun p => p.1*p.1+r*r*p.2*p.2)).sum := by
  induction xs with
  | nil => simp
  | cons p t ih =>
    simp only [List.map_cons, List.sum_cons]
    rw [affineParseval, ih]
    grind

def subsetWeights : List Rat → List Rat
  | [] => [1]
  | r::rs => subsetWeights rs ++ (subsetWeights rs).map (fun a => r*a)

theorem weightedSumScale (a : Rat) (xs : List Rat) :
    (xs.map (fun x => a*x)).sum = a*xs.sum := by
  induction xs with
  | nil => simp
  | cons x t ih => simp only [List.map_cons,List.sum_cons,ih]; grind

/-- All subsets contribute their actual product weights, not a count
times a worst-case coefficient. -/
theorem subsetPartition (rs : List Rat) :
    (subsetWeights rs).sum = (rs.map (fun r => 1+r)).prod := by
  induction rs with
  | nil => simp [subsetWeights] <;> grind
  | cons r rs ih =>
    simp only [subsetWeights,List.sum_append,weightedSumScale,List.map_cons,List.prod_cons,ih]
    grind

theorem weightedSquareScale (a : Rat) (xs : List Rat) :
    ((xs.map (fun x => a*x)).map (fun z => z*z)).sum =
    a*a*(xs.map (fun z => z*z)).sum := by
  induction xs with
  | nil => simp
  | cons x t ih => simp only [List.map_cons,List.sum_cons,ih]; grind

/-- The squared partition function, essential for separate
failure-specific Fourier tests. -/
theorem subsetSquaredPartition (rs : List Rat) :
    ((subsetWeights rs).map (fun r => r*r)).sum =
      (rs.map (fun r => 1+r*r)).prod := by
  induction rs with
  | nil => simp [subsetWeights] <;> grind
  | cons r rs ih =>
    simp only [subsetWeights,List.map_append,List.sum_append,weightedSquareScale,
      List.map_cons,List.prod_cons,ih]
    grind

/-- Cross-multiplied termwise low-cost estimate for both partition
bounds: rho_S >= theta=exp(-R) gives theta^3 <= rho_S^3.
No division by a possibly zero weight is made in this algebraic lemma. -/
theorem lowCostCube (theta r : Rat) (h0 : 0 ≤ theta) (h : theta ≤ r) :
    theta*theta*theta ≤ r*r*r := by
  have hr : 0 ≤ r := by grind
  have h1 := Rat.mul_le_mul_of_nonneg_right h h0
  have h2 := Rat.mul_le_mul_of_nonneg_left h hr
  have hsq : theta*theta ≤ r*r := by grind
  have x := Rat.mul_le_mul_of_nonneg_right hsq h0
  have y := Rat.mul_le_mul_of_nonneg_left h (Rat.mul_nonneg hr hr)
  grind

end Bgs.ReversibleMemorySparseFailureFinite

#print axioms Bgs.ReversibleMemorySparseFailureFinite.selectorExact
#print axioms Bgs.ReversibleMemorySparseFailureFinite.contourSlack
#print axioms Bgs.ReversibleMemorySparseFailureFinite.affineParseval
#print axioms Bgs.ReversibleMemorySparseFailureFinite.finiteTwoPointParseval
#print axioms Bgs.ReversibleMemorySparseFailureFinite.weightedSumScale
#print axioms Bgs.ReversibleMemorySparseFailureFinite.subsetPartition
#print axioms Bgs.ReversibleMemorySparseFailureFinite.weightedSquareScale
#print axioms Bgs.ReversibleMemorySparseFailureFinite.subsetSquaredPartition
#print axioms Bgs.ReversibleMemorySparseFailureFinite.lowCostCube
