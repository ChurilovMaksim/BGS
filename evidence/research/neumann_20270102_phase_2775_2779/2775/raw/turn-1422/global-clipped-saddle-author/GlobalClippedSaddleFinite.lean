import Std
namespace BGS.GlobalClippedSaddleFinite

def q8 (x y : Int) : Int := -(3*x*x-2*x*y+3*y*y)
def coarse (a k : Int) : Int := 3*a+4*k
def shiftConst (a k : Int) : Int := -(3*a*a+8*a*k+6*k*k)

/-- In eight-times-action units the entire local shifted quadratic differs only
 by integral affine terms. No quotient by 2 is deferred after the local step. -/
theorem four_branch_odd_seam (x y a k : Int) :
 q8 (x+a) (y+coarse a k)-q8 x y
   =8*(k*x+(-2*a-3*k)*y+shiftConst a k) := by
 simp only [q8,coarse,shiftConst];grind

theorem dual_vertex_relabel (relabelOut nextIn n x m : Int) :
 8*(relabelOut*x+nextIn*x)-8*(n+relabelOut+nextIn)*(x+m)+8*n*x
 = -8*(n+relabelOut+nextIn)*m := by grind

theorem compatible_four_branch_residue (a b r k rp : Int)
 (h : b+rp-r=3*a+4*k) : (rp-(r-b+3*a))%4=0 := by omega
theorem reversible_seam_class (x k h : Int) (hx : x+k=x+h) : k=h := by omega

theorem clip_cross_forward (x y u v : Int) (h : x≤y) (hf : u≤v) :
 x*v+y*u≤x*u+y*v := by
 have hp : 0≤(y-x)*(v-u) := Int.mul_nonneg (by omega) (by omega)
 grind
theorem clip_cross_pair (x y u v : Int) (mono : (x≤y∧u≤v)∨(y≤x∧v≤u)) :
 x*v+y*u≤x*u+y*v := by
 rcases mono with hh|hh
 · exact clip_cross_forward x y u v hh.1 hh.2
 · have h:=clip_cross_forward y x v u hh.1 hh.2;omega

/-- Clip inequality plus a nonnegative edge weight gives global diagonal
 coercivity one adjacency at a time, independently of other branches. -/
theorem weighted_clip_edge (a b w s t : Int) (hw : 0≤w) (hm : s≤t) :
 a+b-w*t ≤ a+b-w*s := by
 have p:=Int.mul_le_mul_of_nonneg_left hm hw;omega

theorem duplicate_coordinate_edge (a e q : Int) :
 a*q*q-2*q*q+e*q*q=(a+e-2)*q*q := by grind
theorem two_edge_repeated_direction (a b c d x y : Int) :
 (a*x*x-2*x*y+b*y*y)+(c*y*y-2*y*x+d*x*x)
 =(a+d)*x*x+(b+c)*y*y-4*x*y := by grind

def times (z w : Int×Int) : Int×Int := (z.1*w.1-z.2*w.2,z.1*w.2+z.2*w.1)
theorem exact_core_quarter_rotation : times (1,-1) (1,-1)=(0,-2) := by decide
theorem wrong_contour_reverses_damping : times (1,1) (1,1)=(0,2) := by decide

def cubic (a b c d x y : Int) : Int := a*x^3+b*x^2*y+c*x*y^2+d*y^3
theorem complete_mixed_cubic_odd (a b c d x y : Int) :
 cubic a b c d (-x) (-y)+cubic a b c d x y=0 := by
 simp only [cubic];grind
theorem centered_weight_kills_odd_pair (weight x y : Int) (ho : x = -y) :
 weight*x+weight*y=0 := by grind

theorem mixed_square_bound (x y : Int) : 2*x*y≤x*x+y*y := by
 by_cases h : y≤x
 · have hp : 0≤(x-y)*(x-y) := Int.mul_nonneg (by omega) (by omega)
   grind
 · have hp : 0≤(y-x)*(y-x) := Int.mul_nonneg (by omega) (by omega)
   grind
theorem entropy_tail_and_cubic_window (years gamma scale : Nat)
 (far : years+2*gamma≤scale) (core : years+scale≤3*gamma) : 5*years≤scale := by omega
theorem exact_window_crossover (t : Nat) :
 t+2*(2*t)=5*t ∧ t+5*t=3*(2*t) := by omega
theorem cannot_extend_by_ignore_one_boundary :
 ¬(21+2*(40:Nat)≤100 ∧ 21+100≤3*40) := by decide
theorem square_trace_difference (x y : Int) : x*x-y*y=(x-y)*(x+y) := by grind

#print axioms four_branch_odd_seam
#print axioms dual_vertex_relabel
#print axioms compatible_four_branch_residue
#print axioms reversible_seam_class
#print axioms clip_cross_forward
#print axioms clip_cross_pair
#print axioms weighted_clip_edge
#print axioms duplicate_coordinate_edge
#print axioms two_edge_repeated_direction
#print axioms exact_core_quarter_rotation
#print axioms wrong_contour_reverses_damping
#print axioms complete_mixed_cubic_odd
#print axioms centered_weight_kills_odd_pair
#print axioms mixed_square_bound
#print axioms entropy_tail_and_cubic_window
#print axioms exact_window_crossover
#print axioms cannot_extend_by_ignore_one_boundary
#print axioms square_trace_difference
end BGS.GlobalClippedSaddleFinite
