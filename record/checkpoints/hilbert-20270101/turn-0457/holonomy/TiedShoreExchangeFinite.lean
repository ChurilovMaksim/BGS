import Std
/-! Finite algebraic kernels for tied tensor filters and posterior exchange expansion.
Does not formalize the asymptotic native input, functional calculus, or full BGS. -/
namespace Bgs.TiedShoreExchangeFinite

/-- Exact Jensen remainder for a^(3/2), written a=x², x≥0. -/
theorem momentRemainder (x : Rat) :
 2*(x^2-x^3) - x^2*(1-x^2) = x^2*(1-x)^2 := by grind

/-- Combine the true Hermitian variance and the nonprojective sampling noise. -/
theorem effectVarianceSplit (q p m k : Rat) :
 (1-q)*(p-m)+k*(m-p^2)-k*p*(1-p)=(1-q-k)*(p-m) := by grind

/-- Both tails of the normalized one-body law matter near p=0 and p=1. -/
theorem traceFractionLower (p : Rat) (h0 : 0≤p) (h1 : p≤1) :
 (p≤1-p → p≤2*p*(1-p)) ∧ (1-p≤p → 1-p≤2*p*(1-p)) := by
 constructor
 · intro h
   have hz : 0≤1-2*p := by grind
   have hh := Rat.mul_nonneg h0 hz
   grind
 · intro h
   have hz : 0≤2*p-1 := by grind
   have hz' : 0≤1-p := by grind
   have hh := Rat.mul_nonneg hz hz'
   grind

/-- Labels, not signed values, in the nonexchange decoding lemma. -/
def sameUnordered {α : Type} (a b c d : α) : Prop :=
 (a=c ∧ b=d) ∨ (a=d ∧ b=c)

theorem unorderedDecoder {α : Type} (f : α → α) (bit : α → Bool)
 (hc : ∀u v, f u=v → f v=u → bit u=bit v) {a b c d : α}
 (h : sameUnordered a b c d) (ab : f a=b) (cd : f c=d) : bit b=bit d := by
 rcases h with ⟨_,bd⟩ | ⟨ad,bc⟩
 · exact congrArg bit bd
 · have ba : f b=a := by rw [bc,cd,←ad]
   exact (hc b a ba ab).trans (congrArg bit ad)

/-- Add just the reciprocal partners of a rare true subset. Every new partner maps back. -/
def augmented {α : Type} (f : α → α) (P : α → Prop) (x : α) : Prop :=
 P x ∨ ∃ u, P u ∧ f (f u)=u ∧ f u=x

theorem newPartnerBack {α : Type} {f : α → α} {P : α → Prop} {x : α}
 (h : augmented f P x) (hnew : ¬P x) : P (f x) := by
 rcases h with hx | ⟨u,hu,huu,hux⟩
 · exact False.elim (hnew hx)
 · rw [←hux,huu]; exact hu

theorem reciprocalClosed {α : Type} {f : α → α} {P : α → Prop} {u v : α}
 (hf : f u=v) (hg : f v=u) : augmented f P u → augmented f P v := by
 intro h
 rcases h with hu | ⟨z,hz,hzz,hzu⟩
 · right; exact ⟨u,hu,by rw [hf,hg],hf⟩
 · left; have hfv : f u=z := by rw [←hzu,hzz]
   rw [←hf,hfv]; exact hz

/-- A fixed two-channel Dirichlet form; no individual record must carry both errors. -/
theorem twoChannelGap (v s noise target : Rat) (h : target≤v+2*s+noise)
 (hv : 0≤v) : (target-noise)/4≤(v+s)/2 := by grind

/-- Honest rare-only obstruction: a heavy partner set cannot all map into a rare target
if the actual two one-body probabilities are close to their common reference. -/
theorem heavyPartnerCost (source target err : Rat)
 (s0 : 3/4-1/16 ≤ source) (t0 : target≤1/8+1/16) (h : source≤target+err) : 1/2≤err := by grind

/-- The window margin for alpha=1/10 and lambda=1/3 is strictly positive. -/
theorem nativeWindow : (1/10:Rat) + 2*(1/3) < 4/5 := by grind

/-- Finite posterior mismatch from the MAP error: bound each p_j² by max·p_j. -/
theorem posteriorAtom (p cap : Rat) (h0 : 0≤p) (hc : p≤cap) : p*p≤cap*p := by
 have h : 0≤cap-p := by grind
 have hp := Rat.mul_nonneg h0 h
 grind

#print axioms momentRemainder
#print axioms effectVarianceSplit
#print axioms traceFractionLower
#print axioms unorderedDecoder
#print axioms newPartnerBack
#print axioms reciprocalClosed
#print axioms twoChannelGap
#print axioms heavyPartnerCost
#print axioms nativeWindow
#print axioms posteriorAtom
end Bgs.TiedShoreExchangeFinite
