import Std
/- Finite arithmetic kernels for e9a4ea26. Not formalization of Stone,
   smoothing on the native bundle, or a curvature lower bound. -/
namespace BGS.NativeFloquetCovariantWindowsFinite

theorem iteratedTelescope (j e a : Nat) :
    a + j*e + j*e = a + 2*(j*e) := by omega

theorem spectralWindowProduct (a b e : Nat) (ha : a≤e) (hb : b≤e) :
    a+b≤2*e := by omega

theorem pushedDensity (jac area numer denom : Nat)
    (hj : jac≤6) (hd : numer≤4*denom) :
    jac*area*numer≤24*area*denom := by
  have h1 := Nat.mul_le_mul_right area hj
  have h2 := Nat.mul_le_mul_right numer h1
  have h3 := Nat.mul_le_mul_left (6*area) hd
  calc
    jac*area*numer ≤ 6*area*numer := h2
    _ ≤ (6*area)*(4*denom) := h3
    _ = 24*area*denom := by
          calc
            (6*area)*(4*denom) = (6*4)*area*denom := by ac_rfl
            _ = 24*area*denom := by rfl

theorem smoothingBalance (m : Nat) :
    m*m + m*m = 2*(m*m) := by omega


end BGS.NativeFloquetCovariantWindowsFinite
