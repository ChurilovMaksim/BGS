import Lean
import Mathlib.Tactic.NormNum

/-! BGS-TRACE-749: cleared phase identities and scalar margins only.
No formalization of the invariant line, packet estimates, spectral
occupancy, marked frame theorem or unmarked form factor. -/
namespace Bgs.NativeMarkedLogFrameGuard

-- Twice the exponent of the raw Weyl on a wavefunction at site x.
private def raw (k l x : Int) : Int := k*(2*x+l)

theorem productPhase (k l u v x : Int) :
    raw k l x + raw u v (x+l) =
      raw (k+u) (l+v) x + l*u-k*v := by
  unfold raw
  grind

-- Eight times the bare kernel phase; division by 8 is modular for odd N.
private def bare (x y : Int) : Int := -(3*x*x-2*x*y+3*y*y)

theorem covariancePhase (k l x y : Int) :
    bare x (y-l) + 4*raw k l (y-l) =
      bare (x+(4*k+3*l)) y + 4*raw (3*k+2*l) (4*k+3*l) x := by
  unfold bare raw
  grind

-- -J T v = L (-J v) for T = S transpose and L = S inverse.
theorem packetShift (k l : Int) :
    (-(4*k+3*l), 3*k+2*l) = (3*(-l)-4*k, -2*(-l)+3*k) := by
  apply Prod.ext <;> simp only <;> omega

private def lo : Rat := 5828/1000
private def hi : Rat := 5829/1000
private def err (d : Nat) : Rat := (251/1000)*9^d + 1/10^18

-- The replay separately checks the coefficients in units of 1/4000:
-- the nonmain sum is (200 + 80 sqrt(101))/4000.
theorem radicalMargins :
    (201/20 : Rat)^2 > 101 ∧
    ((200 : Rat)+80*(201/20))/4000 = 251/1000 ∧
    (lo-3)^2 < 8 ∧ 8 < (hi-3)^2 ∧ hi^2+1 < 35 := by
  norm_num [lo, hi, err]

theorem geometricMargins :
    (441/10 : Rat) + err 2 < 65 ∧ (3087/10 : Rat) + err 3 < 500 ∧
    65/(lo^2-1) < 2 ∧ 500/(lo^3-1) < 26/10 ∧
    500/(lo^3-1) + 500/(lo-1) < 107 ∧
    err 2 + 65/(lo^2-1) < 224/10 ∧
    err 3 + 500/(lo^3-1) < 186 := by
  norm_num [lo, hi, err]

-- Worst first lag and the sine lower bound 3/4 on the 0.65 cosine strip.
theorem translatedMargins :
    err 2 + 4 < 244/10 ∧ err 3 + 2*(26/10) < 189 ∧
    (105/125 : Rat) + (10^18/10^80)*(6/25) < 1 ∧
    (244/10 : Rat) + 70/25 + 1 < (441/10)*(65/100) ∧
    (65/100 : Rat)^2 + (3/4)^2 < 1 ∧
    ((3087/10)*(3/4)-189)/hi-1 > 6 := by
  norm_num [lo, hi, err]

-- Compare exponential bases first using e > 5/2, then the exponents
-- from the small boxes, mesh thickening, packet overlap and frame size.
theorem frameMargins :
    (5/2 : Rat)^4 > 36 ∧ (5/2 : Rat)^6 > 216 ∧
    (5/2 : Rat)^3 > 8 ∧ (5/2 : Rat)^2 > 6 ∧
    (2/10 : Rat)-7/20+(2/250)*4 < -(1/10) ∧
    (2/10 : Rat)-1+(2/250)*6 < -(1/10) ∧
    (7/20 : Rat)-1/2+(2/250)*3 < -(1/10) ∧
    2*(4/100 : Rat) < 1/12 ∧ (1/12 : Rat) < 1/10 ∧
    (1/12 : Rat)+2/250 < 1 := by
  norm_num [lo, hi, err]

-- K=k+1 marks, J=j+1 lags: diagonal, equal-lag others, different lags.
theorem gramRowCount (k j : Nat) :
    1+k+j*(k+1) = (j+1)*(k+1) := by
  simp [Nat.add_mul, Nat.add_comm]

theorem halfWeight (L d : Nat) (hd : d < L) :
    2*L ≤ 4*L-d := by omega

-- Scalar normalization from N^{-2}, row sum N(1+L/J), cost N/J.
theorem schurNormalization (N L J : Rat) (hN : N ≠ 0) (hJ : J ≠ 0) :
    (1/N^2) * (N*(1+L/J)) * (N/J) = (J+L)/J^2 := by grind

#print axioms radicalMargins
#print axioms geometricMargins
#print axioms translatedMargins
#print axioms frameMargins

end Bgs.NativeMarkedLogFrameGuard
