import Lean

/-! Exact finite ingredients of the logarithmic CRT self-register sieve; not a
formalization of the infinite-time analytic W6 estimates or of the BGS law. -/
namespace Bgs.LogarithmicCRTSieve

/-- All signed displacements hΔ are realized by one arithmetic progression
of pairs, without assuming that either spacing divides the clock. -/
theorem signedProgression (q δ h k : Int) :
    (q*δ)*(h+(q+1)*k)+δ*h = ((q+1)*δ)*(h+q*k) := by grind

/-- The buffered source and target really are separated by the original signed lag. -/
theorem exactDisplacement (i j b s α : Int) (hα : α=s-b) (hj : j=i+s) :
    (i+α)+b=j := by omega

/-- Shifting one root-grid witness traverses a complete CRT period. -/
theorem periodIncrement (q δ h k : Int) :
    (q*δ)*(h+(q+1)*(k+1)) - (q*δ)*(h+(q+1)*k)=q*(q+1)*δ := by grind

/-- A nonisolated incidence survives simultaneous conflict thinning when both ends
are marked and their entire conflict neighborhoods are unmarked. -/
def survives {α : Type} (mark : α → Prop) (conf : α → α → Prop) (v : α) : Prop :=
  mark v ∧ ∀ u, conf v u → ¬mark u
theorem pairIsolation {α : Type} (mark : α → Prop) (conf : α → α → Prop) (v w : α)
    (hv:mark v) (hw:mark w) (hc:∀ u, conf v u ∨ conf w u → ¬ mark u) :
    survives mark conf v ∧ survives mark conf w := by
  exact ⟨⟨hv,fun u h => hc u (Or.inl h)⟩,⟨hw,fun u h => hc u (Or.inr h)⟩⟩

/-- These are vertex, not edge, Möbius differences. -/
def mixed {α : Type} : List α → (List α → Int) → List α → Int
| [], F, xs => F xs
| a::as, F, xs => mixed as (fun t => F (a::t) - F t) xs
theorem mixedZero {α : Type} (as : List α) (xs : List α) : mixed as (fun _ => 0) xs=0 := by
  induction as with
  | nil => rfl
  | cons a as ih => simpa [mixed] using ih
theorem isolatedCancels {α : Type} (a : α) (as xs : List α) (F : List α → Int)
    (ha : ∀ t, F (a::t)=F t) : mixed (a::as) F xs=0 := by
  simpa [mixed,ha] using mixedZero as xs

/-- A tested ordinary finite character restricts to a character on the graph of any
(possibly noninjective) homomorphism. It does not become an independent slot. -/
theorem graphTest {A E K : Type} (src : A → A → A) (ext : E → E → E) (mul : K → K → K)
    (f : A → E) (χ : E → K) (hf : ∀ a b, f (src a b)=ext (f a) (f b))
    (hχ : ∀ a b, χ (ext a b)=mul (χ a) (χ b)) (a b : A) :
    χ (f (src a b))=mul (χ (f a)) (χ (f b)) := by rw [hf,hχ]

/-- Short-lag recovery uses both aligned probes at their ORIGINAL relative dates. -/
theorem relayIdentity (u v w : Int) : (w-u) - (w-v) = v-u := by omega

/-- The gain must be paid by a fixed fraction, not all active ports. -/
theorem positiveBudget (ret gain read residual : Int)
    (hg : 2*read+2*residual ≤ ret*gain) (hr : 0≤residual) (hc : 0≤read) :
    residual ≤ ret*gain-read := by omega

#print axioms signedProgression
#print axioms exactDisplacement
#print axioms periodIncrement
#print axioms pairIsolation
#print axioms mixedZero
#print axioms isolatedCancels
#print axioms graphTest
#print axioms relayIdentity
#print axioms positiveBudget
end Bgs.LogarithmicCRTSieve
