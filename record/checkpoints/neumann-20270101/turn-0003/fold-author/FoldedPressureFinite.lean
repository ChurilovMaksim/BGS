import Std
/-! Exact finite combinatorics/algebra of 2c2d74dc and c0f2c46c.
These do not formalize Anosov pressure, Gibbs distortion or a physical Sine limit. -/
namespace FoldedPressureFinite
universe u

def ending {α : Type u} (take : α → Bool) : List α → List α → List α
 | [], small => small
 | e::xs, small => ending take xs (if take e then e::small else small)

def upper {α : Type u} (F : List α → Int) (take : α → Bool) : List α → List α → Int
 | [], _ => 0
 | e::xs, big =>
    (if take e then F (e::big)-F big else 0)+upper F take xs (e::big)

/-- Pointwise nested-prefix majorant for arbitrary finite monotone-marginal set functions.
The sorted given order may have ties; marginal monotonicity alone suffices. -/
theorem nestedMarginal {α : Type u} (F : List α → Int) (take : α → Bool)
  (mono : ∀ (e : α) (s t : List α), (∀ z ∈ s, z ∈ t) →
    F (e::s)-F s ≤ F (e::t)-F t)
  (xs small big : List α) (h : ∀ z ∈ small, z ∈ big) :
  F (ending take xs small) - F small ≤ upper F take xs big := by
  induction xs generalizing small big with
  | nil => simp [ending, upper]
  | cons e xs ih =>
    cases htake : take e with
    | false =>
      have h' : ∀ z ∈ small, z ∈ e::big := by
        intro z hz
        exact List.mem_cons_of_mem _ (h z hz)
      have hh := ih small (e::big) h'
      simpa [ending, upper, htake] using hh
    | true =>
      have h' : ∀ z ∈ e::small, z ∈ e::big := by
        intro z hz
        rcases List.mem_cons.mp hz with he|hs
        · exact List.mem_cons.mpr (Or.inl he)
        · exact List.mem_cons_of_mem _ (h z hs)
      have hh := ih (e::small) (e::big) h'
      have he := mono e small big h
      simp only [ending, upper, htake, if_true]
      omega

theorem forcedMarginalSign (q theta c : Int) (h : theta ≤ q) (hc : c ≤ 0) :
 q*c ≤ theta*c := by
  exact Int.mul_le_mul_of_nonpos_right h hc

theorem powerScaledThreshold (p base phi weights : Int)
  (hp : 0 ≤ p) (h : weights ≤ phi) : p*weights+p*base ≤ p*phi+p*base := by
  have hh := Int.mul_le_mul_of_nonneg_left h hp
  omega

theorem missingCycleEdgeCannotBeCharged (edges : Nat) (h : 0<edges) :
 edges-1<edges := by omega

theorem exactCyclicBlockCount (q g d : Nat) (hd : d≤g) :
 q*(g-d)+q*d=q*g := by
  rw [← Nat.mul_add]; congr 1; omega

theorem hazardWitnessBudget (p g : Nat) (hp : 2≤p) :
 2*g ≤ p*g := by exact Nat.mul_le_mul_right g hp

theorem sortedLayerMass (p4 p2 p1 thetaLow thetaHigh total : Int) :
 (total-thetaHigh)*(2*p1)+(thetaHigh-thetaLow)*p2+thetaLow*p4 =
 total*(2*p1)+thetaHigh*(p2-2*p1)+thetaLow*(p4-p2) := by grind

theorem twoShoreFreeProbability (h k : Nat) (hh : h ≤ k) :
 h*h ≤ k*k := by exact Nat.mul_le_mul hh hh

theorem disjointBadUnion (badA badB goodA goodB : Nat)
 (ha : badA≤goodA) (hb : badB≤goodB) : badA+badB≤goodA+goodB :=
 Nat.add_le_add ha hb

theorem largeOrderPhysicalGap (theta h0 eps : Int)
 (h : 2*h0*theta - h0 ≥ 9*eps) (he : 0<eps) :
 h0*(4-8*theta+1)+4*eps < h0*(4-6*theta)-4*eps := by
 grind

#print axioms nestedMarginal
#print axioms forcedMarginalSign
#print axioms powerScaledThreshold
#print axioms missingCycleEdgeCannotBeCharged
#print axioms exactCyclicBlockCount
#print axioms hazardWitnessBudget
#print axioms sortedLayerMass
#print axioms twoShoreFreeProbability
#print axioms disjointBadUnion
#print axioms largeOrderPhysicalGap
end FoldedPressureFinite
