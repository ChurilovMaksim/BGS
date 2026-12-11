import Lean.Elab.Tactic.Omega

namespace Bgs.NativeHistogramJointSaddle

/-- Combined unnormalized trace with n=p+2ν variables integrated. -/
theorem additive_power (m k p b E nu : Int) (h : 2*m=p+2*(k+b)+E) :
    p+2*nu-2*m+2*(k-2*nu+b)= -E-2*nu := by omega

/-- A compulsory hole takes exactly one independent choice out of the
singleton allocation, in the chosen color's exclusive-edge count. -/
theorem preload_entropy (D d b E nu : Nat)
    (hD : D≤3*E) (h : 2*d≤D+2*b+24*nu) :
    2*(D+d)≤9*E+24*nu+2*b := by omega

/-- Nonlinear-rich cone with units explicitly charged, in doubled integers. -/
theorem cone_absorption (q L : Nat) (h : 2*q+3≤3*L) :
    3+2*q≤3*L ∧ 0<L := by omega

/-- No dimension factor: n_i lower bounds same-color adjacency and selected
counts at each pure vertex. This is the row comparison multiplied by 12. -/
theorem schur_row (n a b : Nat) (h : a+b≤n) :
    a+3*b≤3*n := by omega

/-- After reserving two true powers, the sum of their length excess
cannot exceed the two global compositional excesses. -/
theorem power_reserve (r s j : Nat) (h : r+s≤2*j) :
    r+s+4≤2*j+4 := by omega

end Bgs.NativeHistogramJointSaddle
#print axioms Bgs.NativeHistogramJointSaddle.additive_power
#print axioms Bgs.NativeHistogramJointSaddle.preload_entropy
#print axioms Bgs.NativeHistogramJointSaddle.cone_absorption
#print axioms Bgs.NativeHistogramJointSaddle.schur_row
#print axioms Bgs.NativeHistogramJointSaddle.power_reserve
