import Std

/-! Exact two-sided affine Green algebra for the pinned hyperbolic matrix L.
This is a finite integer-coordinate kernel, not a proof of spectral-projector
norms, the cutoff comparisons, or the analytic escape theorem. -/
namespace Bgs.ArbitraryWeylTubeFiniteExterior

abbrev Vec := Int × Int

def add (x y : Vec) : Vec := (x.1+y.1, x.2+y.2)
def sub (x y : Vec) : Vec := (x.1-y.1, x.2-y.2)
def L (x : Vec) : Vec := (3*x.1-4*x.2, -2*x.1+3*x.2)
def Linv (x : Vec) : Vec := (3*x.1+4*x.2, 2*x.1+3*x.2)

theorem inverse_left (v : Vec) : Linv (L v) = v := by
  rcases v with ⟨x,y⟩
  simp [L,Linv]
  omega

theorem inverse_right (v : Vec) : L (Linv v) = v := by
  rcases v with ⟨x,y⟩
  simp [L,Linv]
  omega

theorem linear_add (x y : Vec) : L (add x y) = add (L x) (L y) := by
  rcases x with ⟨a,b⟩
  rcases y with ⟨c,d⟩
  simp [L,add]
  omega

theorem linear_sub (x y : Vec) : L (sub x y) = sub (L x) (L y) := by
  rcases x with ⟨a,b⟩
  rcases y with ⟨c,d⟩
  simp [L,sub]
  omega

/-- Stable contribution propagated forward. -/
def forward (e : Nat → Vec) : Nat → Vec
  | 0 => (0,0)
  | j+1 => add (L (forward e j)) (e j)

/-- Unstable contribution propagated backwards from the finite endpoint.
For length b, backward e b is evaluated at b remaining edges. -/
def backward (e : Nat → Vec) (j : Nat) : Nat → Vec
  | 0 => (0,0)
  | k+1 => Linv (sub (backward e (j+1) k) (e j))

/-- The backward sum has exactly the Green recursion, no periodic closure. -/
theorem backward_recursion (e : Nat → Vec) (j k : Nat) :
    backward e (j+1) k = add (L (backward e j (k+1))) (e j) := by
  rw [backward, inverse_right]
  rcases backward e (j+1) k with ⟨a,b⟩
  rcases e j with ⟨c,d⟩
  simp [add,sub]

/-- Sum of the forward and backward contributions obeys the true affine
equation with total innovation e_s+e_u. -/
theorem green_recursion (es eu : Nat → Vec) (j k : Nat) :
    add (forward es (j+1)) (backward eu (j+1) k) =
      add (L (add (forward es j) (backward eu j (k+1)))) (add (es j) (eu j)) := by
  rw [forward, backward_recursion eu j k, linear_add]
  rcases forward es j with ⟨a,b⟩
  rcases backward eu j (k+1) with ⟨c,d⟩
  rcases es j with ⟨f,g⟩
  rcases eu j with ⟨h,i⟩
  simp [add,L]
  omega

/-- Cancel the same innovation from the prescribed and Green-lifted tracks.
The same polynomial identity applies to real coordinates. -/
theorem corrected_track (a a' z z' e : Vec)
    (ha : a' = add (L a) e) (hz : z' = add (L z) e) :
    sub a' z' = L (sub a z) := by
  rw [ha,hz,linear_sub]
  rcases a with ⟨a,b⟩
  rcases z with ⟨c,d⟩
  rcases e with ⟨e,f⟩
  simp [add,sub,L]
  omega

theorem pseudoOrbitMargin :
    (800 : Nat)*10^80 + 585*100000 < 801*10^80 := by decide

theorem shadowRadiusMargin :
    (100 : Nat) + 2*801 < 2000 := by decide

/-- 1/40 + 200·10^-80 < 1/30, with positive denominators cleared. -/
theorem symbolSeparationMargin :
    (30 : Nat)*10^80 + 200*40*30 < 40*10^80 := by decide

theorem noWrapMargin : (8 : Nat) < 20 := by decide

/-- sqrt(2)<2, as the positive square comparison. -/
theorem greenRootMargin : (2 : Nat) < 2^2 := by decide

#print axioms inverse_left
#print axioms inverse_right
#print axioms backward_recursion
#print axioms green_recursion
#print axioms corrected_track
#print axioms pseudoOrbitMargin
#print axioms symbolSeparationMargin
end Bgs.ArbitraryWeylTubeFiniteExterior
