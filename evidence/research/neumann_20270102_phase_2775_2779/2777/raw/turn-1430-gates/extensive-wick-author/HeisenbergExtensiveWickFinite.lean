import Std
namespace BGS.HeisenbergExtensiveWickFinite

/-- Gaussian integrations by parts: univariate and correlated two-variable centered polynomial moments. -/
def mg (a : Int) : Nat → Int
 | 0 => 1
 | 1 => 0
 | k+2 => (k+1:Int)*a*mg a k

def cross (a b c : Int) : Nat → Nat → Int
 | 0,j => mg b j
 | i+1, 0 => mg a (i+1)
 | 1,j+1 => (j+1:Int)*c*mg b j
 | i+2,j+1 => (i+1:Int)*a*cross a b c i (j+1)+(j+1:Int)*c*cross a b c (i+1) j

theorem second (s : Int) : mg s 2=s := by simp [mg]
theorem fourth (s : Int) : mg s 4=3*s^2 := by simp [mg];grind
theorem sixth (s : Int) : mg s 6=15*s^3 := by simp [mg];grind
theorem eighth (s : Int) : mg s 8=105*s^4 := by simp [mg];grind
theorem odd_moments (s : Int) : mg s 3=0 ∧ mg s 5=0 := by simp [mg]
theorem cubic_square_pair (a b c : Int) :
 cross a b c 3 3=9*a*b*c+6*c^3 := by simp [cross,mg];grind
theorem distinct_fourth_covariance (a b c : Int) :
 cross a b c 4 4-mg a 4*mg b 4=72*a*b*c^2+24*c^4 := by simp [cross,mg];grind
theorem independent_even_centering (a b : Int) : cross a b 0 4 4=mg a 4*mg b 4 := by
 have hp:=distinct_fourth_covariance a b 0;grind

/-- Pairing opposite points exposes exactly which powers of the complex Gaussian shift survive. -/
theorem quartic_shift_reflection (x m : Int) :
 (x+m)^4+(-x+m)^4-2*x^4=2*(6*x^2*m^2+m^4) := by grind
theorem fifth_shift_reflection (x m : Int) :
 (x+m)^5+(-x+m)^5=2*(5*x^4*m+10*x^2*m^3+m^5) := by grind
theorem fourth_wick_shift (s m : Int) :
 6*(mg s 2)*m^2+m^4=6*s*m^2+m^4 := by simp [mg]
theorem fifth_wick_shift (s m : Int) :
 5*mg s 4*m+10*mg s 2*m^3+m^5=15*s^2*m+10*s*m^3+m^5 := by simp [mg];grind
theorem missing_two_shifts_is_detected : 6*(2:Int)*3^2+3^4 ≠ 6*2*3+3^4 := by decide

/-- Unrectified vs Jacobian-rectified scalar coefficient, B=1 and 2π absorbed in the variables. -/
theorem wick_phase_rectification (g h t v : Int) :
 (12*g*t+36*h-4*t*t)+(15*t*t+9*v)+4*(3*g+t)^2=
 36*h+36*g*g+36*g*t+9*v+15*t*t := by grind
theorem phi4_t_contract (qb tq : Int) (h : tq=6*qb) : -qb+tq=5*qb := by omega
theorem log_first_connected (logP wickL mult : Int) :
 2*(logP*mult)+wickL*mult=(2*logP+wickL)*mult := by grind
theorem linear_phase_product_not_first_taylor (z : Int) :
 (1+z)*(1+z)-(1+2*z)=z*z := by grind
def prodc (z w : Int×Int) := (z.1*w.1-z.2*w.2,z.1*w.2+z.2*w.1)
def cj (z : Int×Int) := (z.1,-z.2)
theorem rotated_second : prodc (1,-1) (1,-1)=(0,-2) := by decide
theorem rotated_fourth : prodc (0,-2) (0,-2)=(-4,0) := by decide
theorem rotated_sixth : prodc (-4,0) (0,-2)=(0,8) := by decide
theorem real_signed_transport_symbol (x y u v : Int) :
 cj (prodc (x,y) (u,v))=prodc (cj (x,y)) (cj (u,v)) := by simp only [cj,prodc];grind
theorem imaginary_transport_coefficient (x y : Int) (h : cj (x,y)=(-x,-y)) :
 x=0 := by have hp:=congrArg Prod.fst h;simp [cj] at hp;omega

/-- Exact recursion for the total positive cost of all nonempty bad sets. -/
def badTotal (a b : Int) (n : Nat) := (a+b)^n-a^n
theorem bad_zero (a b : Int) : badTotal a b 0=0 := by simp [badTotal]
theorem bad_step (a b : Int) (n : Nat) :
 badTotal a b (n+1)=(a+b)*badTotal a b n+a^n*b := by simp only [badTotal,Int.pow_succ];grind
theorem heisenberg_size_scaling (d n cap k : Nat) (h:d≤cap*n) : d*k≤(cap*n)*k :=
 Nat.mul_le_mul_right k h
#print axioms second
#print axioms fourth
#print axioms sixth
#print axioms eighth
#print axioms odd_moments
#print axioms cubic_square_pair
#print axioms distinct_fourth_covariance
#print axioms independent_even_centering
#print axioms quartic_shift_reflection
#print axioms fifth_shift_reflection
#print axioms fourth_wick_shift
#print axioms fifth_wick_shift
#print axioms missing_two_shifts_is_detected
#print axioms wick_phase_rectification
#print axioms phi4_t_contract
#print axioms log_first_connected
#print axioms linear_phase_product_not_first_taylor
#print axioms rotated_second
#print axioms rotated_fourth
#print axioms rotated_sixth
#print axioms real_signed_transport_symbol
#print axioms imaginary_transport_coefficient
#print axioms bad_zero
#print axioms bad_step
#print axioms heisenberg_size_scaling
end BGS.HeisenbergExtensiveWickFinite
