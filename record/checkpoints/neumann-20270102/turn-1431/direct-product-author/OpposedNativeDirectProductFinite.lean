import Std
namespace OpposedNativeDirectProduct
open Lean.Grind

/-- Finite unnormalised nonnegative weights. -/
def scale (a : Nat) (xs : List Nat) := xs.map (fun x=>a*x)
theorem scale_sum (a : Nat) (xs : List Nat) : (scale a xs).sum=a*xs.sum := by
  induction xs with
  | nil => simp [scale]
  | cons x xs ih =>
    change a*x+(scale a xs).sum=a*(x+xs.sum)
    rw [ih,Nat.mul_add]
def rectangle : List Nat → List Nat → List Nat
  | [],_ => []
  | x::xs,ys => scale x ys ++ rectangle xs ys
theorem rectangle_sum (xs ys : List Nat) : (rectangle xs ys).sum=xs.sum*ys.sum := by
  induction xs with
  | nil => simp [rectangle]
  | cons x xs ih =>
    simp only [rectangle,List.sum_append,scale_sum,ih,List.sum_cons,Nat.add_mul]
def array : List (List Nat) → List Nat
  | [] => [1]
  | xs::xss => rectangle xs (array xss)
theorem complete_array_sum (xss : List (List Nat)) :
 (array xss).sum=(xss.map List.sum).prod := by
  induction xss with
  | nil => decide
  | cons x xs ih =>
    simp only [array,rectangle_sum,ih,List.map_cons,List.prod_cons]
inductive PairLE : List Nat → List Nat → Prop
 | nil : PairLE [] []
 | cons {x y : Nat} {xs ys : List Nat} : x≤y → PairLE xs ys → PairLE (x::xs) (y::ys)
theorem componentwise_upper (xs ys : List Nat) (h : PairLE xs ys) :
 xs.prod≤ys.prod := by
  induction h with
  | nil => exact Nat.le_refl _
  | cons h _ ih => exact Nat.mul_le_mul h ih
theorem uniform_product (xs : List Nat) (b : Nat) (h : ∀x∈xs,x≤b) :
 xs.prod≤b^xs.length := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    have hx := h x (by simp)
    have ht : ∀v∈xs,v≤b := by intro v hv; exact h v (by simp [hv])
    simp only [List.prod_cons,List.length_cons,Nat.pow_succ]
    rw [Nat.mul_comm (b^xs.length) b]; exact Nat.mul_le_mul hx (ih ht)
theorem local_square_error (x e : Int) : (x+e)^2 ≤ 2*x^2+2*e^2 := by
  have q := Int.sq_nonneg (x-e)
  have he : 2*x^2+2*e^2=(x+e)^2+(x-e)^2 := by grind
  omega
/-- Absolute-error event compared BEFORE multiplying; losing an additive error only once is generally weaker. -/
theorem local_error_product (a b e f : Nat) :
 (a+e)*(b+f)=a*b+a*f+e*b+e*f := by grind
theorem two_deck_choices_compose {R : Type} [Ring R] (a b c d d' c' : R)
    (hd : d*d'=1) (hc : c*c'=1) :
 a*c*(c'*(d*(d'*b)))=a*b := by
  calc _ = a*(c*c')*(d*d')*b := by grind
       _ = _ := by rw [hc,hd]; grind
/-- Four actual endpoint choices (two coordinates, each with a genuine integer edge). -/
theorem adjacent_deck_menu : (3^2:Nat)^4=6561 := by decide
theorem local_set_implies_same_coarse (x y b n : Nat)
    (h₁ : b*n≤x) (h₂ : x<(b+1)*n) (h₃ : b*n≤y) (h₄ : y<(b+1)*n)
    : x/n=y/n := by
  have hxn : x/n=b := Nat.div_eq_of_lt_le h₁ h₂
  have hyn : y/n=b := Nat.div_eq_of_lt_le h₃ h₄
  omega
theorem conditioning_exceptional (a p m e : Nat) (h : a≤p*m+e)
    (hbad : 2*(p*m)≤a) : p*m≤e := by omega
theorem central_weight (a total cap : Nat) (self : a≤total) (bound : total≤cap) : a≤cap :=
  Nat.le_trans self bound
theorem sphere_polar (x : Int) :
 (x*x-1)^2-(x-1)^2=x*(x+2)*(x-1)^2 := by grind
theorem repeated_label_cannot_decode (p q mass : Nat) (hpq : p+q≤mass)
  (hp : mass<2*p) (hq : mass<2*q) : False := by omega
theorem suffix_inverse_interaction {R : Type} [Ring R] (x xI b a : R)
  (hx : x*xI=1) : a*x*(xI*b)=a*b := by
   calc _ = a*(x*xI)*b := by grind
        _ = _ := by rw [hx]; grind
theorem multiple_interval_occupancy (k m s : Nat) (hm : k≤m) :
 k*s≤m*s := Nat.mul_le_mul_right _ hm
#print axioms scale_sum
#print axioms rectangle_sum
#print axioms complete_array_sum
#print axioms componentwise_upper
#print axioms uniform_product
#print axioms local_square_error
#print axioms local_error_product
#print axioms two_deck_choices_compose
#print axioms adjacent_deck_menu
#print axioms local_set_implies_same_coarse
#print axioms conditioning_exceptional
#print axioms central_weight
#print axioms sphere_polar
#print axioms repeated_label_cannot_decode
#print axioms suffix_inverse_interaction
#print axioms multiple_interval_occupancy
end OpposedNativeDirectProduct
