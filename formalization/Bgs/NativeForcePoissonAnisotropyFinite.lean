/- Kernel-only integer Fourier controls for the fourth and eighth-order
literal spatial force anisotropy. The Hamiltonian limit/error and strict
monotonicity are analytic and are not represented as machine-verified here. -/
import Std

namespace Bgs.NativeForcePoissonAnisotropyFinite

def modes : List Int := [-8,-7,-6,-1,0,1,6,7,8]

/-- Four times the Fourier symbol of (1+cos(7q))(1-cos(q)). -/
def fourR (a : Int) : Int :=
  if a=0 then 4 else if a=1 || a= -1 then -2 else if a=7 || a= -7 then 2
  else if a=6 || a= -6 || a=8 || a= -8 then -1 else 0

def weight (k l a b : Int) : Int := fourR a * (l*a-k*b)

/-- Forcing the fourth momentum-independent index makes this a 9^3-term
exact sum, with no numerical/trigonometric coefficients. -/
def fourCoeff (k l b goal : Int) : Int :=
  (modes.map (fun a => (modes.map (fun c => (modes.map (fun d =>
    let z := goal-k-a-c-d
    weight k l a b * weight (k+a) (l+b) c b * weight (k+a+c) (l+2*b) d b *
      weight (k+a+c+d) (l+3*b) z b)).sum)).sum)).sum

set_option maxRecDepth 10000 in
set_option maxHeartbeats 8000000 in
theorem incomingFour : fourCoeff (-1) 0 (-1) (-3)=1960 ∧
    fourCoeff (-1) 0 1 3= -378 := by decide

set_option maxRecDepth 10000 in
set_option maxHeartbeats 8000000 in
theorem outgoingFour : fourCoeff (-3) (-4) 1 (-5)=1225000 ∧
    fourCoeff (-3) (-4) 1 (-7)= -907578 := by decide

/-- The non-phased contribution is strictly larger independently of α. -/
theorem separatedProducts : (1960*1225000 : Int)-((-378)*(-907578)) >
    30000*256^2 := by decide

def bare (k l : Int) : Int × Int := (3*k+2*l,4*k+3*l)
def backwards (k l : Int) : Int × Int := (3*k-2*l,-4*k+3*l)

/-- All projected inverse-bare modes have the declared multiples, without
assuming k or l is small or nonnegative. -/
theorem incomingSurvivor (k l : Int) (h : -4*k+3*l=0) :
    k=3*(3*k-2*l) ∧ l=4*(3*k-2*l) := by omega

theorem backwardsProjection (h : Int) : backwards (3*h) (4*h)=(h,0) := by
  simp [backwards]; constructor <;> omega

theorem outgoingInitial (l : Int) : bare (-l) 0=(-3*l,-4*l) := by
  simp [bare]; constructor <;> omega

end Bgs.NativeForcePoissonAnisotropyFinite
