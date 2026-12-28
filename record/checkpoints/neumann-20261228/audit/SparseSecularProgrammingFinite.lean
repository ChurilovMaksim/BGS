import Lean

/-! Finite algebraic checks for sparse inverse-secular programming. Symmetric
  circular doublets preserve the determinant exactly; the rational Cayley chord
  and calibration give the intended leading pair weights. The exact quadratic
  trace expansion and critical mass hierarchy are separate guards. This file
  does not formalize probability, analysis, native spectral asymptotics, or BGS. -/
namespace Bgs.SparseSecularProgrammingFinite

def mul (z w : Rat × Rat) : Rat × Rat :=
  (z.1*w.1-z.2*w.2,z.1*w.2+z.2*w.1)

def star (z : Rat × Rat) : Rat × Rat := (z.1,-z.2)

theorem centeredPairProduct (x y u v : Rat) (h : u*u+v*v=1) :
  mul (mul (x,y) (u,v)) (mul (x,y) (star (u,v))) = mul (x,y) (x,y) := by
  apply Prod.ext <;> simp only [mul,star] <;> grind

/-- Cayley chord squared after clearing both denominators. -/
theorem cayleyCircle (t : Rat) :
  (1-t*t)*(1-t*t)+(2*t)*(2*t)=(1+t*t)*(1+t*t) := by grind

/-- Symmetric offset angles add to twice their original midpoint. -/
theorem angleSum (c d : Rat) : (c-d)+(c+d)=c+c := by grind

/-- Calibration enforces the same leading denominator scale with the
    prescribed relative amplitude r at each target pair. -/
theorem calibrate (d h r eps : Rat) (hp : d*h*r=eps) :
  (d*h)*(d*h)*(r*r)=eps*eps := by rw [←hp]; grind

/-- Squared Fourier intensity variation: exact real/imaginary expansion. -/
theorem traceEnergyDifference (x y dx dy : Rat) :
  (x+dx)*(x+dx)+(y+dy)*(y+dy)-(x*x+y*y) =
  2*(x*dx+y*dy)+(dx*dx+dy*dy) := by grind

/-- Exact two-component Cauchy--Schwarz guard used in the energy bound. -/
theorem traceCauchy (x y u v : Rat) :
  (x*x+y*y)*(u*u+v*v)-(x*u+y*v)*(x*u+y*v)=(x*v-y*u)*(x*v-y*u) := by grind

/-- Positive masses at stage j, after common denominator j^5 is cleared. -/
theorem threeGroupMass (j : Nat) (hj : 3≤j) :
  0<j^5-j^4-1 ∧ (j^5-j^4-1)+j^4+1=j^5 := by
  have hh : 1 ≤ j^4 := by exact Nat.one_le_pow _ _ (by omega)
  have he : j^5=j^4*j := by rw [Nat.pow_succ]
  have hp : j^4*3≤j^4*j := Nat.mul_le_mul_left _ hj
  omega

end Bgs.SparseSecularProgrammingFinite
