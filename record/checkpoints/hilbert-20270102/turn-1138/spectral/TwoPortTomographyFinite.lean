import Std
/-! Bounded exact algebra of Schur inversion, passive-replica transversality, the
two-sided angular envelopes, and the tilted boundary-law calculation.
The cold limiting inputs, BM volume inequality and true-port design are analytic, not axiomatized here. -/
namespace BGS.TwoPortTomography

/-- Subtracting two paraorthogonal completions removes the common polynomial. -/
theorem subtractCompletions (z q₁ q₂ d₁ d₂ p P : Rat)
 (h₁ : z*q₁+p*d₁=P) (h₂ :z*q₂+p*d₂=P) :
 z*(q₁-q₂)+p*(d₁-d₂)=0 := by grind

/-- Nonzero contrast uniquely specifies the scalar. -/
theorem exactCoefficientDivision (s a b d : Rat) (hd : d≠0)
 (ha : d*a=s) (hb : d*b=s) : a=b := by grind

/-- Cleared numerator of the two-time, two-site determinant. -/
theorem noAccidentalTripleBlock (a b t u : Rat) :
 (t-a)*(u-b)-(t-b)*(u-a) = (t-u)*(a-b) := by grind

/-- An absolutely continuous mark on the diagonal cannot make that determinant vanish. -/
theorem unequalBlock (a b t u : Rat) (hab : a≠b) (htu : t≠u) :
 (t-a)*(u-b) ≠ (t-b)*(u-a) := by
 intro h
 have hm := noAccidentalTripleBlock a b t u
 have hp : (t-u)*(a-b)=0 := by grind
 grind

/-- Retained positive mass times the actual radial debt, after clearing denominators. -/
theorem exteriorFaceBudget (g v q a b : Rat) (h₁ : 2*g=v*q)
 (h₂ : v*q≤a*b) : 2*g≤a*b := by grind

/-- The nonzero true level cost is unchanged on shifting the origin of both cameras. -/
theorem commonOriginDifference (a b c : Rat) : (a+c)-(b+c)=a-b := by grind

/-- Exact angular sandwich composition for one actual rooting index. -/
theorem safePointUpper (f0 fs gs gh err : Rat)
 (h1 : f0≤fs) (h2 :fs≤gs+err) (h3 :gs≤gh) : f0≤gh+err := by grind

/-- Both perturbation contributions in (5) are budgeted at the same endpoint. -/
theorem twoTermMatchBudget (a b n eps : Rat) (h1 : 2*(n*a)≤eps) (h2 : 2*(n*b)≤eps) :
 n*(a+b)≤eps := by
 have h : n*a+n*b≤eps := by grind
 calc n*(a+b)=n*a+n*b := by grind
      _ ≤ eps := h

/-- Telescoping force/phase cancellation on an all-real four-mark probe. -/
theorem noSingleFreeRowPhase (p s₁ s₂ t₁ t₂ : Rat)
 (h₁ : t₁=p*s₁) (h₂ : t₂=p*s₂) : t₁-t₂=p*(s₁-s₂) := by grind

/-- The signs in the two-site polarization recover each separate directed term. -/
theorem twoSitePolarization (a b s d : Rat) (hs : s=a+b) (hd : d=a-b) :
 (s+d)/2=a ∧ (s-d)/2=b := by grind

/-- A common spectral center on the fallback costs twice the raw radius plus the measurement error. -/
theorem scalarFallback (u v q r noise : Rat) (h1 : u≤r) (h2 : v≤r)
 (h3 : q≤u+v+noise) : q≤2*r+noise := by grind

/-- Frozen-orientation failure events on an entire finite label list are charged once. -/
theorem separateMassDefects (good bad total : Nat) (he : good+bad=total) :
 total-bad=good := by omega

end BGS.TwoPortTomography
