import Std
/-! Scalar Green recurrence and first homogeneous Van Vleck cancellation.
No formalization of dynamics, oscillation, phase or asymptotic claims. -/
theorem wronskian_jump (r u0 u1 s0 s1 : Rat)
 (h : r*u1*s0-u0*s1/r≠0) :
 (1/(r*u1*s0-u0*s1/r))*(r*u1*s0-u0*s1/r)=1 := by grind

theorem finite_green_homogeneous (a b R U0 U1 U2 : Rat)
 (h : U1≠0) (hR : R≠0) :
 (a*U0/U1+b*U2/U1)*(U1/R)-a*(U0/R)-b*(U2/R)=0 := by grind

theorem van_vleck_homogeneous_cancel (t : Rat) (h : 1-t≠0) :
 (1+t)/2-(1-t*t)/(2*(1-t))=0 := by grind

#print axioms wronskian_jump
#print axioms finite_green_homogeneous
#print axioms van_vleck_homogeneous_cancel
