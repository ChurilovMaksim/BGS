import Std
/-! Scalar algebra of canonical axis resonance and Euler Jacobian.
No formalization of dynamical charts, asymptotics or BGS. -/
theorem resonance_cancel (a b : Rat) (h : 2*(a+b)=0) : b = -a := by grind

theorem nilpotent_log_cocycle (a b : Rat) :
 (1+a)*(1+b)+a*(-b)=1+a+b ∧
 (1+a)*b+a*(1-b)=a+b ∧
 (-a)*(1+b)+(1-a)*(-b)=-(a+b) ∧
 (-a)*b+(1-a)*(1-b)=1-(a+b) := by grind

theorem euler_jacobi (a b q : Rat) :
 (1-q+a)*(1-q+b)-a*b=(1-q)*(1-q+a+b) := by grind

theorem average_linear_homogeneous (t : Rat) (h : 1-t≠0) :
 (1-t*t)/(2*(1-t))=(1+t)/2 := by grind
#print axioms resonance_cancel
#print axioms nilpotent_log_cocycle
#print axioms euler_jacobi
#print axioms average_linear_homogeneous
