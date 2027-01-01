import Std

/-! Scoped scalar identities for fixed-clock removal and periodic auxiliary closure.
No formalization of physical phases, branch recovery, analytic Wiener bounds,
conditional removed arc trace or BGS is claimed. -/

theorem exact_balanced_multiplicity (kp km l : Nat) :
  kp*(km*l) = km*(kp*l) := by grind

theorem same_clock_insert (p L b : Nat) (h : p=b+L) :
  p-L+L=p := by omega

theorem affine_removed_closure (u v z C : Rat)
    (h : 1-u*v≠0) :
  (v*((1-u)*z)+C)/(1-u*v)-z = ((v-1)*z+C)/(1-u*v) := by grind

theorem affine_retained_coefficient (u v : Rat)
    (h : 1-u*v≠0) :
  u*(v*(1-u)/(1-u*v))+(1-u)=(1-u)/(1-u*v) := by grind

theorem open_old_phase_rectangle (q1 q2 q3 q0 : Rat) :
  q1+q2-q3 = q0+(q1+q2-q3-q0) := by grind

theorem exact_cone_calibration (A B C E w : Rat)
    (h : A*E+B*C≠0) :
  (w*E/(A*E+B*C))*A + (w*B/(A*E+B*C))*C=w ∧
  (w*E/(A*E+B*C))*B - (w*B/(A*E+B*C))*E=0 := by grind

#print axioms exact_balanced_multiplicity
#print axioms same_clock_insert
#print axioms affine_removed_closure
#print axioms affine_retained_coefficient
#print axioms open_old_phase_rectangle
#print axioms exact_cone_calibration
