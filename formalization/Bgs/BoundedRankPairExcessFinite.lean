import Lean

/-! Finite rational kernels only. No stochastic or asymptotic limit is
formalized; the final finite sum identity includes both wrap endpoints
when its list traces a closed circle. -/
namespace Bgs.BoundedRankPairExcessFinite

def jumps (x : Rat) : List (Rat × Rat) → Rat
  | [] => 0
  | (u,v)::rest => (u-x)*v + jumps u rest

def drift (x y : Rat) : List (Rat × Rat) → Rat
  | [] => 0
  | (u,v)::rest => x*(v-y) + drift u v rest

def endProd (x y : Rat) : List (Rat × Rat) → Rat
  | [] => x*y
  | (u,v)::rest => endProd u v rest

/-- Finite integration by parts in exact cyclic jump form. -/
theorem partialSummation (x y : Rat) (steps : List (Rat × Rat)) :
    jumps x steps + drift x y steps = endProd x y steps - x*y := by
  induction steps generalizing x y with
  | nil => simp [jumps,drift,endProd] <;> grind
  | cons uv rest ih =>
    obtain ⟨u,v⟩ := uv
    have h := ih u v
    simp [jumps,drift,endProd]
    grind

theorem primitiveMidpoint (l x h : Rat) (hl : l ≤ x) (hh : x ≤ h) :
    -(h-l) ≤ 2*x-(h+l) ∧ 2*x-(h+l) ≤ h-l := by grind

theorem displaceProduct (a b u v : Rat) :
    (a+u)*(b+v)-a*b = u*(b+v)+a*v := by grind

/-- The full odd-frequency mass of the sharp two-sign diagnostic. -/
theorem twoSignOdd (n r : Rat) :
    n*n-(n-2*r)*(n-2*r)=4*r*(n-r) := by grind

end Bgs.BoundedRankPairExcessFinite
