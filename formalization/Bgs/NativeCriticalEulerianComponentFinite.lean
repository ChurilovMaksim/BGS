import Lean
/-! Finite combinatorial and scaling constituents. The complete graph signed
contraction and microscopic completion approximation are analytic. -/
namespace Bgs.NativeCriticalEulerianComponentFinite

theorem sumAtLeastTwo (l : List Nat) (h : ∀ a ∈ l, 2 ≤ a) : 2*l.length ≤ l.sum := by
  induction l with
  | nil => simp
  | cons a t ih =>
    have ha : 2 ≤ a := h a (by simp)
    have ht : ∀ b ∈ t, 2 ≤ b := by
      intro b hb
      exact h b (by simp [hb])
    have hi := ih ht
    simp only [List.length_cons, List.sum_cons]
    omega

theorem criticalHasDegreeOne (l : List Nat) (_hk : 2 ≤ l.length)
    (hm : l.sum + 2 = 2*l.length) (hpos : ∀ a ∈ l, 1 ≤ a) :
    ∃ a ∈ l, a = 1 := by
  apply Classical.byContradiction
  intro hn
  have h2 : ∀ a ∈ l, 2 ≤ a := by
    intro a ha
    have hp := hpos a ha
    have hne : a ≠ 1 := by
      intro he
      exact hn ⟨a,ha,he⟩
    omega
  have hh := sumAtLeastTwo l h2
  omega

theorem degreeOneNoAdditional (loop others : Nat) (h : loop+others=1) (hl : 1≤loop) :
    loop=1 ∧ others=0 := by omega

theorem criticalScale (k m : Nat) (_h : 2≤k) (hm : m+2=2*k) :
    m/2+1=k := by omega

theorem endpointScale (k m : Nat) (h : 2≤k) (hm : m+2=2*k) :
    (m-2)/2+1=k-1 := by omega

theorem exactTwoEdgeCollapse (x1 x2 f1 f2 y1 y2 : Rat) :
    x1*f1*y1+x2*f2*y2=x1*(f1*y1)+x2*(f2*y2) := by grind

theorem factorialPairingMass (n m : Nat) (hn : m≤n) :
    n-m+m=n := by omega

#print axioms sumAtLeastTwo
#print axioms criticalHasDegreeOne
#print axioms degreeOneNoAdditional
#print axioms criticalScale
#print axioms endpointScale
#print axioms exactTwoEdgeCollapse
#print axioms factorialPairingMass
end Bgs.NativeCriticalEulerianComponentFinite
