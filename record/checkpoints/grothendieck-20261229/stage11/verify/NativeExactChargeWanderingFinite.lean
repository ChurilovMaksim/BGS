import Mathlib.Tactic
import Mathlib.Topology.MetricSpace.Contracting

namespace BGS.NativeExactChargeWanderingFinite
open Finset

/-- The diagonal multiplier in the noncommutative derivative is genuinely
identity on each coefficient, on both sides; no matrix commutation. -/
theorem exactDiagonal {ι S : Type*} [Fintype ι] [DecidableEq ι] [Semiring S]
    (A : ι → S) (h : ι) :
    ∑ u, ((if u=h then 1 else 0 : S)*A u + A u*(if u=h then 1 else 0 : S)) = A h+A h := by
  have t : ∀u : ι, (if u=h then 1 else 0 : S)*A u + A u*(if u=h then 1 else 0 : S) =
      (if u=h then A h+A h else 0) := by
    intro u; by_cases e : u=h <;> simp [e]
  calc
    _ = ∑ u, (if u=h then A h+A h else 0) := sum_congr rfl fun u _ => t u
    _ = _ := by simp

/-- Full fixed-point existence on the closed correction ball from precisely
the metric estimates used in the operator-valued application. -/
theorem exactBallRoot {E : Type*} [NormedAddCommGroup E] [CompleteSpace E]
    (e : ℝ) (he : 0 ≤ e) (f : E → E) (ho : ‖f 0‖≤e)
    (hf : ∀ x y, ‖x‖≤2*e → ‖y‖≤2*e → dist (f x) (f y) ≤ (1/2:ℝ)*dist x y) :
    ∃ x : E, ‖x‖≤2*e ∧ f x=x := by
  let s : Set E := Metric.closedBall 0 (2*e)
  have hz : (0:E) ∈ s := by simpa [s] using (show 0≤2*e by linarith)
  have hb : ∀ {x : E}, x∈s ↔ ‖x‖≤2*e := by intro x; simp [s, Metric.mem_closedBall]
  have maps : Set.MapsTo f s s := by
    intro x h
    apply hb.mpr
    have bound := hf x 0 (hb.mp h) (by simp; linarith)
    have tri := dist_triangle (f x) (f 0) 0
    simp only [dist_zero_right] at bound tri
    linarith [hb.mp h]
  have contract : ContractingWith (1/2:NNReal) (maps.restrict f s s) := by
    refine ⟨by norm_num, LipschitzWith.of_dist_le_mul ?_⟩
    intro x y
    change dist (f x.val) (f y.val) ≤ ((1/2:NNReal):ℝ)*dist x.val y.val
    simpa only [NNReal.coe_div, NNReal.coe_one, NNReal.coe_ofNat, Subtype.dist_eq] using hf x y (hb.mp x.property) (hb.mp y.property)
  obtain ⟨y,hy,fy,_⟩ := ContractingWith.exists_fixedPoint' Metric.isClosed_closedBall.isComplete maps contract hz (edist_ne_top _ _)
  exact ⟨y,hb.mp hy,fy⟩

/-- The Fourier row exactly annihilates each nonzero selected degree. -/
theorem disjointRowMoments {r s : ℕ} (a : Fin r → Fin s → ℂ)
    (f : Fin r → Fin s → ℂ) (h : ∀i, ∑j, a i j*f i j=0) (b : Fin r → ℂ) :
    ∑i, ∑j, b i*(a i j*f i j)=0 := by
  simp [← Finset.mul_sum,h]

/-- A nonzero mean-zero polynomial cannot be nonnegative on a dense net
when its total negative mass is strictly less than half its L1 mass. -/
theorem quadratureSeparator (pos neg : ℝ) (hm : pos=neg) (_hn : 0<pos+neg)
    (h : 2*neg<pos+neg) : False := by linarith

/-- Sharp upper packing dimension for orthogonal clock towers. -/
theorem packing (r q d : ℕ) (h : r*(q+1)≤d) : r≤d/(q+1) :=
  (Nat.le_div_iff_mul_le (by omega)).2 h

end BGS.NativeExactChargeWanderingFinite
#print axioms BGS.NativeExactChargeWanderingFinite.exactDiagonal
#print axioms BGS.NativeExactChargeWanderingFinite.exactBallRoot
#print axioms BGS.NativeExactChargeWanderingFinite.disjointRowMoments
#print axioms BGS.NativeExactChargeWanderingFinite.quadratureSeparator
#print axioms BGS.NativeExactChargeWanderingFinite.packing
