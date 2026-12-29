import Lean

/-! Finite core for TRACE-2072. These rational/natural algebra kernels
check the consecutive-node Vandermonde product is nonzero, the odd cluster
obstruction, the determinant cancellation including the normalization
factor, and the cyclic edge-product cancellation underlying the bridge.
They do not formalize trig rank, the global analytic/differential theorem,
the beta transform, the probabilistic disintegration or a native limit. -/
namespace Bgs.OddSecularInverseCoordinatesFinite

def diffProd (x : Rat) : List Rat → Rat
 | [] => 1
 | y::ys => (y-x)*diffProd x ys

def vandProd : List Rat → Rat
 | [] => 1
 | x::xs => diffProd x xs * vandProd xs

theorem diffProdNonzero (x : Rat) : (xs : List Rat) → x ∉ xs → diffProd x xs ≠ 0
 | [], _ => by change (1:Rat) ≠ 0; decide
 | y::ys, h => by
    have ht : x ∉ ys := by grind
    have hy : y-x ≠ 0 := by grind
    have htail := diffProdNonzero x ys ht
    change (y-x)*diffProd x ys ≠ 0
    grind

theorem vandProdNonzero : (xs : List Rat) → xs.Nodup → vandProd xs ≠ 0
 | [], _ => by decide
 | x::xs, h => by
    have ht := List.nodup_cons.mp h
    have h1 := diffProdNonzero x xs ht.1
    have h2 := vandProdNonzero xs ht.2
    change diffProd x xs * vandProd xs ≠ 0
    grind

/-- A partition of an odd set into clusters cannot have only even sizes. -/
theorem sumEvenClusters (xs : List Nat) (he : ∀ x ∈ xs, x % 2 = 0) :
    xs.sum % 2 = 0 := by
  induction xs with
  | nil => decide
  | cons x xs ih =>
    have hx : x % 2 = 0 := he x (by simp)
    have hxs : ∀ y ∈ xs, y % 2 = 0 := by grind
    have hi := ih hxs
    simp only [List.sum_cons]
    omega

/-- Cramer's determinant cancellation after eliminating the first normalized
amplitude. The signed products can be taken with a consistently chosen
orientation; the real theorem then takes moduli. -/
theorem normalizedJacobian (dA dT mat first tail c jac : Rat)
   (hn : dA ≠ 0) (h1 : dA*first=mat) (h2 : dT=c*mat*tail)
   (h3 : jac*dA=dT) : jac=c*first*tail := by
  grind

/-- Combining the normalized angular Jacobian with softmax gives an
exactly constant differential volume ratio for the logarithmic coordinates. -/
theorem logJacobian (jacLog jacAngle prodA c : Rat) (h : prodA ≠ 0)
   (h1 : jacAngle=c*prodA) (h2 : jacLog*prodA=jacAngle) : jacLog=c := by
  grind

def prod : List Rat → Rat
 | [] => 1
 | x::xs => x*prod xs

def edgeProd (first last : Rat) : List Rat → Rat
 | [] => last*first
 | x::xs => (last*x)*edgeProd first x xs

theorem edgeProduct (xs : List Rat) (first last : Rat) :
    edgeProd first last xs = first*last*(prod xs)*(prod xs) := by
  induction xs generalizing last with
  | nil => simp only [edgeProd,prod]; grind
  | cons x xs ih =>
    simp only [edgeProd,prod]
    rw [ih x]
    grind

/-- The projective density cancellation retains the factor 1/c associated
with the chosen coordinate hyperplane sum, not a Euclidean area factor. -/
theorem bridgeScale (c productB productA productK jac rhs : Rat)
    (ha : productA ≠ 0)
    (h1 : jac*c=productB) (h2 : productK*productA=productB)
    (h3 : rhs*productA=jac) : rhs*c=productK := by
  grind

end Bgs.OddSecularInverseCoordinatesFinite
