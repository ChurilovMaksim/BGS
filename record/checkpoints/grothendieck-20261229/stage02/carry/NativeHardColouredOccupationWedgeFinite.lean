import Lean

/-! Source-specific rational / natural kernels, including the uniform bound on
an arbitrary conditionally branched block tree. The Anosov/FUP/W6 analytical
inputs and the asymptotic triangular bound are not formalized here. -/
namespace Bgs.NativeHardColouredOccupationWedgeFinite

inductive Blocks : Nat → Type where
  | leaf : Blocks 0
  | step {n : Nat} (p : Rat) (miss hit : Blocks n) : Blocks (n+1)

def controlled (p₀ : Rat) {n : Nat} : Blocks n → Prop
  | .leaf => True
  | .step p l r => p₀ ≤ p ∧ p ≤ 1 ∧ controlled p₀ l ∧ controlled p₀ r

def survive (e : Rat) {n : Nat} : Blocks n → Rat
  | .leaf => 1
  | .step p l r => (1-p)*survive e l + (p*e)*survive e r

def iterBound (b : Rat) : Nat → Rat
  | 0 => 1
  | n+1 => b * iterBound b n

/-- Uniform attenuation on any history-dependent split: the hit branch costs
e and has conditional probability at least p₀, with no independence. -/
theorem conditionalBlockTree {n : Nat} (t : Blocks n) (p₀ e : Rat)
    (hp₀ : 0 ≤ p₀) (he₀ : 0 ≤ e) (he₁ : e ≤ 1)
    (hc : controlled p₀ t) :
    0 ≤ survive e t ∧ survive e t ≤ iterBound (1-p₀*(1-e)) n := by
  induction t with
  | leaf => simp [survive, iterBound]; decide
  | @step n p l r il ir =>
    rcases hc with ⟨hl,hu,hcl,hcr⟩
    obtain ⟨m₀, mb⟩ := il hcl
    obtain ⟨h₀, hb⟩ := ir hcr
    have hpos : 0 ≤ p := by grind
    have hmiss : 0 ≤ 1-p := by grind
    have hpe := Rat.mul_nonneg hpos he₀
    have hML := Rat.mul_nonneg hmiss m₀
    have hHR := Rat.mul_nonneg hpe h₀
    have m1 := Rat.mul_le_mul_of_nonneg_left mb hmiss
    have h1 := Rat.mul_le_mul_of_nonneg_left hb hpe
    have hE : 0 ≤ 1-e := by grind
    have pr := Rat.mul_le_mul_of_nonneg_right hl hE
    have coef : (1-p)+(p*e) ≤ (1-p₀*(1-e)) := by grind
    have bp : 0 ≤ iterBound (1-p₀*(1-e)) n := by grind
    have wc := Rat.mul_le_mul_of_nonneg_right coef bp
    simp only [survive, iterBound]
    constructor <;> grind

def goodBit (k outer inner : Nat) (raw : Rat) : Rat :=
  if outer ≤ k then 0 else if k < inner then 1 else raw

theorem goodPositiveRequiresActualVisit {k outer inner : Nat} {raw : Rat}
    (h : 0 < goodBit k outer inner raw) : k < outer := by
  unfold goodBit at h; split at h <;> grind

theorem innerGuaranteesGood {k outer inner : Nat} {raw : Rat}
    (h₁ : inner ≤ outer) (h₂ : k < inner) : goodBit k outer inner raw = 1 := by
  have h : ¬ outer ≤ k := by omega
  simp [goodBit,h,h₂]

theorem colouredQuadraticRemainder (u v w z b : Rat) :
    (u+b*(v-u))*(w+b*(z-w))-u*w =
      b*((v-u)*w+u*(z-w))+b*b*(v-u)*(z-w) := by grind

theorem signedComplement (s x : Rat) : x+(s-x)=s := by grind

theorem inverseSquareBad (b a : Rat) (hb : 0 ≤ b ∧ b ≤ 1) (ha : 0 ≤ a) :
    0 ≤ a*(b*b) ∧ a*(b*b) ≤ a*b := by
  have hh := Rat.mul_nonneg hb.1 hb.1
  have h0 := Rat.mul_nonneg ha hh
  have h1 := Rat.mul_le_mul_of_nonneg_right hb.2 hb.1
  have ht : b*b ≤ b := by grind
  exact ⟨h0,Rat.mul_le_mul_of_nonneg_left ht ha⟩

theorem balanceLoadBound {p l r M : Nat}
    (hM : M ≤ p) (hL : l ≤ M) (hR : r ≤ M) :
    l+r ≤ 2*p ∧ M-min l r ≤ p-min l r := by omega

theorem projectedDeficit {m N p l r W : Nat}
    (hp : min (m-N) (N/2) ≤ p) (hg : min l r+W ≤ min (m-N) (N/2)) :
    W ≤ p-min l r := by omega

theorem strictLogOnsetQuarter : (2*55:Nat)*100 < 75*(160:Nat) := by decide

end Bgs.NativeHardColouredOccupationWedgeFinite
