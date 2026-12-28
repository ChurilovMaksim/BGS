import Std
/-! Scoped finite affine iteration, half-date coverage and affinity arithmetic
kernels. The actual Gibbs packing, Fourier anchors and asymptotic W6 amplitude
bounds are proved separately in the accompanying mathematics. -/
namespace Bgs.AffineSymmetricHalfOrbitFinite

def iterate {X : Type} (f : X → X) (n : Nat) (x : X) : X :=
  Nat.rec x (fun _ z => f z) n

/-- A reversing normalizer transports an entire integer-time iterate,
not just the one-step relation. -/
theorem reverseIterate {X : Type} (forward backward B : X → X)
    (hrev : ∀ x, backward (B x)=B (forward x)) (n : Nat) (x : X) :
    iterate backward n (B x)=B (iterate forward n x) := by
  induction n with
  | zero => rfl
  | succ k ih =>
    change backward (iterate backward k (B x))=B (forward (iterate forward k x))
    rw [ih,hrev]

/-- Linear iteration preserves the affine sum. -/
theorem additiveIterate {X : Type} (f : X → X) (add : X → X → X)
    (ha : ∀ x y, f (add x y)=add (f x) (f y)) (n : Nat) (x v : X) :
    iterate f n (add x v)=add (iterate f n x) (iterate f n v) := by
  induction n with
  | zero => rfl
  | succ k ih =>
    change f (iterate f k (add x v)) =
      add (f (iterate f k x)) (f (iterate f k v))
    rw [ih,ha]

/-- An affine self-reversal relates every backward date to the corresponding
forward date plus the evolved exact translation. -/
theorem affineSelfReversal {X : Type} (forward backward B : X → X)
    (add : X → X → X)
    (hrev : ∀ x, backward (B x)=B (forward x))
    (ha : ∀ x y, backward (add x y)=add (backward x) (backward y))
    (n : Nat) (x v : X) (hf : x=add (B x) v) :
    iterate backward n x=add (B (iterate forward n x)) (iterate backward n v) := by
  calc
    iterate backward n x=iterate backward n (add (B x) v) := congrArg (iterate backward n) hf
    _ =add (iterate backward n (B x)) (iterate backward n v) := additiveIterate backward add ha n (B x) v
    _ =add (B (iterate forward n x)) (iterate backward n v) := by rw [reverseIterate forward backward B hrev]

/-- Forward and backward half intervals have 2h−1 distinct dates,
with at most two missing dates at odd or even full period. -/
theorem reversalEndpointBudget (m h : Nat) (hh : 1≤h)
    (hm : m=2*h ∨ m=2*h+1) : m-(2*h-1)≤2 ∧ m-(2*h-1)+1≤3 := by omega

/-- Two consecutive floor-half intervals miss at most one date. -/
theorem consecutiveEndpointBudget (m h : Nat)
    (hm : m=2*h ∨ m=2*h+1) : m-2*h≤1 := by omega

/-- The sum of the two event-affinity budgets pays the two opposite tails,
with total half weights bounded. Squared units encode the two Cauchy steps. -/
theorem affinitySplitBudget (s t a b W E : Nat)
    (ha : a≤E) (hb : b≤E) (hs : s≤a*W) (ht : t≤b*W) :
    s+t≤2*(E*W) := by
  have h1 := Nat.le_trans hs (Nat.mul_le_mul_right W ha)
  have h2 := Nat.le_trans ht (Nat.mul_le_mul_right W hb)
  omega

/-- Once a fixed representative union has at most M rootings per member,
its absolute weight budget grows by no more than that polynomial factor. -/
theorem rootSaturationBudget (count mass M E : Nat)
    (hc : count≤M) (hm : mass≤E) : count*mass≤M*E := Nat.mul_le_mul hc hm

end Bgs.AffineSymmetricHalfOrbitFinite
#print axioms Bgs.AffineSymmetricHalfOrbitFinite.reverseIterate
#print axioms Bgs.AffineSymmetricHalfOrbitFinite.additiveIterate
#print axioms Bgs.AffineSymmetricHalfOrbitFinite.affineSelfReversal
#print axioms Bgs.AffineSymmetricHalfOrbitFinite.reversalEndpointBudget
#print axioms Bgs.AffineSymmetricHalfOrbitFinite.consecutiveEndpointBudget
#print axioms Bgs.AffineSymmetricHalfOrbitFinite.affinitySplitBudget
#print axioms Bgs.AffineSymmetricHalfOrbitFinite.rootSaturationBudget
