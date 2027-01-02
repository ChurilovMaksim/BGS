import Std
namespace LiteralLogWindow
open Lean.Grind
abbrev V:=Int × Int
def H (s:V):V:=(3*s.1+2*s.2,4*s.1+3*s.2)
def addV (s t:V):V:=(s.1+t.1,s.2+t.2)
def mulV (u:Int) (s:V):V:=(u*s.1,u*s.2)
def hplus (s:V) := addV (H s) s
/-- The actual H = L^{-T} in the ordinary Bloch register. -/
theorem true_even_two (s:V):addV (H (H s)) s = mulV 6 (H s) := by cases s; simp [addV,mulV,H];grind
/-- The true odd anti-grid has the different, determinant-eight factor H+I. -/
theorem true_odd_three (s:V):addV (H (H (H s))) s=mulV 5 (H (hplus s)) := by cases s;simp [addV,mulV,H,hplus];grind
theorem anti_not_periodic_det : (4:Int)*4-2*4=8 ∧ (2:Int)*2-2*4 = -4 := by decide
/-- Propagate the integer odd square-grid factor recurrence without division in a floating field. -/
theorem integer_odd_step (v w v' w' c₁ c₂ t:Int)
    (hv:v=c₁*t) (hw:w=c₂*t) (hv':v'=6*v-w) (hw':w'=6*c₁-c₂) : v'=w'*t := by rw [hv',hw',hv,hw]; grind
/-- The two coordinate counting errors generate four boundary strips, not the inverse of the area. -/
theorem rectangle_difference (a b e f:Int) : (a+e)*(b+f)-a*b=a*f+b*e+e*f := by grind
theorem positive_mesh_rectangle (a b : Nat) (ha : 1≤a) (hb : 1≤b):0<a*b := by exact Nat.mul_pos (by omega) (by omega)
/-- Compression and exact scalar restoration do not multiply the additive N^4 trace loss twice. -/
theorem unnormalize_swap (physical other:Int): (physical-1)-(other-1)=physical-other := by grind
/-- At fixed r joint independence of the two arcs is not needed: this is only error arithmetic. -/
theorem first_fixed_twirl (logN logC sigma r:Int) (h: r*(sigma*logN-logC)≥4*logN) :
   logN+r*(logC-sigma*logN)≤ -3*logN := by
  have t:r*(logC-sigma*logN)= -(r*(sigma*logN-logC)) := by grind
  rw [t];omega
/-- Window erosion and squared-trace approximation are both additive for a true event in [0,1]. -/
theorem conditional_event_budget (old shifted probe boundary physical:Int)
 (h:old≤shifted+boundary) (h1:shifted≤probe+physical):old≤probe+boundary+physical := by omega
/-- A nonempty rectangle with large lower mesh count remains nonempty after spending the endpoint budget. -/
theorem count_guard (n d loss:Nat) (hn:10*d≤n) (hd:0<d) (h:loss≤2*d): 0<n-loss := by omega
/-- Both genuine g-by-g-grid minima work after taking their smaller width. -/
theorem two_coordinate_floor (a b w : Nat) (ha:w≤a) (hb:w≤b) (h:10≤w) : 10≤a ∧ 10≤b := by omega
/-- Exact valuation catalogue: in these clocks q_h=1 precisely for the two real band multipliers. -/
theorem elementary_scalar_band (j:Nat): (205≤40*j ∧ 40*j≤287) ↔ j=6 ∨ j=7 := by omega
/-- The elementary two-part overlap upper bound on a partition by actual bare denominator. -/
theorem split_overlap (a b c d f g : Nat) (ha:a≤f) (hb:b≤g) (hf:f≤c) (hg:g≤d): a+b≤c+d := by omega
/-- Dropping the min in an overlap estimate cannot bound total physical mass. -/
theorem unnormalized_warning : min (1:Nat) 100≤1 ∧ ¬100≤1 := by decide
#print axioms true_even_two
#print axioms true_odd_three
#print axioms first_fixed_twirl
#print axioms conditional_event_budget
#print axioms elementary_scalar_band
end LiteralLogWindow
