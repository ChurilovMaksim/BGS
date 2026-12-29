import Lean

/-! Exact finite projection, rank-one bridge covariance, reindexing and conditional
normalization kernels for W6 winding transitions. No Ruelle operator, Brownian process
or infinite-time asymptotic is postulated as a Lean theorem here. -/
namespace Bgs.W6WindingTransitionFinite

/-- The covariance removed by conditioning on the scalar endpoint is rank one. -/
def projected (tmin s t cij ai aj q : Rat) : Rat :=
  tmin*cij - s*t*ai*aj/q

theorem restoreTotalCovariance (tmin s t cij ai aj q : Rat) :
    projected tmin s t cij ai aj q + s*t*ai*aj/q = tmin*cij := by
  unfold projected
  grind

/-- At the final time, projection removes exactly the observed direction in dimension two. -/
theorem annihilateObserved (c11 c12 c22 l1 l2 a1 a2 q : Rat)
    (ha1 : a1=c11*l1+c12*l2) (ha2 : a2=c12*l1+c22*l2)
    (hq : q=a1*l1+a2*l2) :
    (q*c11-a1*a1)*l1+(q*c12-a1*a2)*l2=0 ∧
    (q*c12-a1*a2)*l1+(q*c22-a2*a2)*l2=0 := by
  constructor <;> grind

/-- On a particular winding lift the projected mean reproduces the specified endpoint. -/
theorem observedMeanOnLift (q a1 a2 l1 l2 s y : Rat)
    (hq : a1*l1+a2*l2=q) (hn : q≠0) :
    l1*(s*a1*y/q)+l2*(s*a2*y/q)=s*y := by
  have hi := Rat.mul_inv_cancel q hn
  simp only [Rat.div_def]
  calc
    _ = s*y*((a1*l1+a2*l2)*q⁻¹) := by grind
    _ = s*y := by rw [hq, hi]; grind

/-- Changing the real origin by one relabels (rather than changes) the winding components. -/
theorem relabelWinding (u n k : Rat) : (u+k)+(n-k)=u+n := by grind

/-- Opposite phases are not silently identified: this is the sign in Fourier inversion. -/
theorem signedModeSquare (q c j v : Rat) :
   (q + 2*j*c + j*j*v)-(q+2*(-j)*c+(-j)*(-j)*v)=4*j*c := by grind

/-- Distinguishing a full bridge from a bridge of one coordinate. -/
theorem remainingDirection : projected 1 1 1 1 0 0 1 = 1 := by unfold projected; grind

/-- Explicit correlated two-dimensional final covariance: only the observed coordinate dies. -/
theorem correlatedRemaining :
    projected 1 1 1 2 2 2 2=0 ∧ projected 1 1 1 3 1 1 2=5/2 := by unfold projected; constructor <;> grind

/-- Mesh-small fourth moments retain quadratic time scaling in the uniform topology. -/
theorem fineMesh (h m : Rat) (hh : 0≤h) (hm : 0≤m) (ht : m*h≤1) :
   (m*h)^2*h^2≤h^2 := by
  have ha := Rat.mul_nonneg hm hh
  have hb := Rat.mul_nonneg (show 0≤1-m*h by grind) (show 0≤1+m*h by grind)
  have hc := Rat.mul_nonneg (Rat.mul_nonneg hh hh) hb
  grind

/-- Exact cancellation of two positive sharp-cell normalizers. -/
theorem normalizeTwoCells (p a b k : Rat) (ha : 0<a) (hb : 0<b)
    (h : p ≤ k*(a*b)) : p/(a*b)≤k := by
  have hp := Rat.mul_pos ha hb
  have hn := Rat.ne_of_gt hp
  have he : (p/(a*b))*(a*b)=p := by grind
  apply Rat.le_of_mul_le_mul_right (c := a*b) _ hp
  rw [he]
  exact h

end Bgs.W6WindingTransitionFinite
