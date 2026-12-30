import Lean
/-! Exact finite ordering, Taylor/Legendre algebra and frozen-block identities.
No asymptotic quantum statement is presented as formalized. -/
namespace Bgs.NativeFixedKickCentralModerate

def score (t : Int) : List Int → Int
 | [] => 0
 | x :: xs => x-t+score t xs

def stop (t : Int) : List Int → Int
 | [] => 0
 | x :: xs => max (x-t) 0 + stop t xs

theorem stop_append (t : Int) (a b : List Int) : stop t (a++b)=stop t a+stop t b := by
 induction a with
 | nil => simp [stop]
 | cons x a ih => simp only [List.cons_append,stop]; rw [ih]; omega

theorem stop_high (t : Int) (a : List Int) (h : ∀ x∈a, t≤x) : stop t a=score t a := by
 induction a with
 | nil => rfl
 | cons x xs ih =>
   have h1:=h x (by simp)
   have h2:=ih (fun u hu => h u (by simp [hu]))
   simp only [stop,score]; rw [h2,Int.max_eq_left (by omega)]

theorem stop_low (t : Int) (a : List Int) (h : ∀ x∈a, x≤t) : stop t a=0 := by
 induction a with
 | nil => rfl
 | cons x xs ih =>
   have h1:=h x (by simp)
   have h2:=ih (fun u hu => h u (by simp [hu]))
   simp only [stop]; rw [h2,Int.max_eq_right (by omega),Int.add_zero]

theorem stop_leader (t : Int) (a : List Int) : score t a≤stop t a := by
 induction a with
 | nil => simp [score,stop]
 | cons x xs ih =>
   simp only [score,stop]
   have hh : x-t≤max (x-t) 0 := Int.le_max_left _ _
   omega

theorem stop_nonnegative (t : Int) (a : List Int) : 0≤stop t a := by
 induction a with
 | nil => simp [stop]
 | cons x xs ih =>
   simp only [stop]
   have hh : 0≤max (x-t) 0 := Int.le_max_right _ _
   omega

/-- At the x-cut attaining the stop loss, one matching prefix comparison suffices. -/
theorem weak_majorization_stop (t : Int) (xhi xlo yhi ylo : List Int)
 (hx : ∀ a∈xhi, t≤a) (hl : ∀ a∈xlo,a≤t)
 (hh : score t xhi≤score t yhi) : stop t (xhi++xlo)≤stop t (yhi++ylo) := by
 rw [stop_append,stop_append,stop_high t xhi hx,stop_low t xlo hl]
 have h₁:=stop_leader t yhi
 have h₂:=stop_nonnegative t ylo
 omega

theorem scaled_fourier_register (t delta x s eta : Rat)
 (h : s=t*delta) : s*(delta*x)+eta*x=t*delta*delta*x+eta*x := by grind

theorem paired_variance (st s v : Rat) (h : st=s*2) : (st*st*v+st*st*v)/4=2*s*s*v := by grind

theorem two_shore_legendre (x s v : Rat) (h : x=4*v*s) :
 8*v*(2*v*s*s-s*x) = -(x*x) := by grind

theorem one_clock_legendre (x s v : Rat) (h : x=2*v*s) :
 4*v*(v*s*s-s*x) = -(x*x) := by grind

theorem dyadic_speed (t delta : Rat) : t*(2*delta)*(2*delta)=4*(t*delta*delta) := by grind

theorem freeze_inverse_identity (m n a b : Rat) (hm : m*a=1) (hn : n*b=1) :
 a-b=(n-m)*a*b := by grind

end Bgs.NativeFixedKickCentralModerate
#print axioms Bgs.NativeFixedKickCentralModerate.stop_append
#print axioms Bgs.NativeFixedKickCentralModerate.stop_high
#print axioms Bgs.NativeFixedKickCentralModerate.stop_low
#print axioms Bgs.NativeFixedKickCentralModerate.stop_leader
#print axioms Bgs.NativeFixedKickCentralModerate.stop_nonnegative
#print axioms Bgs.NativeFixedKickCentralModerate.weak_majorization_stop
#print axioms Bgs.NativeFixedKickCentralModerate.scaled_fourier_register
#print axioms Bgs.NativeFixedKickCentralModerate.paired_variance
#print axioms Bgs.NativeFixedKickCentralModerate.two_shore_legendre
#print axioms Bgs.NativeFixedKickCentralModerate.one_clock_legendre
#print axioms Bgs.NativeFixedKickCentralModerate.dyadic_speed
#print axioms Bgs.NativeFixedKickCentralModerate.freeze_inverse_identity
