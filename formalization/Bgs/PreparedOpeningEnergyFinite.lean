import Lean

/-! Exact finite mask algebra for TRACE-2031. Neither weak universality,
the CUE truncation law, nor any asymptotic comparison is formalized here. -/
namespace Bgs.PreparedOpeningEnergyFinite

/-- Zero-frequency survival for a positive-time path. -/
def avoids {α : Type} (j : α → Bool) : List α → Bool
  | [] => true
  | i::s => !j i && avoids j s

/-- The projections on individual visited labels compose to the union
projection, including overlaps and repeated labels. -/
theorem avoidsUnion {α : Type} (j k : α → Bool) (s : List α) :
    avoids (fun i => j i || k i) s = (avoids j s && avoids k s) := by
  induction s with
  | nil => simp [avoids]
  | cons i s ih =>
    cases h₁ : j i <;> cases h₂ : k i <;> simp [avoids,h₁,h₂,ih]

/-- Four independent one-site possibilities collapse to union retention pq. -/
theorem unionGeneratingAtSite (p q h : Rat) :
    p*q + (p*(1-q)+(1-p)*q+(1-p)*(1-q))*h =
    p*q+(1-p*q)*h := by grind

def uncollapsed : List (Rat × Rat × Rat) → Rat
  | [] => 1
  | (p,q,h)::s =>
      (p*q+(p*(1-q)+(1-p)*q+(1-p)*(1-q))*h)*uncollapsed s

def collapsed : List (Rat × Rat × Rat) → Rat
  | [] => 1
  | (p,q,h)::s => (p*q+(1-p*q)*h)*collapsed s

/-- Holds with arbitrary coordinate-dependent retentions and readouts. -/
theorem independentMaskProduct (s : List (Rat × Rat × Rat)) :
    uncollapsed s = collapsed s := by
  induction s with
  | nil => rfl
  | cons pqr s ih =>
    obtain ⟨p,q,h⟩ := pqr
    simp [uncollapsed,collapsed,unionGeneratingAtSite,ih]

/-- Polarized finite difference: no square-integrability hypothesis is
encoded or implied. -/
theorem crossedDifference (a b u : Rat) :
    a*b-u*u=(a-u)*b+u*(b-u) := by grind

end Bgs.PreparedOpeningEnergyFinite
