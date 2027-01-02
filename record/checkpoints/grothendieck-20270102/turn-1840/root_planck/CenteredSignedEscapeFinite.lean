import Std.Tactic

theorem weighted_center_cancel (a b : Int) :
 a*b-b*a=0 := by grind

theorem memory_drift_algebra (head tail mean : Int) :
 head-(head-tail+mean)=tail-mean := by omega

theorem compression_identity_decoupling (b e : Int) (h : b=0) :
 b-e= -e := by omega

#print axioms weighted_center_cancel
#print axioms memory_drift_algebra
#print axioms compression_identity_decoupling
