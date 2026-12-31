import Std

/-! Finite algebra of the true three-leg full-aperture and translated proper
strata theorems. Not a formalization of positive semiclassical estimates. -/
namespace Bgs.NativeCompleteThreeLegAffineFinite

/-- The noncommutative operator frame inequality in a one-dimensional rational
compression reduces to this *exact* nonnegative variance, with denominators
cleared (t,s are positive frame weights). -/
theorem compressedChartVariance (t s f g : Int) :
  (t+s)*(t*f*f+s*g*g)-(t*f+s*g)*(t*f+s*g)=t*s*(f-g)*(f-g) := by grind

/-- Mixed first-exit differs from total-label transport by its actual minus. -/
theorem signedStep (p q p' q' : Int) :
    (3*p'+2*q')-(3*p+2*q)=3*(p'-p)+2*(q'-q) ∧
    (4*p'+3*q')-(4*p+3*q)=4*(p'-p)+3*(q'-q) := by omega

/-- The sign of the reference correction is plus in the affine-center lift. -/
theorem physicalAffineStep (z u v u' v' a : Int) :
  (a*z + ((a*v-v')-(a*u-u'))) + (v'-u') = a*(z+(v-u)) := by grind

/-- Cyclic reference innovation telescopes to the true translated winding. -/
def refW (a x : Int) : List Int → Int
  | [] => 0
  | y::ys => a^ys.length*(a*x-y) + refW a y ys

def terminal (x : Int) : List Int → Int
  | [] => x
  | y::ys => terminal y ys

theorem refTelescope (a x : Int) (xs : List Int) :
    refW a x xs = a^xs.length*x-terminal x xs := by
  induction xs generalizing x with
  | nil => simp [refW,terminal]
  | cons y ys ih =>
    simp only [refW,terminal,List.length_cons,ih,Int.pow_succ]
    grind

/-- Signed difference equations force the same terminal defect at consecutive
block indices, which is exactly the affine-period winding selection. -/
theorem seamCommon (end₁ end₂ next₁ next₂ : Int)
    (h : end₂-end₁=next₂-next₁) : end₁-next₁=end₂-next₂ := by omega

/-- All flags in a transitive cyclic flag word are equal if every adjacent one
is equal: this interval variant covers every pair by transitivity. -/
theorem transitiveFlags (flags : Nat→Bool) (h : ∀ j, flags (j+1)=flags j)
    (n : Nat) : flags n=flags 0 := by
  induction n with
  | zero => rfl
  | succ n ih => exact (h n).trans ih

/-- Every proper divisor of an odd m has coindex at least three. -/
theorem oddProperCoindex (m h k u : Nat) (hm : m=h*k) (ho : m=2*u+1)
    (hh : h<m) : 3≤k := by
  have hn : k≠0 := by intro hk; simp [hk] at hm; omega
  have h1 : k≠1 := by intro hk; simp [hk] at hm; omega
  have h2 : k≠2 := by intro hk; rw [hk] at hm; omega
  omega

end Bgs.NativeCompleteThreeLegAffineFinite
