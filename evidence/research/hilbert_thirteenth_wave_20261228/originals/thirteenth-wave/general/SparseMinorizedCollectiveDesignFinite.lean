import Std
/-! Scoped finite loss-budget kernels for sparse minorized mixed designs.
Unitary monitor gaps, operator geometry and Gaussian limiting moment proof
are in the accompanying mathematics, not formalized by these lemmas. -/
namespace Bgs.SparseMinorizedCollectiveDesignFinite

/-- Prefix Cauchy budgets for the three observed hard losses. -/
theorem prefixSquaredLoss (D1 D2 D3 E1 E2 E3 : Nat)
    (h1 : E1≤D1) (h2 : E2≤2*(D1+D2)) (h3 : E3≤3*(D1+D2+D3)) :
    E1+E2+E3≤6*(D1+D2+D3) := by omega

/-- If the hard squared loss is at least gap and paid through six observed
soft squared defects, the positive minorization times gap is at most six
soft loss, in common nonnegative integer units. -/
theorem softGapBudget (gap defects eps loss : Nat)
    (hh : gap≤6*defects) (hs : eps*defects≤loss) :
    eps*gap≤6*loss := by
  calc
    eps*gap≤eps*(6*defects) := Nat.mul_le_mul_left eps hh
    _ =6*(eps*defects) := by ac_rfl
    _ ≤6*loss := Nat.mul_le_mul_left 6 hs

/-- The soft weight ε(2−ε)≥ε on [0,1], written with denominator n. -/
theorem softEta (e n : Nat) (he : e≤n) : e*n≤e*(2*n-e) := by
  have hn : n≤2*n-e := by omega
  exact Nat.mul_le_mul_left e hn

/-- A disjoint triple's three probabilities dominate three times its minimum. -/
theorem tripleBudget (e a b c : Nat) (ha : e≤a) (hb : e≤b) (hc : e≤c) :
    3*e≤a+b+c := by omega

/-- Summing disjoint triple budgets keeps the same bound on total selectors. -/
theorem disjointBudget (m1 m2 a1 a2 : Nat) (h1 : 3*m1≤a1) (h2 : 3*m2≤a2) :
    3*(m1+m2)≤a1+a2 := by omega

/-- Conditional moment error pays for removed and renormalized mass.
This is the cleared-denominator two-term triangle budget. -/
theorem conditionedTailBudget (err removed renorm tail : Nat)
    (h : err≤removed+renorm) (h1 : removed≤tail) (h2 : renorm≤tail) :
    err≤2*tail := by omega

/-- Full dimension trace moment bound from a rank/dimension bound and
operator error is monotone in each nonnegative factor. -/
theorem momentDimensionBudget (d e D E : Nat) (hd : d≤D) (he : e≤E) :
    d*e≤D*E := Nat.mul_le_mul hd he

end Bgs.SparseMinorizedCollectiveDesignFinite
#print axioms Bgs.SparseMinorizedCollectiveDesignFinite.prefixSquaredLoss
#print axioms Bgs.SparseMinorizedCollectiveDesignFinite.softGapBudget
#print axioms Bgs.SparseMinorizedCollectiveDesignFinite.softEta
#print axioms Bgs.SparseMinorizedCollectiveDesignFinite.tripleBudget
#print axioms Bgs.SparseMinorizedCollectiveDesignFinite.disjointBudget
#print axioms Bgs.SparseMinorizedCollectiveDesignFinite.conditionedTailBudget
#print axioms Bgs.SparseMinorizedCollectiveDesignFinite.momentDimensionBudget
