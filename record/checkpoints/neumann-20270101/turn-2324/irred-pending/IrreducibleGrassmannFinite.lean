import Std
namespace IrredGrassmann

/-- Two distinct fixed shifts cannot both be divisible by a growing power
greater than their absolute difference. Uses no primality or decision oracle. -/
theorem separated_shift_sieve (x a b P : Nat) (hab : a<b) (hsize : b-a<P)
    (ha : P∣x+a) (hb : P∣x+b) : False := by
  have hd : P∣b-a := by
    simpa only [Nat.add_sub_add_left] using (Nat.dvd_sub hb ha)
  have he := Nat.le_of_dvd (show 0<b-a by omega) hd
  omega
theorem largest_mixed_shift (a b : Int) (ha : a>0) (hb : b>0) :
    a-1 < a+b-1 ∧ b-1 < a+b-1 := by omega
theorem largest_mixed_unique (a b a' b' i j : Int)
    (h1 : a'≤a) (h2 : b'≤b) (h5 : 2<i+j) :
    a'+b'+1-i-j < a+b-1 := by omega
theorem symplectic_two_contents (h u : Int) (hu : u≤h) :
    2-2*h < 3-h-u := by omega
theorem symplectic_column (h : Int) (h0 : 2≤h) : 2-2*h < 1 := by omega
theorem orthogonal_two_contents (a b : Int) (hb : b≤a) :
    a+b-3 < 2*a-2 := by omega
theorem orthogonal_row (a : Int) (ha : 2≤a) : -1 < 2*a-2 := by omega

def ternary (j : Int) : Prop := -1≤j ∧ j≤1
theorem both_extremes_force_zero (offset : Int)
    (h1 : ternary (offset-1)) (h2 : ternary (offset+1)) : offset=0 := by
  rcases h1 with ⟨hl,hu⟩
  rcases h2 with ⟨hl',hu'⟩
  omega
theorem nonzero_offset_escapes (offset : Int) (hn : offset≠0) :
    ¬(ternary (offset-1) ∧ ternary (offset+1)) := by
  rintro ⟨h1,h2⟩
  exact hn (both_extremes_force_zero offset h1 h2)
theorem small_even_mass_guard : 2*1<41 ∧ (41-1)/2=20 := by decide
theorem skew_sector_strictly_smaller (d : Nat) (h : 2≤d) :
    d*(d-1)<2*(d*d-1) := by
  have h1 : d*(d-1)≤d*d := Nat.mul_le_mul_left d (Nat.sub_le d 1)
  have h2 : 4≤d*d := Nat.mul_le_mul h h
  omega
theorem literal_distinct_sites : 4*(41*41-1)<41^4-1 := by decide
theorem compact_small_rank_exception : 41^3=68921 := by decide
theorem lost_null_not_ignored : 41*(41-1)/2=820 ∧ 41^2-1=1680 := by decide
#print axioms separated_shift_sieve
#print axioms largest_mixed_shift
#print axioms largest_mixed_unique
#print axioms symplectic_two_contents
#print axioms symplectic_column
#print axioms orthogonal_two_contents
#print axioms orthogonal_row
#print axioms both_extremes_force_zero
#print axioms nonzero_offset_escapes
#print axioms small_even_mass_guard
#print axioms skew_sector_strictly_smaller
#print axioms literal_distinct_sites
#print axioms compact_small_rank_exception
#print axioms lost_null_not_ignored
end IrredGrassmann
