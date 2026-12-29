import Lean

/-! Exact finite kernels in the W6 multivariate local large-deviation proof.
The analytic Wiener transfer, Livsic theorem, LLT and asymptotic statements are not formalized. -/
namespace Bgs.W6MultivariateLocalFinite

def rs : List Rat → Rat
  | [] => 0
  | a::xs => a + rs xs

def row (x : Rat) : List Rat → Rat
  | [] => 0
  | y::ys => x*y + row x ys

def rectangles (ys : List Rat) : List Rat → Rat
  | [] => 0
  | x::xs => row x ys + rectangles ys xs

theorem rowProduct (x : Rat) (ys : List Rat) : row x ys = x*rs ys := by
  induction ys with
  | nil => simp [row, rs]
  | cons y ys ih => simp only [row,rs,ih]; grind

/-- Rectangular weights for two overshoot factors. Both lists are arbitrary finite measures. -/
theorem orthantProduct (xs ys : List Rat) :
    rectangles ys xs = rs xs * rs ys := by
  induction xs with
  | nil => simp [rectangles, rs]
  | cons x xs ih => simp only [rectangles,rs,ih,rowProduct]; grind

/-- Signs of tilt and positive orthant displacement must be taken together. -/
theorem signCost (s t y : Rat) (hs : s*s=1) :
    (s*t)*(s*y) = t*y := by
  calc (s*t)*(s*y) = s*s*(t*y) := by grind
       _ = t*y := by simp [hs]

/-- Pointwise perturbation permits a fixed inner-box and outer-box sandwich.
This does not charge an additive absolute mass at every atom. -/
theorem firstCoordSqueeze (x y lo hi δ : Rat)
    (hxy : x-δ ≤ y) (hyx : y ≤ x+δ) :
    (lo+δ ≤ x ∧ x ≤ hi-δ → lo ≤ y ∧ y ≤ hi) ∧
    (lo ≤ y ∧ y ≤ hi → lo-δ ≤ x ∧ x ≤ hi+δ) := by grind

/-- Uniform period multiplier lifts the arbitrary finite-fiber cyclic period. -/
theorem liftPeriod (M j D a : Int) (hdiv : j ∣ D) (hc : M ∣ j*a) :
    M ∣ D*a := by
  obtain ⟨k,hk⟩ := hdiv
  obtain ⟨b,hb⟩ := hc
  refine ⟨k*b, ?_⟩
  rw [hk]
  calc (j*k)*a = k*(j*a) := by grind
       _ = M*(k*b) := by rw [hb]; grind

/-- Top-left wedge of the explicit affine-span interpolation construction. -/
theorem affineWitness (u₀ u₁ u₂ : Rat) (h : u₁ ≠ u₀) :
    (u₁-u₀)*1 - (u₂-u₀)*0 ≠ 0 := by grind

/-- Multiplicative row-weight comparison, unlike an absolute error, preserves small mass. -/
theorem smallMassSqueeze (p p' r lo hi : Rat)
    (h₁ : lo ≤ p) (h₂ : p ≤ hi) (hr : 0 ≤ r)
    (hp : r*p ≤ p') : r*lo ≤ p' ∧ p ≤ hi := by
  have hh := Rat.mul_nonneg hr (show 0 ≤ p-lo by grind)
  grind

/-- Truncating a rectangular geometric tail of positive rates is a product identity. -/
def geometric (r : Rat) : Nat → Rat
  | 0 => 0
  | n+1 => 1+r*geometric r n

theorem finiteGeometric (r : Rat) (n : Nat) :
    (1-r)*geometric r n = 1-r^n := by
  induction n with
  | zero => simp [geometric]; grind
  | succ n ih =>
    simp only [geometric, Rat.pow_succ]
    calc (1-r)*(1+r*geometric r n) = 1-r + r*((1-r)*geometric r n) := by grind
         _ = 1-r^n*r := by rw [ih]; grind

end Bgs.W6MultivariateLocalFinite
