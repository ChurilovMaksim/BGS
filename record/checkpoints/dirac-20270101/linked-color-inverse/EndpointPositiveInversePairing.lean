import Std
/-! Exact positive inverse-pair averaging rigidity. The list records
both weights of each inverse-permutation pair; a fixed involution
contributes the pair (1,1). No analytic or dynamical hypothesis. -/
namespace Bgs.EndpointPositiveInversePairing

theorem pair_square (q v : Rat) (h : q*v=1) :
    q*(q+v-2)=(q-1)*(q-1) := by grind

theorem sq_nonneg (x : Rat) : 0 ≤ x*x := by
  by_cases hx : 0 ≤ x
  · exact Rat.mul_nonneg hx hx
  · have hn : 0 ≤ -x := by grind
    have hh := Rat.mul_nonneg hn hn
    grind

theorem positive_inverse_pair (q v : Rat) (hq : 0<q) (h : q*v=1) :
    0 ≤ q+v-2 := by
  apply Rat.le_of_mul_le_mul_left (c := q) ?_ hq
  have hh := sq_nonneg (q-1)
  have he := pair_square q v h
  grind

def good (p : Rat×Rat) : Prop := 0<p.1 ∧ p.1*p.2 = 1

def defect (p : Rat×Rat) : Rat := p.1+p.2-2

def sumDefects : List (Rat×Rat) → Rat
  | [] => 0
  | p::ps => defect p + sumDefects ps

theorem sumDefects_nonneg (ps : List (Rat×Rat))
    (h : ∀ p, p ∈ ps → good p) : 0 ≤ sumDefects ps := by
  induction ps with
  | nil => simp [sumDefects]
  | cons p ps ih =>
    have hp := h p (by simp)
    have hps : ∀ q, q ∈ ps → good q := by
      intro q hq; exact h q (by simp [hq])
    exact Rat.add_nonneg (positive_inverse_pair p.1 p.2 hp.1 hp.2) (ih hps)

theorem no_hidden_negative_pair (ps : List (Rat×Rat))
    (h : ∀ p, p ∈ ps → good p) (h0 : sumDefects ps=0) :
    ∀ p, p ∈ ps → p.1=1 ∧ p.2=1 := by
  induction ps with
  | nil => simp
  | cons a ps ih =>
    have ha := h a (by simp)
    have hps : ∀ q, q ∈ ps → good q := by
      intro q hq; exact h q (by simp [hq])
    have hn := sumDefects_nonneg ps hps
    have hna := positive_inverse_pair a.1 a.2 ha.1 ha.2
    have hsum : a.1+a.2-2 + sumDefects ps = 0 := h0
    have az : a.1+a.2-2 = 0 := by grind
    have pz : sumDefects ps = 0 := by grind
    have he := pair_square a.1 a.2 ha.2
    have hx : a.1 = 1 := by grind
    have hy : a.2 = 1 := by grind
    intro p hp
    rcases List.mem_cons.mp hp with heq | hp
    · simpa [heq] using And.intro hx hy
    · exact ih hps pz p hp

end Bgs.EndpointPositiveInversePairing
#print axioms Bgs.EndpointPositiveInversePairing.pair_square
#print axioms Bgs.EndpointPositiveInversePairing.sq_nonneg
#print axioms Bgs.EndpointPositiveInversePairing.positive_inverse_pair
#print axioms Bgs.EndpointPositiveInversePairing.sumDefects_nonneg
#print axioms Bgs.EndpointPositiveInversePairing.no_hidden_negative_pair
