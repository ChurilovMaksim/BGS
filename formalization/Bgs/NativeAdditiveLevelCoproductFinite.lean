import Mathlib

theorem weighted_triple_center_relative (n m p : ℚ) :
    n*m+m*(-n)=0 ∧
    n*p+m*p+p*(-(n+m))=0 ∧
    n*m*p+m*(-n)*p=0 ∧
    n*m^2+m*n^2=n*m*(n+m) ∧
    n*p^2+m*p^2+p*(n+m)^2=(n+m)*p*(n+m+p) := by
  constructor
  · ring
  constructor
  · ring
  constructor
  · ring
  constructor <;> ring

theorem weighted_pair_inverse_metric (n m : ℚ)
    (hn:n≠0) (hm:m≠0) (h:n+m≠0) :
    1/(n+m)+m^2/(n*m*(n+m))=1/n ∧
    1/(n+m)+n^2/(n*m*(n+m))=1/m ∧
    1/(n+m)-n*m/(n*m*(n+m))=0 := by
  constructor
  · field_simp
  constructor <;> field_simp <;> ring

theorem odd_pair_relative_level_even (a b : ℕ) :
    Even ((2*a+1)*(2*b+1)*((2*a+1)+(2*b+1))) := by
  refine ⟨(2*a+1)*(2*b+1)*(a+b+1), ?_⟩
  ring

theorem triple_grid_shift_copy_one (k0 k1 k2 l : ℚ) :
    (k0+l)/3+(k1+l)/2+(k2+l)/6=k0/3+k1/2+k2/6+l ∧
    (k0+l)/3-(k1+l)/2+(k2+l)/6=k0/3-k1/2+k2/6 ∧
    (k0+l)/3-(k2+l)/3=k0/3-k2/3 := by
  constructor
  · ring
  constructor <;> ring

theorem triple_grid_shift_copy_two (k0 k1 k2 l : ℚ) :
    (k0+l)/3+(k1-l)/2+(k2+l)/6=k0/3+k1/2+k2/6 ∧
    (k0+l)/3-(k1-l)/2+(k2+l)/6=k0/3-k1/2+k2/6+l ∧
    (k0+l)/3-(k2+l)/3=k0/3-k2/3 := by
  constructor
  · ring
  constructor <;> ring

theorem triple_grid_shift_copy_three (k0 k1 k2 l : ℚ) :
    (k0+l)/3+k1/2+(k2-2*l)/6=k0/3+k1/2+k2/6 ∧
    (k0+l)/3-k1/2+(k2-2*l)/6=k0/3-k1/2+k2/6 ∧
    (k0+l)/3-(k2-2*l)/3=k0/3-k2/3+l := by
  constructor
  · ring
  constructor <;> ring

theorem triple_center_phase (k0 k1 k2 k l : ℚ) :
    k*((k0+l/2)/3+(k1+l/2)/2+(k2+l/2)/6)=
    k*(k0/3+k1/2+k2/6+l/2) := by ring

theorem triple_valid_criterion (k0 k1 k2 : ℤ) :
    ((6 ∣ 2*k0+3*k1+k2) ∧ (6 ∣ 2*k0-3*k1+k2) ∧ (6 ∣ 2*k0-2*k2)) ↔
       ∃ t:ℤ, k2=k0+3*t ∧ (2∣k0+k1+t) := by
  constructor
  · rintro ⟨⟨u,hu⟩,⟨v,hv⟩,⟨w,hw⟩⟩
    refine ⟨-w, ?_, ?_⟩
    · omega
    · refine ⟨u, ?_⟩
      omega
  · rintro ⟨t,ht,⟨u,hu⟩⟩
    refine ⟨⟨u,?_⟩,⟨u-k1,?_⟩,⟨-t,?_⟩⟩ <;> omega

theorem center_mixed_impossible (k0 k2 : ℤ) (h:3∣k2-k0) :
    (¬3∣k2-(k0+1)) ∧ (¬3∣k2-(k0-1)) := by omega

theorem equal_triple_det_dimension (n : ℕ) :
    (3*n)*(2*n)*(6*n)=6^2*n^3 := by ring

#print axioms weighted_triple_center_relative
#print axioms weighted_pair_inverse_metric
#print axioms odd_pair_relative_level_even
#print axioms triple_grid_shift_copy_one
#print axioms triple_grid_shift_copy_two
#print axioms triple_grid_shift_copy_three
#print axioms triple_center_phase
#print axioms triple_valid_criterion
#print axioms center_mixed_impossible
#print axioms equal_triple_det_dimension
