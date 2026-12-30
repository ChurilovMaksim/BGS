import Lean

/-! Finite algebraic kernels for the sparse signed-edit hierarchy. No
probabilistic asymptotic, Fourier analysis or real-p cubic limit formalized. -/
namespace Bgs.NativeHigherPoissonInvisibleFinite

/-- The diagonal and off-diagonal terms of the two Bernoulli second moment. -/
theorem bernoulliTwo (f a b : Rat) :
  f*(1-f)*a^2+f*(1-f)*b^2+f^2*(a+b)^2
    = f*(1-f)*(a^2+b^2)+f^2*(a+b)^2 := by grind

/-- Expansion for distinct independent indicators, two summands. -/
theorem bernoulliExpansion (f a b : Rat) :
  f*(1-f)*a^2+f*(1-f)*b^2+f^2*(a+b)^2
    = f*a^2+f*b^2+2*f^2*a*b := by grind

/-- Equal group barycentres preserve the total determinant angle. -/
theorem preservedSum (a b c d : Rat) (h : a+b=c+d) (r : Rat) :
    a+b+r=c+d+r := by grind

/-- Signed cumulative errors at endpoints add. -/
theorem signedInterval (x y k : Int)
    (hx : x≤k) (hx' : -k≤x) (hy : y≤k) (hy' : -k≤y) :
    y-x≤2*k ∧ -2*k≤y-x := by omega

/-- Exact cutoff coefficient in the reciprocal spatial shell. -/
theorem reciprocalShell (n m a b : Rat) (ha : n*a=8*m) (hb : n*b=4*m) :
    n*(a-b)=4*m := by grind

/-- Positivity of the cubic cluster superadditivity residual. -/
theorem cubeSuperadditive (a b : Rat) (ha : 0≤a) (hb : 0≤b) :
    a^3+b^3≤(a+b)^3 := by
  have h1 := Rat.mul_nonneg ha hb
  have h2 := Rat.mul_nonneg h1 ha
  have h3 := Rat.mul_nonneg h1 hb
  grind

/-- Bounds for selected label fraction via selected group count. -/
theorem selectedMass (groups k n f : Rat) (h1 : groups*k≤f*n) (hk : 0≤k) :
    groups*k*k≤f*n*k := Rat.mul_le_mul_of_nonneg_right h1 hk

/-- Fourier weight for the high block is at most 8 in the normalized sum. -/
theorem highBlock (m N b : Rat) (h : N≤8*m) (hb : 0≤b) : N*b≤8*m*b :=
    Rat.mul_le_mul_of_nonneg_right h hb

#print axioms bernoulliTwo
#print axioms bernoulliExpansion
#print axioms preservedSum
#print axioms signedInterval
#print axioms reciprocalShell
#print axioms cubeSuperadditive
#print axioms selectedMass
#print axioms highBlock
end Bgs.NativeHigherPoissonInvisibleFinite
