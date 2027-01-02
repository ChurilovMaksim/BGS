import Std.Tactic

-- Integer polygon shoelace cancellation. The actual physical line-bundle
-- covariance and nonlinear chart are analytical inputs, not formalized here.
def wedge (x y : Int × Int) : Int := x.1*y.2-x.2*y.1

theorem ribbon_shoelace (u s us ss : Int) :
  wedge (0,0) (u,0) + wedge (u,0) (u,ss) +
  wedge (u,ss) (us,ss) + wedge (us,ss) (0,ss) +
  wedge (0,ss) (0,s) + wedge (0,s) (0,0) = u*ss+u*ss := by
  simp [wedge, Int.mul_comm]
  omega

-- For any scalar parameters satisfying the exact cut relations, transports
-- to the two endpoints have the required remaining segment lengths.
theorem cut_relation (q u s us ss : Int) (hu : us-q*us=u) (hs : ss-q*ss=s) :
    us-u=q*us ∧ ss-s=q*ss := by omega

#print axioms ribbon_shoelace
#print axioms cut_relation
