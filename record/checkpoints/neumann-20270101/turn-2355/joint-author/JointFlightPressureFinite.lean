import Std
namespace BGS.JointFlightPressure

/-- Edges ordered x0-y0, x0-y1, x1-y0, x1-y1. Isolated vertices count. -/
def edgeCount (a b c d : Bool) : Int :=
  (if a then 1 else 0)+(if b then 1 else 0)+(if c then 1 else 0)+(if d then 1 else 0)

def graphScore (p u v : Int) (a b c d : Bool) : Int :=
  match a,b,c,d with
  | false,false,false,false => 4*p
  | true,false,false,false | false,true,false,false
  | false,false,true,false | false,false,false,true => 2*p
  | true,false,false,true | false,true,true,false => 0
  | true,true,false,false | true,false,true,false
  | false,true,false,true | false,false,true,true => p+u
  | _,_,_,_ => v

/-- Exact rational homogeneous substitute (clear denominators) for the K₂,₂ four-pressure chord,
with p2=0 and the two convexity constraints p4≥−2p and 2p3≤p4. -/
theorem four_strand_component_chord (p u v : Int) (hlo : -2*p ≤ v)
    (hhi : v ≤ 0) (h3 : 2*u ≤ v) (a b c d : Bool) :
    4*graphScore p u v a b c d ≤ (16-4*edgeCount a b c d)*p + edgeCount a b c d*v := by
  cases a <;> cases b <;> cases c <;> cases d <;>
    simp [graphScore,edgeCount] <;> omega

/-- One edge from each color gives the triple and the singleton, not two pairs. -/
theorem two_color_triple (p u v : Int) (a b : Bool) :
    graphScore p u v a b (!b) (!a) = p+u := by
  cases a <;> cases b <;> rfl

theorem two_strand_omission (r : Nat) (h : r ≤ 2) :
    2*(r-1) ≤ r := by omega

theorem three_strand_omission (r : Nat) (h : r ≤ 3) :
    3*(r-1) ≤ 2*r := by omega

theorem two_known_sum (s x y a b : Int) (h₁ : x+y=s) (h₂ : a+b=s) (h₃ : x=a) : y=b := by omega
theorem three_known_sum (s x y z a b c : Int) (h₁ : x+y+z=s) (h₂ : a+b+c=s)
    (hx : x=a) (hy : y=b) : z=c := by omega

theorem empty_above_three_quarters (g e d b : Int)
    (h₁ : e-b ≤ d) (h₂ : d ≤ g-e+b) (h₃ : 2*e > g+2*b) : False := by omega

theorem exact_extra_interval_overlap (g e d : Nat) (h₁ : e ≤ d) (h₂ : d+e ≤ g) :
    (e-d)+(e-(g-d))=0 := by omega

theorem approximate_overlap_collar (g e d b : Nat) (h₁ : e ≤ d+b)
    (h₂ : d+e ≤ g+b) (h₃ : d ≤ g) :
    (e-d)+(e-(g-d)) ≤ 2*b := by omega

theorem unweighted_vs_multiple (H S : Int) (k : Nat) (h : 2 ≤ k)
    (h₁ : H ≤ 1) (h₂ : -S ≤ k) : H-S ≤ 2*((k:Int)-1)+1 := by omega

/-- Actual native integer matrix telescoping identity for the first nontrivial folded quotient. -/
def cat (w : Int × Int) : Int × Int := (3*w.1+4*w.2,2*w.1+3*w.2)
def sum2 (v w : Int × Int) : Int × Int := (v.1+w.1,v.2+w.2)
def sub2 (v w : Int × Int) : Int × Int := (v.1-w.1,v.2-w.2)
theorem trace_quotient_order_two (x y : Int) :
 sub2 (cat (sum2 (x,y) (cat (x,y)))) (sum2 (x,y) (cat (x,y))) =
 sub2 (cat (cat (x,y))) (x,y) := by
  simp only [cat,sum2,sub2,Prod.mk.injEq]; constructor <;> omega

/-- Exact positive strict-curvature witness for the two-symbol normalized weights 3/5 and 4/5. -/
theorem nonconstant_weight_fixture :
    3^2+4^2=5^2 ∧ (3+4)*(3^3+4^3)>5^4 ∧
    (3+4)^2*(3^4+4^4)>5^6 ∧ 3^4+4^4<5^4 := by decide

#print axioms four_strand_component_chord
#print axioms two_color_triple
#print axioms two_strand_omission
#print axioms three_strand_omission
#print axioms two_known_sum
#print axioms three_known_sum
#print axioms empty_above_three_quarters
#print axioms exact_extra_interval_overlap
#print axioms approximate_overlap_collar
#print axioms unweighted_vs_multiple
#print axioms trace_quotient_order_two
#print axioms nonconstant_weight_fixture
end BGS.JointFlightPressure
