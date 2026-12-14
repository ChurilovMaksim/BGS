import Lean

namespace Bgs.UncenteredDeck

abbrev Vec := Int × Int
def add (x y : Vec) : Vec := (x.1+y.1, x.2+y.2)
def sub (x y : Vec) : Vec := (x.1-y.1, x.2-y.2)
def mul (n : Int) (x : Vec) : Vec := (n*x.1, n*x.2)
def cat (x : Vec) : Vec := (3*x.1+2*x.2, 4*x.1+3*x.2)
def dualCat (x : Vec) : Vec := (3*x.1-4*x.2, -2*x.1+3*x.2)
def rot (x : Vec) : Vec := (x.2, -x.1)
def omegaForm (x y : Vec) : Int := x.1*y.2-x.2*y.1
def exponent (N : Int) (w k : Vec) : Int := N*k.1*k.2+omegaForm w k

/-- The cocycle can be tracked in the dual Weyl coordinates. -/
theorem coordinate_change (a b : Int) : cat (rot (a,b)) = rot (dualCat (a,b)) := by
  simp [cat, rot, dualCat]
  constructor <;> grind

/-- Outside a blank the bare recentering term is exactly a multiple of N.
    On a blank d=0 it leaves the original retained delta u. -/
theorem uncentered_step (N : Int) (a w u g d : Vec) :
    add (cat (add w (mul N (sub a g)))) (add u (mul N d)) =
    add (add (cat w) u) (mul N (sub (add (cat a) d) (cat g))) := by
  obtain ⟨a,b⟩ := a
  obtain ⟨w,z⟩ := w
  obtain ⟨u,v⟩ := u
  obtain ⟨g,h⟩ := g
  obtain ⟨d,e⟩ := d
  simp [add, mul, sub, cat]
  constructor <;> grind

/-- The affine deck changes by a pure Weyl gauge on a retained edge.
    The printed polynomial accounts for the complete even remainder. -/
theorem edge_gauge (N p q x y u v : Int) :
    exponent N (add (cat (p,q)) (u,v)) (cat (x,y)) -
      exponent N (p,q) (x,y) -
      omegaForm (u,v) (cat (x,y)) =
    2*N*(6*x*x+8*x*y+3*y*y) := by
  simp [exponent, omegaForm, add, cat]
  grind

/-- At each compressed edge all ordinary coordinate differences lie below
    the modulus, and an exact multiple of N there is zero. -/
theorem zero_small_multiple (N k d : Int) (hN : 0 < N)
    (lo : -N < d) (hi : d < N) (hg : d = N*k) : d = 0 := by
  by_cases hk : k = 0
  · simp [hg, hk]
  · have hs : k ≤ -1 ∨ 1 ≤ k := by omega
    rcases hs with h | h
    · have h' := Int.mul_le_mul_of_nonneg_left h (Int.le_of_lt hN)
      omega
    · have h' := Int.mul_le_mul_of_nonneg_left h (Int.le_of_lt hN)
      omega

end Bgs.UncenteredDeck
