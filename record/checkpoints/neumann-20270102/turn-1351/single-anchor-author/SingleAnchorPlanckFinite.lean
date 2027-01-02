import Std
namespace BGS.SingleAnchorPlanckFinite

/-- 500 times the angular Hessian equals c_z; cosine signs are x,y at the two fixed lines. -/
def hc (x y : Int) : Int :=
  -24500*x+50*((49*x)*(1+x)-(1-x)*x)
  -3*y*((-49*x)*(1-x)+(1+x)*x)
theorem original_hessian_coefficients :
 [hc 1 1,hc 1 (-1),hc (-1) 1,hc (-1) (-1)]=[-19606,-19594,24306,24894] := by decide

theorem winning_trace_order (base change : Int) (h : 0<change) :
 base-change*24894<base-change*24306 ∧ base-change*24306<base-change*(-19594) ∧
 base-change*(-19594)<base-change*(-19606) := by omega

theorem original_schedule (m k t : Nat) (hk : k≤m) (ht : t≥2) (h : m≤2*k+1) :
 2*(k+t)≥m ∧ (k+t)-k=t ∧ k+(m-k+t-1)-m=t-1 := by omega

theorem relative_budget_exponents (t : Nat) (h : t≥2) :
 (t-1)+t=2*t-1 ∧ max 0 (1+t) + max 1 (t-1)=2*t := by omega

def csq (p : Int×Int) := p.1^2+p.2^2
def cmul (a b : Int×Int) : Int×Int := (a.1*b.1-a.2*b.2,a.1*b.2+a.2*b.1)

theorem true_complex_modulus_product (a b : Int×Int) : csq (cmul a b)=csq a*csq b := by
 rcases a with ⟨x,y⟩; rcases b with ⟨u,v⟩
 simp only [cmul,csq];grind

theorem same_anchor_gram_cancels_phase (a b : Int×Int) (h : csq a=1) :
 csq (cmul a b)=csq b := by rw [true_complex_modulus_product,h,Int.one_mul]

theorem signed_aperture_not_constant : csq (1,1)≠csq (2,1) := by decide

/-- Finite extraction of an actual negative raw coefficient from its positive weighted detector. -/
def isum {α} : List α → (α → Int) → Int
 | [], _ => 0
 | x::xs,f => f x+isum xs f

theorem weighted_lower {α} (xs : List α) (w f : α → Int) (c : Int)
 (hw : ∀ x∈xs, 0≤w x) (hf : ∀ x∈xs, c≤f x) :
 c*isum xs w ≤ isum xs (fun x => w x*f x) := by
 induction xs with
 | nil => simp [isum]
 | cons x xs ih =>
   have m : c*w x≤w x*f x := by
    rw [Int.mul_comm c]
    exact Int.mul_le_mul_of_nonneg_left (hf x (by simp)) (hw x (by simp))
   have n := ih (fun y hy => hw y (by simp [hy])) (fun y hy => hf y (by simp [hy]))
   simp only [isum,Int.mul_add]
   omega

theorem negative_raw_witness {α} (xs : List α) (w f : α → Int) (c : Int)
 (hw : ∀ x∈xs, 0≤w x)
 (h : isum xs (fun x => w x*f x)<c*isum xs w) : ∃ x∈xs,f x<c := by
 by_cases hn : ∃ x∈xs,f x<c
 · exact hn
 · have hf : ∀ x∈xs,c≤f x := by
    intro x hx
    by_cases hlt : f x<c
    · exact False.elim (hn ⟨x,hx,hlt⟩)
    · omega
   have hm := weighted_lower xs w f c hw hf
   omega

/-- Elementary first binomial lower bound (denominator cleared) shows that the
 geometric finite-time ratios on distinct expanding multipliers separate. -/
theorem first_binomial (a b n : Nat) :
 b^(n+1)+n*a*b^n≤b*(a+b)^n := by
 induction n with
 | zero => simp
 | succ n ih =>
   have hb := Nat.mul_le_mul_left (a+b) ih
   have h1 : b^(n+1)=b^n*b := by rw [Nat.pow_succ]
   have h2 : b^(n+2)=b^(n+1)*b := by rw [Nat.pow_succ]
   have hp : (a+b)^(n+1)=(a+b)^n*(a+b) := by rw [Nat.pow_succ]
   have he : b^(n+2)+(n+1)*a*b^(n+1) + n*a*a*b^n =
     (a+b)*(b^(n+1)+n*a*b^n) := by grind
   grind

/-- Interval calculus in nonnegative integer multiples of 10^-24. The 112-place
 independently derived transcendental enclosures in the numerical checker imply these looser cells. -/
def D : Nat := 10^24
abbrev Box := Nat×Nat
def un (x : Nat) : Box := (x,x+1)
def ip (u v : Box) : Box := (u.1+v.1,u.2+v.2)
def ims (u v : Box) : Box := (u.1-v.2,u.2-v.1)
def im (u v : Box) : Box := (u.1*v.1/D,(u.2*v.2+D-1)/D)
def ic (n : Nat) (u : Box) : Box := (n*u.1,n*u.2)
def idiv (u : Box) (n : Nat) : Box := (u.1/n,(u.2+n-1)/n)
def powB (u : Box) : Nat → Box | 0 => (D,D) | n+1 => im (powB u n) u
def fact : Nat → Nat | 0 => 1 | n+1 => (n+1)*fact n
def au := un 739198919740116585656522
def ai := un 126826484044322061107201
def bu := un 696923425058675898620788
def bi := un 119573155869050134111639
def freq := un 5205161138274292034212950
def upper := un 171572875253809902396622
def lower := un 29437251522859414379735

def tauTerm (v : Box) (j : Nat) : Box :=
 let k := 2*j+1
 let p := powB (im v freq) (2*j)
 let x := ims (powB au k) (powB ai k)
 let y := ims (powB bu k) (powB bi k)
 idiv (ic 4 (im (im x y) p)) ((fact (2*j))*k*k)

def splitSum (v : Box) : Nat → Box×Box
 | 0 => ((0,0),(0,0))
 | j+1 =>
  let z := splitSum v j
  if j%2=0 then (ip z.1 (tauTerm v j),z.2) else (z.1,ip z.2 (tauTerm v j))

def whole (v : Box) : Box :=
 let s := splitSum v 13
 let j := ims s.1 s.2
 let widened : Box := (j.1-1,j.2+1)
 im (im (powB v 2) (powB widened 2)) upper

/-- The area tail and the nonlinear perturbation support slack cost at most one unit in 10^-24. -/
theorem taylor_tail_margin :
 142*48^26*(10^35 : Nat)<300*100^26*fact 26 := by decide +kernel

theorem certified_lower_endpoint :
 2970567426437*D < (whole lower).1*10^16 ∧
 (whole lower).2*10^16<2970567426439*D := by decide +kernel

theorem certified_upper_endpoint :
 97636495189237*D < (whole upper).1*10^16 ∧
 (whole upper).2*10^16<97636495189239*D := by decide +kernel

theorem positive_uniform_placement :
 25*(2970567426437 : Nat)*10^5>16*45*10^16 := by decide +kernel

theorem nonzero_window_width : (whole lower).2<(whole upper).1 := by decide +kernel

#print axioms original_hessian_coefficients
#print axioms winning_trace_order
#print axioms original_schedule
#print axioms relative_budget_exponents
#print axioms true_complex_modulus_product
#print axioms same_anchor_gram_cancels_phase
#print axioms signed_aperture_not_constant
#print axioms weighted_lower
#print axioms negative_raw_witness
#print axioms first_binomial
#print axioms taylor_tail_margin
#print axioms certified_lower_endpoint
#print axioms certified_upper_endpoint
#print axioms positive_uniform_placement
#print axioms nonzero_window_width
end BGS.SingleAnchorPlanckFinite
