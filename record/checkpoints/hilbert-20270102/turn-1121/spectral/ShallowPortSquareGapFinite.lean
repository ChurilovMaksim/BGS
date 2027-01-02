import Std
/-! Exact bounded algebra for the shallow resonance census, independent of analytic
circle estimates. This file does not present an axiomatized proof of BGS. -/
namespace BGS.ShallowPortSquareGap

/-- At every closed-labelled atom the broad and shallow turns exactly partition one. -/
theorem oneGapDemand (b s c : Rat) (h : b+s=1) (hc : b≤c) : 1-c≤s := by grind

/-- Sum of the independent positive one-gap charges on disjoint actual gaps. -/
theorem sumGapDemand (xs : List (Rat × Rat)) (h : ∀ q ∈ xs, q.1≤q.2) :
    (xs.map Prod.fst).sum ≤ (xs.map Prod.snd).sum := by
  induction xs with
  | nil => simp
  | cons a xs ih =>
    have ha := h a (by simp)
    have ht : ∀ q ∈ xs, q.1≤q.2 := by
      intro q hq; exact h q (by simp [hq])
    have hx := ih ht
    simp only [List.map_cons, List.sum_cons]
    grind

/-- A single shallow Poisson term takes its own winding from the complete one-turn gap. -/
theorem complementOneTurn (shallow other outer eps : Rat) (h : shallow+other+outer=1)
    (ho : 0≤other) (hh : 1-eps≤shallow) : outer≤eps := by grind

/-- An exceptional good long gap has a complement occupying at least half the threshold length. -/
theorem longGapOutside (len inside outside s : Rat) (h : inside+outside=len)
    (hs : s≤len) (hi : inside≤s/2) : s/2≤outside := by grind

/-- Conserved row mass makes a small positive-weight/distance jointly impossible. -/
theorem goodLabelQuadraticSeparation (e b q : Rat) (h : e*b ≤ b*b+q*q)
    (small : 2*(b*b)≤e*b) : e*b≤2*(q*q) := by grind

/-- Counting a shared bad endpoint on each side never charges it more than twice. -/
theorem badGapUnion (u v both bad : Nat) (hu : u≤bad) (hv : v≤bad) :
    u+v-both≤2*bad := by omega

/-- Sum the four disjoint costs with coefficient one, not an absolute count factor two. -/
theorem unionBudget (tiny edge tail exceptional demand a b c : Rat)
    (h : demand=tiny+edge+tail+exceptional)
    (he : edge≤a) (ht : tail≤b) (hq : exceptional≤c) :
    demand≤tiny+(a+b+c) := by grind

/-- Balanced scale substitution: square root (d/alpha) divided by s
is the same error alpha when d=alpha^3*s^2. -/
theorem balancedScale (alpha s : Rat) :
    (alpha*s)*(alpha*s)*alpha = alpha*alpha*alpha*(s*s) := by grind

/-- Algebra behind the two-distance identity at a collapsing doublet, after clearing denominators. -/
theorem doubletCleared (u v : Rat) :
    u*v*v*(u+v)*(u+v)+v*u*u*(u+v)*(u+v)
    =u*v*(u+v)*(u+v)*(u+v) := by grind

/-- Closing a gap at fixed positive normalized mass produces nonzero two-body quadratic cost. -/
theorem doubletFinitePositive (u v : Nat) (hu : 0<u) (hv : 0<v) :
    0 < u*v ∧ 0 < 2*(u+v)^3 :=
  ⟨Nat.mul_pos hu hv,Nat.mul_pos (by decide) (Nat.pow_pos (by omega))⟩

end BGS.ShallowPortSquareGap
