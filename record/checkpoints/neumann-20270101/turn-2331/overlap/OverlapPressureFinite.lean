import Std
/-! Explicit finite kernels for f84c9b90 and de86f4db. These are geometric, arithmetic
and predicate implications, not a formalization of Gibbs theory, W6, or a spectral limit. -/
namespace OverlapPressureFinite

theorem suffixSeparation (E : Nat → Prop) (m k : Nat) (ex : ∃ t, t < m ∧ E t)
    (noPrefix : ∀ t, t < k → ¬ E t) : ∃ t, t < m-k ∧ E (k+t) := by
  obtain ⟨u, um, hu⟩ := ex
  have uk : k ≤ u := by
    by_cases h : k ≤ u
    · exact h
    · exact False.elim (noPrefix u (by omega) hu)
  refine ⟨u-k, by omega, ?_⟩
  have eq : k+(u-k)=u := by omega
  simpa only [eq] using hu

theorem languageComplement {I W : Type} (L : I → W → Prop)
    (h : ¬ ∃ w, ∀ i, L i w) (w : W) : ∃ i, ¬ L i w := by
  classical
  apply Classical.byContradiction
  intro h'
  apply h
  refine ⟨w, ?_⟩
  intro i
  apply Classical.byContradiction
  intro hi
  exact h' ⟨i,hi⟩

theorem commonWordInterior (s k d t : Nat) (ht : t < k) :
    d ≤ d+s+t ∧ d+s+t < d+(k+2*s) := by omega

theorem rectanglePairGap (a b : Int) :
    4*a*b ≤ (a+b)^2 := by
  have hh := Int.sq_nonneg (a-b)
  have he : (a+b)^2-4*a*b=(a-b)^2 := by grind
  omega

theorem tripleNormIdentity (a b : Int) :
    (a^2+b^2)^3-(a^3+b^3)^2 = (a*b)^2*((a-b)^2+2*(a^2+b^2)) := by grind

theorem tripleNormTwoAtoms (a b : Int) :
    (a^3+b^3)^2 ≤ (a^2+b^2)^3 := by
  have h1 := Int.sq_nonneg (a*b)
  have h2 := Int.sq_nonneg (a-b)
  have ha := Int.sq_nonneg a
  have hb := Int.sq_nonneg b
  have h3 : 0 ≤ (a-b)^2+2*(a^2+b^2) := by omega
  have h4 := Int.mul_nonneg h1 h3
  have hi := tripleNormIdentity a b
  omega

theorem independentPairSecondMoment (l s₂ s₃ : Int) :
    l^2*(l-1)^2*s₂^2 + 2*l^2*(l-1)*s₃ + l^2*s₂ - (l^2*s₂)^2 =
       l^2*(s₂-s₂^2)+2*l^2*(l-1)*(s₃-s₂^2) := by grind

theorem independentTripleOverlapCount (l : Int) :
    l^3*(l-1)^3 + 3*l^3*(l-1)^2 + 3*l^3*(l-1)+l^3 = l^6 := by grind

theorem fixedBridgeMargin (r c j : Nat) (h : c+j+1 ≤ r) : j < r-c := by omega

theorem twoShoreGuard {Point : Type} (x y : Nat → Point)
    (inner outer : Point → Prop) (close : Point → Point → Prop) (k j : Nat)
    (expand : ∀ x₀ y₀, close x₀ y₀ → inner y₀ → outer x₀)
    (xAvoid : ∀ a, ¬ ∀ t, t < j → outer (x (a+t)))
    (ySynd : ∀ b, ∃ d, d+j ≤ k ∧ ∀ t, t < j → inner (y (b+d+t))) :
    ∀ a b, ¬ ∀ t, t < k → close (x (a+t)) (y (b+t)) := by
  intro a b hm
  obtain ⟨d,hk,hw⟩ := ySynd b
  apply xAvoid (a+d)
  intro t ht
  have hm' := hm (d+t) (by omega)
  apply expand _ (y (b+d+t))
  · simpa only [Nat.add_assoc] using hm'
  · exact hw t ht

theorem trimmedRun (k left right h : Nat) (a : left ≤ h) (b : right ≤ h)
    (c : left+right ≤ k) : k-2*h ≤ k-left-right := by omega

theorem calendarPairFits (b last next k : Nat) (a : last < 2*b)
    (d : next ≤ b) (e : 3*b ≤ k) : last+next < k := by omega

#print axioms suffixSeparation
#print axioms languageComplement
#print axioms commonWordInterior
#print axioms rectanglePairGap
#print axioms tripleNormIdentity
#print axioms tripleNormTwoAtoms
#print axioms independentPairSecondMoment
#print axioms independentTripleOverlapCount
#print axioms fixedBridgeMargin
#print axioms twoShoreGuard
#print axioms trimmedRun
#print axioms calendarPairFits
end OverlapPressureFinite
