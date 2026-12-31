import Std
/-!
Exact local orbit enumeration, rational/integer budget, and order-preserving
joint-variable combinatorics. These are finite components of the analytic
notes rather than formalizations of native asymptotic quantum dynamics.
-/
namespace Bgs.NativePortCountermodelFinite

def mod41neg (b : Nat) := (41-b)%41

def rot41 (z : Nat × Nat) : Nat × Nat := (mod41neg z.2,(41+z.1-z.2)%41)

def all41 : List (Nat×Nat) := (List.range 41).flatMap (fun x =>(List.range 41).map (fun y => (x,y)))

def independence (z : Nat×Nat) : Bool :=
  let r := rot41 z
  (z.1*r.2 + 41*41 - z.2*r.1)%41 != 0

set_option maxHeartbeats 0 in
set_option maxRecDepth 10000 in
theorem exactNativeSizedOrbits :
  (all41.all (fun z => rot41 (rot41 (rot41 z)) == z &&
      (z==(0,0) || ((rot41 z != z) && independence z))))=true := by decide

/-- The projective comparison representation has 560 nonzero local label triples plus the identity. -/
theorem localSectorCount : 1+((41:Nat)^2-1)/3=561 := by decide

/-- 561 exceeds 41^(8/5) by an exact integer comparison. -/
theorem invariantExponent : (561:Nat)^5 > 41^8 := by decide

/-- Polynomial proof of the centered rare marker's unnormalized second moment. -/
theorem rawMarkerMoment (u : Nat) : u*u+u=(u+1)*u := by grind

/-- Complex rank-one tangent data have N−1 outputs per input ray. -/
theorem tangentLowerBudget (n m : Nat) (hn : 2≤n)
    (hr : n*n-1≤m*(n-1)) : n+1≤m := by
  cases n with
  | zero => omega
  | succ k =>
    simp at hr ⊢
    by_cases h : k+1+1≤m
    · exact h
    · have h1 : m≤k+1 := by omega
      have h2 := Nat.mul_le_mul_right k h1
      have hk : 1≤k := by omega
      grind

/-- Positive and negative orientation on order-preserving regression. -/
theorem monotoneDifference (a b f g : Rat) (hab : a≤b) (hf : f≤g) :
   0≤g-f ∧ g-f≤(b+g)-(a+f) := by grind

/-- If two threshold bits agree and the first is separated, a small total
charge forces agreement with the other two slots' joint-sum bit. -/
theorem strictUpperBit (a b s t z w : Rat) (ha : s+w<a) (hb : t≤b)
    (hz : z<w) : s+t<a+b-z := by grind

theorem strictLowerBit (a b s t z w : Rat) (ha : a<s-w) (hb : b<t)
    (hz : -w<z) : a+b-z<s+t := by grind

end Bgs.NativePortCountermodelFinite
