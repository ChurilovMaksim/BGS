import Std
/-! Narrow certificates for the orthogonal-sum energy and actual checksum readout.
Analytic single-branch gap, native semiclassical assumptions and unmarked trace are not formalized. -/
namespace Bgs.NativeEntropyFreeOrthogonallyRoutedWeightedRawCalendarsFinite

/-- Core of the no-cardinality loss: an arbitrary finite sum of nonnegative rational
energy budgets (cleared denominators) retains the exact same bound. Orthogonality
of the physical endpoints supplies these sums analytically. -/
theorem noBranchCount (den num : Nat) (E : List (Nat×Nat))
    (h : ∀ a ∈ E, den*a.1 ≤ num*a.2) :
    den*(E.map Prod.fst).sum ≤ num*(E.map Prod.snd).sum := by
  induction E with
  | nil => simp
  | cons a es ih =>
    have head := h a (by simp)
    have tail := ih (by intro b hb; exact h b (by simp [hb]))
    simp only [List.map_cons, List.sum_cons, Nat.mul_add]
    omega

/-- A terminal permutation (or injection on eligible starts) separates different
routes without requiring *any* injectivity of their middle targets. -/
theorem bothEnds {α β γ : Type} (f : α → β) (g : α → γ)
    (inj : ∀ {s t : α}, g s=g t → s=t) {s t : α} (hne : s≠t) :
    (s,f s,g s)≠(t,f t,g t) ∧ g s≠g t := by
  constructor
  · intro eq
    exact hne (congrArg Prod.fst eq)
  · exact fun h => hne (inj h)

/-- Exact running state in a cyclic regular representation, with one final readout. -/
def state (K x : Nat) : List Nat → Nat
  | [] => x%K
  | t::ts => state K ((x+t)%K) ts

theorem checksumState (K : Nat) (ws : List Nat) (x : Nat) :
    state K x ws=(x+ws.sum)%K := by
  induction ws generalizing x with
  | nil => simp [state]
  | cons t ts ih => simp [state, ih, Nat.mod_add_mod, Nat.add_assoc]

/-- Abstract ordered, potentially noncommuting transition decomposition, in left-to-right time. -/
theorem concatenateReadout {α σ : Type} (act : σ → α → σ) (u : σ) (xs ys : List α) :
    (xs++ys).foldl act u = ys.foldl act (xs.foldl act u) := List.foldl_append

/-- The final coordinate of one affine checksum is fixed up to the modulus even for
negative integer representatives. -/
theorem checksumLastCoordinate (M s x y : Int) :
    (∃ k : Int, s+x=y+M*k) ↔ (∃ k : Int, x=y-s+M*k) := by
  constructor <;> rintro ⟨k,h⟩ <;> exact ⟨k,by omega⟩

/-- Without output orthogonality the two branches can add into the *same* channel. -/
theorem coherentCollisionGuard : (1+1:Nat)^2 > 1^2+1^2 := by decide

/-- Three independent start or free labels over alphabet five, one prescribed checksum. -/
def checkCount (y : Nat) : Nat :=
  ((List.range 5).map (fun a => ((List.range 5).map (fun b =>
    ((List.range 5).filter (fun c => (a+b+c)%5==y)).length)).sum)).sum

theorem routeChecksumFiberExample :
    (List.range 5).map checkCount=[25,25,25,25,25] := by decide

end Bgs.NativeEntropyFreeOrthogonallyRoutedWeightedRawCalendarsFinite
#print axioms Bgs.NativeEntropyFreeOrthogonallyRoutedWeightedRawCalendarsFinite.noBranchCount
#print axioms Bgs.NativeEntropyFreeOrthogonallyRoutedWeightedRawCalendarsFinite.bothEnds
#print axioms Bgs.NativeEntropyFreeOrthogonallyRoutedWeightedRawCalendarsFinite.checksumState
#print axioms Bgs.NativeEntropyFreeOrthogonallyRoutedWeightedRawCalendarsFinite.concatenateReadout
#print axioms Bgs.NativeEntropyFreeOrthogonallyRoutedWeightedRawCalendarsFinite.checksumLastCoordinate
#print axioms Bgs.NativeEntropyFreeOrthogonallyRoutedWeightedRawCalendarsFinite.coherentCollisionGuard
#print axioms Bgs.NativeEntropyFreeOrthogonallyRoutedWeightedRawCalendarsFinite.routeChecksumFiberExample
