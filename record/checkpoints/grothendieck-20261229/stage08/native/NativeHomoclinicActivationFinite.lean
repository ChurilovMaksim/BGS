import Std
/-! Exact finite carry recurrences, centered-cell witness, and synchronized union
kernels. These are not a formalization of hyperbolic compactness, the full
activation pressure, the actual physical modulus, or BGS. -/
namespace Bgs.NativeHomoclinicActivation

abbrev V := Int × Int
def add (u v : V) : V := (u.1+v.1,u.2+v.2)
def cat (v : V) : V := (3*v.1-4*v.2, -2*v.1+3*v.2)
def catInv (v : V) : V := (3*v.1+4*v.2,2*v.1+3*v.2)
def evolve (u : V) (c : Nat → V) : Nat → V
| 0 => u
| n+1 => add (cat (evolve u c n)) (c n)

theorem true_inverse (v : V) : catInv (cat v)=v ∧ cat (catInv v)=v := by
  rcases v with ⟨x,y⟩
  constructor <;> apply Prod.ext <;> simp [cat,catInv] <;> omega

theorem cat_linear (u v : V) : cat (add u v)=add (cat u) (cat v) := by
  apply Prod.ext <;> simp [cat,add] <;> omega

theorem add_interleave (u v x y : V) :
    add (add u v) (add x y)=add (add u x) (add v y) := by
  apply Prod.ext <;> simp [add] <;> omega

/-- Pulse superposition is an identity of actual lifted chronologies, before centering. -/
theorem superpose (u v : V) (c d : Nat → V) (n : Nat) :
    evolve (add u v) (fun t => add (c t) (d t)) n=add (evolve u c n) (evolve v d n) := by
  induction n with
  | zero => rfl
  | succ n ih =>
     simp only [evolve, ih, cat_linear, add_interleave]

theorem closed_superposition (u v : V) (c d : Nat → V) (m : Nat)
    (hu : evolve u c m=u) (hv : evolve v d m=v) :
    evolve (add u v) (fun t => add (c t) (d t)) m=add u v := by
  rw [superpose, hu, hv]

/-- The nonzero determinant of the affine cyclic closing matrix kills the
difference of two solutions; this is the exact two-dimensional uniqueness step. -/
theorem affine_closing_unique (a b c d X Y U V p q : Int)
    (det : a*d-b*c ≠ 0) (h1 : a*X+b*Y=p) (h2 : c*X+d*Y=q)
    (h3 : a*U+b*V=p) (h4 : c*U+d*V=q) : X=U ∧ Y=V := by
  have hx : (a*d-b*c)*(X-U)=0 := by
    calc _ = d*(a*X+b*Y)-b*(c*X+d*Y) - (d*(a*U+b*V)-b*(c*U+d*V)) := by grind only
         _ = 0 := by rw [h1,h2,h3,h4]; omega
  have hy : (a*d-b*c)*(Y-V)=0 := by
    calc _ = a*(c*X+d*Y)-c*(a*X+b*Y) - (a*(c*U+d*V)-c*(a*U+b*V)) := by grind only
         _ = 0 := by rw [h1,h2,h3,h4]; omega
  have hx' := (Int.mul_eq_zero.mp hx).resolve_left det
  have hy' := (Int.mul_eq_zero.mp hy).resolve_left det
  omega

/-- A nonzero component of a true centered carry cannot be made from an input
in the inner box: these are precisely the two real integer coordinate formulas. -/
theorem centered_carry_witness (d x y X Y j k : Int) (hd : 0<d)
    (hx : -d < 28*x ∧ 28*x < d) (hy : -d < 28*y ∧ 28*y < d)
    (hX : -d ≤ 2*X ∧ 2*X < d) (hY : -d ≤ 2*Y ∧ 2*Y < d)
    (he : X=3*x-4*y+j*d) (hf : Y= -2*x+3*y+k*d) : j=0 ∧ k=0 := by
  have aux (a : Int) (H : -d<a*d ∧ a*d<d) : a=0 := by
    by_cases hn : a<0
    · have h₁ : a ≤ -1 := by omega
      have hh := Int.mul_le_mul_of_nonneg_right h₁ (Int.le_of_lt hd)
      simp at hh
      omega
    · by_cases hp : 0<a
      · have h₁ : (1:Int) ≤ a := by omega
        have hh := Int.mul_le_mul_of_nonneg_right h₁ (Int.le_of_lt hd)
        simp at hh
        omega
      · omega
  constructor
  · apply aux j; omega
  · apply aux k; omega

/-- Distinct labels are decodable whenever the distinguished pulse exceeds
the total integer-scaled contamination at that site. -/
theorem distinct_pulse_witness (p e d : Int) (he : -p<e)
    (hd : d=p+e) : d≠0 := by omega

/-- The probability of a Boolean union encoded by exact rational arithmetic,
via the product of missed weights. -/
def miss : List Rat → Rat
| [] => 1
| t::xs => (1-t)*miss xs

theorem zero_on_certain (xs : List Rat) (h : (1 : Rat) ∈ xs) : miss xs=0 := by
  induction xs with
  | nil => simp at h
  | cons t xs ih =>
    simp at h
    rcases h with ht | hxs
    · subst t; simp [miss, Rat.sub_self]
    · simp [miss, ih hxs]

theorem union_certain (xs : List Rat) (h : (1 : Rat) ∈ xs) : 1-miss xs=1 := by
  rw [zero_on_certain xs h]; grind only

theorem miss_range (xs : List Rat) (h : ∀ t∈xs, 0≤t ∧ t≤1) :
    0≤miss xs ∧ miss xs≤1 := by
  induction xs with
  | nil => decide
  | cons t xs ih =>
    have H := h t (by simp)
    have T := ih (fun q hq => h q (by simp [hq]))
    simp only [miss]
    have Tt : 0 ≤ 1 - t := (Rat.le_iff_sub_nonneg _ _).mp H.2
    have Ut : 1 - t ≤ (1 : Rat) := by grind only
    constructor
    · exact Rat.mul_nonneg Tt T.1
    · have kk := Rat.mul_le_mul_of_nonneg_right Ut T.1
      rw [Rat.one_mul] at kk
      exact Rat.le_trans kk T.2

def total : List Rat → Rat
| [] => 0
| t::xs => t+total xs

/-- First union bound, without any temporal independence assumption. -/
theorem union_subadditive (xs : List Rat) (h : ∀ t∈xs, 0≤t ∧ t≤1) :
    1-miss xs ≤ total xs := by
  induction xs with
  | nil => simp only [miss, total, Rat.sub_self]; exact Rat.le_refl
  | cons t xs ih =>
    have H := h t (by simp)
    have h' : ∀ q∈xs, 0≤q ∧ q≤1 := fun q hq => h q (by simp [hq])
    have T := miss_range xs h'
    have G := ih h'
    simp only [miss,total]
    have hh := Rat.mul_le_mul_of_nonneg_left T.2 H.1
    rw [Rat.mul_one] at hh
    grind only

theorem cyclic_dense_gap_count (m R j : Nat) (gaps : List Nat)
    (h : gaps.length=j) (hs : gaps.sum=m) (hg : ∀ g∈gaps, g≤R) : m≤j*R := by
  subst j; subst m
  induction gaps with
  | nil => simp
  | cons a xs ih =>
    have A := hg a (by simp)
    have B := ih (fun g hj => hg g (by simp [hj]))
    simp only [List.sum_cons, List.length_cons, Nat.succ_mul]
    omega

#print axioms true_inverse
#print axioms cat_linear
#print axioms add_interleave
#print axioms superpose
#print axioms closed_superposition
#print axioms affine_closing_unique
#print axioms centered_carry_witness
#print axioms distinct_pulse_witness
#print axioms zero_on_certain
#print axioms union_certain
#print axioms miss_range
#print axioms union_subadditive
#print axioms cyclic_dense_gap_count
end Bgs.NativeHomoclinicActivation
