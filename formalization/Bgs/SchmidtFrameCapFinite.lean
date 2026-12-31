import Std
/-!
Scalar/list kernels for the Schmidt-cap argument and exact sharpness examples.
No formalization of a Bloch-bundle estimate, matrix spectral theorem, or large-N
universality claim is made. The list bounds apply to diagonal entries after
the stated analytic clipping and partial trace.
-/
namespace Bgs.SchmidtFrameCapFinite

theorem finiteTraceCap (xs : List Rat) (u : Rat) (h : ∀ x ∈ xs, x ≤ u) :
    xs.sum ≤ (xs.length : Rat) * u := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    have hx : x ≤ u := h x (by simp)
    have ht : ∀ z ∈ xs, z ≤ u := by
      intro z hz
      exact h z (by simp [hz])
    have hs := ih ht
    simp only [List.sum_cons, List.length_cons]
    grind

theorem sixPairBound (d e l v : Rat)
    (diag : 4*(1-d) ≤ l+2*v)
    (pair : v ≤ 6*e) : 4*(1-d)-l ≤ 12*e := by grind

theorem noiselessRootRatio (x : Rat) (h : 4 ≤ 12*x) : 1 ≤ 3*x := by grind

theorem exactSharpnessProduct (q k : Nat) :
    (2*q)*((q*k)*k)=2*(q*k)^2 := by grind

def normCount (q k : Nat) (t : Nat) : Nat :=
  ((List.range (q*k)).flatMap (fun i =>
    (List.range (q*k)).filter (fun j => (i+t)%q == j%q))).length

def crossCount (q k : Nat) (s t : Nat) : Nat :=
  ((List.range (q*k)).flatMap (fun i =>
    (List.range (q*k)).filter (fun j =>
       ((i+t)%q == j%q) && ((i+s)%q == j%q) && (i == j)))).length

def checkBlock (q k : Nat) : Bool :=
  (List.range q).all fun t =>
    normCount q k t == q*k*k && (List.range q).all (fun s =>
      crossCount q k s t == if t==0 && s==0 then q*k else 0)

set_option maxHeartbeats 0 in
set_option maxRecDepth 10000 in
theorem finiteBlockGram :
    ((List.range 6).all (fun j => (List.range 5).all (fun i => checkBlock (j+1) (i+1)))) =
    true := by decide

end Bgs.SchmidtFrameCapFinite
