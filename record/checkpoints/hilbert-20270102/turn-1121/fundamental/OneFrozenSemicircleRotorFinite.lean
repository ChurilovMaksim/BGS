import Lean

/-! Exact finite bookkeeping for the one-frozen-rotor comparison. Neither
stochastic Dyson equations nor infinite-volume universality are axiomatized here. -/
namespace Bgs.OneFrozenSemicircleRotorFinite

theorem inverseDriftCleared (u v a b : Rat) (ha : u*a=1) (hb : v*b=1) :
    (a-b)*(u*v)=v-u := by grind

theorem upperExtreme (xj xk yj yk : Rat) (h : yk-xk ≤ yj-xj) :
    xj-xk ≤ yj-yk := by grind

theorem lowerExtreme (xj xk yj yk : Rat) (h : yj-xj ≤ yk-xk) :
    yj-yk ≤ xj-xk := by grind

theorem stopMargin (a err : Rat) (h : err<a) : a+err<2*a := by grind

theorem firstMomentEndpoint (m n a b : Nat) (h : m≤a) (k : n≤b) :
    m+n≤a+b := Nat.add_le_add h k

theorem perturbationNormalization (n c t d : Rat) :
    n*(t*d+c*t)=(n*t)*(d+c) := by grind

theorem exponentialSumComparison (xs : List (Rat × Rat))
    (bounds : ∀ p ∈ xs, p.1 ≤ p.2) :
    (xs.map Prod.fst).sum ≤ (xs.map Prod.snd).sum := by
  induction xs with
  | nil => simp
  | cons u xs ih =>
    have hu := bounds u (by simp)
    have ht := ih (by intro p hp; exact bounds p (by simp [hp]))
    simp only [List.map_cons, List.sum_cons]
    grind

theorem cubeTailProduct (z u : Rat) : (z*u)^3=z^3*u^3 := by grind

theorem saturatedPower (n N : Nat) (h : n≤N) : n^3≤N^3 := by
  have h2 := Nat.mul_le_mul h h
  have h3 := Nat.mul_le_mul h2 h
  simpa [Nat.pow_succ] using h3

theorem badEventSplit (good bad cost : Rat) (h : bad≤cost) :
    good+bad≤good+cost := by grind

theorem convexSplitTail (x m h : Rat) (hx : x ≤ m+h) (hm : 2*m ≤ x) :
    x≤2*h := by grind

theorem strictSubarc (a b phase : Rat) (ha : 0<a) (hb : 0<b) (hs : a+b=phase) :
    0<a ∧ a<phase := by grind

#print axioms inverseDriftCleared
#print axioms upperExtreme
#print axioms lowerExtreme
#print axioms stopMargin
#print axioms firstMomentEndpoint
#print axioms perturbationNormalization
#print axioms exponentialSumComparison
#print axioms cubeTailProduct
#print axioms saturatedPower
#print axioms badEventSplit
#print axioms convexSplitTail
#print axioms strictSubarc
end Bgs.OneFrozenSemicircleRotorFinite
