import Lean

/-! Finite pressure-proof interfaces, notably Harris positive association on
a complete nonidentically weighted cube. No real Ruelle theorem is asserted. -/
namespace Bgs.NativeW6ExcursionPressureFinite

abbrev Obs := List Bool → Rat

def mean : List Rat → Obs → Rat
 | [],f => f []
 | p::ps,f => (1-p)*mean ps (fun b => f (false::b)) + p*mean ps (fun b => f (true::b))

def probs : List Rat → Prop
 | [] => True
 | p::ps => 0≤p ∧ p≤1 ∧ probs ps

def down : Nat → Obs → Prop
 | 0,_ => True
 | n+1,f => (∀ b, f (true::b)≤f (false::b)) ∧ down n (fun b=>f (false::b)) ∧ down n (fun b=>f (true::b))

theorem meanMonotone (ps : List Rat) (hp : probs ps) (f g : Obs)
    (h : ∀v, f v≤g v) : mean ps f≤mean ps g := by
  induction ps generalizing f g with
  | nil => exact h []
  | cons p ps ih =>
    obtain ⟨hl,hu,rest⟩ := hp
    have H := Rat.mul_le_mul_of_nonneg_left
      (ih rest (fun v=>f (false::v)) (fun v=>g (false::v)) (fun v=>h (false::v)))
      (by grind : (0:Rat)≤1-p)
    have J := Rat.mul_le_mul_of_nonneg_left
      (ih rest (fun v=>f (true::v)) (fun v=>g (true::v)) (fun v=>h (true::v))) hl
    simp only [mean]
    grind

theorem twoPointCovariance (p a b c d : Rat) :
    (1-p)*a*c+p*b*d-((1-p)*a+p*b)*((1-p)*c+p*d) =
    (p*(1-p))*((a-b)*(c-d)) := by grind

theorem conditionalHarris (p a b c d u v : Rat) (hp : 0≤p) (hq : p≤1)
    (hb : b≤a) (hd : d≤c) (hu : a*c≤u) (hv : b*d≤v) :
    ((1-p)*a+p*b)*((1-p)*c+p*d)≤(1-p)*u+p*v := by
  have K := Rat.mul_nonneg (Rat.mul_nonneg hp (by grind : (0:Rat)≤1-p))
    (Rat.mul_nonneg (by grind : (0:Rat)≤a-b) (by grind : (0:Rat)≤c-d))
  have D := twoPointCovariance p a b c d
  have U := Rat.mul_le_mul_of_nonneg_left hu (by grind : (0:Rat)≤1-p)
  have V := Rat.mul_le_mul_of_nonneg_left hv hp
  grind

/-- Full multivariate covariance inequality, not independence of the pair
avoidance indicators. Each coordinate may have a different birth probability. -/
theorem harrisCube (ps : List Rat) (hp : probs ps) (f g : Obs)
    (hf : down ps.length f) (hg : down ps.length g) :
    mean ps f*mean ps g ≤ mean ps (fun x=> f x*g x) := by
  induction ps generalizing f g with
  | nil => grind [mean]
  | cons p ps ih =>
    obtain ⟨hl,hu,rest⟩ := hp
    obtain ⟨fx,fl,fr⟩ := hf
    obtain ⟨gx,gl,gr⟩ := hg
    apply conditionalHarris p _ _ _ _ _ _ hl hu
    · exact meanMonotone ps rest _ _ fx
    · exact meanMonotone ps rest _ _ gx
    · exact ih rest _ _ fl gl
    · exact ih rest _ _ fr gr

theorem pressureSecantCost (h err e : Rat)
    (upper : h*e≤h*h*err+err*h*h) : h*e≤2*h*h*err := by grind

/-- A fixed normalized two-state positive transfer matrix has true fixed-
point sum at clock two, not merely the square of a one-point total. -/
theorem traceSquareClosed (a b c d : Rat) :
    (a*a+b*c)+(c*b+d*d)=(a+d)^2-2*(a*d-b*c) := by grind

#print axioms meanMonotone
#print axioms twoPointCovariance
#print axioms conditionalHarris
#print axioms harrisCube
#print axioms pressureSecantCost
#print axioms traceSquareClosed
end Bgs.NativeW6ExcursionPressureFinite
