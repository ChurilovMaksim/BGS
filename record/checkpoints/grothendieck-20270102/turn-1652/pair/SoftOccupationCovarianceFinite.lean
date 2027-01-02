import Std.Tactic

theorem joint_covariance_det (b s : Int) :
  (b+s)*(b+s)-s*s=b*(b+2*s) := by grind

theorem joint_covariance_variance (a a2 : Int) :
  (a-a2)+(a2-a*a)=a*(1-a) := by grind

#print axioms joint_covariance_det
#print axioms joint_covariance_variance
