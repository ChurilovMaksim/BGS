import Std

/-! Integer-cleared finite cohomology and periodic telescoping identities.
The analytic Gibbs pressure block-cost input is not formalized here. -/

namespace Bgs.PositiveCohomologyShadowFinite

def triangular : List Int → Int
 | [] => 0
 | x :: xs => Int.ofNat xs.length*x + triangular xs

/-- Adding the next vertex lifts every previous triangular coefficient
by one; the new last vertex has coefficient zero. -/
theorem triangular_append (xs : List Int) (y : Int) :
    triangular (xs ++ [y]) = triangular xs + xs.sum := by
  induction xs with
  | nil => simp [triangular]
  | cons x tail ih =>
    simp only [List.cons_append, triangular, List.length_append, List.length_cons,
      List.length_nil, ih, List.sum_cons]
    grind

/-- Integer-cleared cohomology identity: t*x + t*g(Ax) - t*g(x)
equals the consecutive t-vertex sum. Here t=1+xs.length. -/
theorem average_coboundary (x y : Int) (xs : List Int) :
    Int.ofNat (xs.length+1)*x + triangular (xs ++ [y]) -
       triangular (x::xs) = x+xs.sum := by
  rw [triangular_append]
  simp only [triangular]
  grind

def telescope (x : Int) : List Int → Int
 | [] => 0
 | y :: ys => (y-x)+telescope y ys

def endpoint (x : Int) : List Int → Int
 | [] => x
 | y :: ys => endpoint y ys

theorem telescope_endpoint (x : Int) (xs : List Int) :
    telescope x xs = endpoint x xs - x := by
  induction xs generalizing x with
  | nil => simp [endpoint,telescope]
  | cons y ys ih =>
    simp only [telescope,endpoint,ih]
    omega

/-- For a closed periodic orbit every coboundary sum is exactly zero. -/
theorem periodic_coboundary_zero (x : Int) (xs : List Int)
    (h : endpoint x xs=x) : telescope x xs=0 := by
  simp [telescope_endpoint,h]

end Bgs.PositiveCohomologyShadowFinite

#print axioms Bgs.PositiveCohomologyShadowFinite.triangular_append
#print axioms Bgs.PositiveCohomologyShadowFinite.average_coboundary
#print axioms Bgs.PositiveCohomologyShadowFinite.telescope_endpoint
#print axioms Bgs.PositiveCohomologyShadowFinite.periodic_coboundary_zero
