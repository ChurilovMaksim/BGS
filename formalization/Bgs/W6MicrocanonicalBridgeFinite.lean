import Lean

/-! Exact finite covariance, endpoint projection, small-mass conditioning and time interpolation kernels.
They do not formalize Ruelle or Livsic theory, the all-character W6 estimate, or functional tightness. -/
namespace Bgs.W6MicrocanonicalBridgeFinite

structure Block where
  w : Rat
  v : Rat

def mass : List Block → Rat
  | [] => 0
  | a::xs => a.w + mass xs

def mean : List Block → Rat
  | [] => 0
  | a::xs => a.w*a.v + mean xs

def second : List Block → Rat
  | [] => 0
  | a::xs => a.w*a.v*a.v + second xs

def shifted (z : Rat) : List Block → Rat
  | [] => 0
  | a::xs => a.w*(z+a.v)*(z+a.v) + shifted z xs

theorem shiftExpansion (xs : List Block) (z : Rat) :
    shifted z xs = mass xs*z*z+2*z*mean xs+second xs := by
  induction xs with
  | nil => simp [shifted,mass,mean,second]; grind
  | cons a xs ih => simp only [shifted,mass,mean,second,ih]; grind

/-- Completing the joint frequency square gives the pinned (not free) exponent. -/
theorem bridgeSquare (xs : List Block) (z : Rat) (hm : mass xs=1) :
    shifted z xs = (z+mean xs)*(z+mean xs) + (second xs-mean xs*mean xs) := by
  rw [shiftExpansion,hm]
  grind

/-- Summing a pinned covariance row exactly annihilates the total increment. -/
theorem pinTotal (p t : Rat) (ht : t=1) : p-p*t=0 := by rw [ht]; grind

/-- Covariance at times s<=t: the contribution at the pinned final endpoint is zero. -/
theorem pinEndpoint (s : Rat) : s-s*1=0 := by grind

/-- A local mass factor cancels before a conditional exponential-moment upper bound. -/
theorem conditionBeforeTail (num den ell C : Rat) (hd : 0 < den)
    (hn : num ≤ (C*ell)*den) : num/den ≤ C*ell := by
  have hnz := Rat.ne_of_gt hd
  have he : (num/den)*den=num := by grind
  apply Rat.le_of_mul_le_mul_right (c := den) _ hd
  rw [he]
  exact hn

/-- Small mesh time interpolation avoids charging a one-step error on every small increment. -/
theorem smallMeshMoment (m h : Rat) (hm : 0≤m) (hh : 0≤h) (hmesh : m*h≤1) :
    m*m*h*h*h*h ≤ h*h := by
  have hp := Rat.mul_nonneg hm hh
  have hq := Rat.mul_nonneg (show 0≤1-m*h by grind) (show 0≤1+m*h by grind)
  have hr := Rat.mul_nonneg (Rat.mul_nonneg hh hh) hq
  grind

/-- Product of two complex test constants must be conjugated on the second shore. -/
theorem markedMinusReal (a b c d mass : Rat) :
    - ((-mass*a)*c+(-mass*b)*d) = mass*(a*c+b*d) := by grind

end Bgs.W6MicrocanonicalBridgeFinite
