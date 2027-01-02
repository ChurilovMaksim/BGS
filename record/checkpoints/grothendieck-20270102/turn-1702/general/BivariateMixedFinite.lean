import Std.Tactic

theorem reflection_denominator (n r m k a b i j : Int) :
  (m+n-a-b)-(n-b)=m-a ∧ (m+n-a-b)-(n-a)=m-b ∧
  (k+r-i-j)-(r-j)=k-i ∧ (k+r-i-j)-(r-i)=k-j := by omega

theorem reflection_both_signs (n r a b i j : Int) :
  (n-b)+(n-a)-n= -(a+b-n) ∧ (r-j)+(r-i)-r= -(i+j-r) := by omega

theorem mixed_forcing (h p u d l l' : Int) (hp : 0≤p) (hd : 1≤d)
    (hu : h+p*d+1≤u) (hl : l+l'=h-p-2+u+d) (hl1 : l≤h) (hl2 : l'≤h) :
    d=1 ∧ u=h+p+1 ∧ l=h ∧ l'=h := by
  have hm : p ≤ p*d := by
    have H := Int.mul_le_mul_of_nonneg_left hd hp
    simpa using H
  have hd1 : d=1 := by omega
  subst d
  simp only [Int.mul_one] at hu
  omega

theorem central_difference (p d h t s : Int) :
    d*(p*t+s)-(p*d+h)*t=d*s-h*t := by
  simp only [Int.mul_add, Int.add_mul, Int.mul_assoc]
  rw [Int.mul_left_comm d p t]
  omega

#print axioms reflection_denominator
#print axioms reflection_both_signs
#print axioms mixed_forcing
#print axioms central_difference
