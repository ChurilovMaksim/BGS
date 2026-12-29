import Std
/-! Exact reduced identities in the two distinct signed fluctuation laws.
No asymptotic Gaussian, Airy approximation, or fixed map is formalized. -/
namespace Bgs.NativeOppositeSignedFluctuation

theorem positive_variance_identity (rho xi : Rat) (h:xi*rho=1+rho) :
  (xi-2)*rho^2=rho*(1-rho) := by
  calc _ = (xi*rho)*rho-2*rho^2 := by grind only
       _ = _ := by rw [h]; grind only

theorem saddle_center_identity (xi t rho : Rat) (h:xi*t=xi-1)
   (hx:xi*rho=1+rho) : (xi*t)*(1+rho)=xi := by
  calc _ = (xi-1)*(1+rho) := by rw [h]
       _ = xi+(xi*rho-1-rho) := by grind only
       _ = xi := by rw [hx]; grind only

theorem coordinate_shift (d n j g Q : Rat) (h : Q=n+g) :
  d*(Q-(n+j))= -d*(j-g) := by rw [h]; grind only

theorem lattice_floor_guard (q n : Int) (h:q≤n) : ¬(0<q-n) := by omega

theorem tie_safe_next_atom (j : Int) (h : 2≤j) : 0<j-1 := by omega

/-- Cleared numerator of K(theta,gamma) has a positive geometric part and a
nonnegative distance-from-tie part. -/
theorem lattice_normalizer (t g : Rat) :
 t-g*t*(1-t)=t^2+(1-g)*t*(1-t) := by grind only

theorem tail_recurrence (a g t : Rat) :
 (a-g)*(1-t)^2+t*((a+1-g)*(1-t)+t)=(a-g)*(1-t)+t := by grind only

theorem smooth_phase_shift (a j h : Rat) : (a+j)*h=a*h+j*h := by grind only

#print axioms positive_variance_identity
#print axioms saddle_center_identity
#print axioms coordinate_shift
#print axioms lattice_floor_guard
#print axioms tie_safe_next_atom
#print axioms lattice_normalizer
#print axioms tail_recurrence
#print axioms smooth_phase_shift
end Bgs.NativeOppositeSignedFluctuation
