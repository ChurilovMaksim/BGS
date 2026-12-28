/- Kernel-only finite mechanisms of the whole-pin polynomial-calendar result:
state-dependent **forward** branching with a predetermined miss schedule,
and full-force saturation under kernel translations. No generic spectral
estimate is represented here as a formally verified analytic theorem. -/
import Std

namespace Bgs.NativePolynomialForceCalendarFinite

def countRuns {S I : Type} (allowed : I → S → List S) : List I → S → Nat
  | [], _ => 1
  | i::is, s => ((allowed i s).map (fun t => countRuns allowed is t)).sum

def budget {I : Type} (cap : I → Nat) : List I → Nat
  | [] => 1
  | i::is => cap i * budget cap is

theorem sumCapped {S : Type} (l : List S) (f : S → Nat) (B : Nat)
    (bound : ∀ s, f s ≤ B) : (l.map f).sum ≤ l.length*B := by
  induction l with
  | nil => simp
  | cons s l ih =>
    simpa [Nat.add_mul,Nat.add_comm] using Nat.add_le_add (bound s) ih

/-- Works for arbitrary nonlinear/state-dependent rules without any bound
on the number of predecessors. Take S to be the two actual previous
offsets, I to encode the date and admissible misses. -/
theorem directedRuns {S I : Type} (allowed : I → S → List S) (cap : I → Nat)
    (hc : ∀ i s, (allowed i s).length ≤ cap i) (dates : List I) (s : S) :
    countRuns allowed dates s ≤ budget cap dates := by
  induction dates generalizing s with
  | nil => simp [countRuns,budget]
  | cons i is ih =>
    change ((allowed i s).map (countRuns allowed is)).sum ≤ cap i * budget cap is
    exact Nat.le_trans (sumCapped _ _ _ ih) (Nat.mul_le_mul_right _ (hc i s))

/-- Formal statement of the complete fibre (not just one selected lift):
the preimage of the image of A is the union of ALL its kernel translates. -/
theorem fullForceSaturation {S R H : Type} (force : S → R) (shift : S → H → S)
    (constant : ∀ x h, force (shift x h) = force x)
    (complete : ∀ x y, force x = force y → ∃ h, shift x h = y)
    (A : S → Prop) (d : S) :
    (∃ x h, A x ∧ shift x h = d) ↔ ∃ x, A x ∧ force x = force d := by
  constructor
  · rintro ⟨x,h,hx,rfl⟩
    exact ⟨x,hx,(constant x h).symm⟩
  · rintro ⟨x,hx,he⟩
    obtain ⟨h,hh⟩ := complete x d he
    exact ⟨x,h,hx,hh⟩

/-- Exact ordinary neighbour-force addition underlying modular saturation. -/
def force3 (a b c : Int) : Int := 6*b-a-c

theorem force3add (a b c x y z : Int) :
    force3 (a+x) (b+y) (c+z)=force3 a b c+force3 x y z := by
  simp [force3]; omega

/-- The nonuniform chosen tariffs still have a strict gap; all multipliers
are positive, so these integer comparisons bind the displayed rational
parameter selection without floating log evaluations. -/
theorem innerTariff : 32*220*100 < (10000000 : Nat) := by decide

theorem longTariff : (10^12 - 220*10^7)*100 > (40 : Nat)*10^12 := by decide

end Bgs.NativePolynomialForceCalendarFinite
