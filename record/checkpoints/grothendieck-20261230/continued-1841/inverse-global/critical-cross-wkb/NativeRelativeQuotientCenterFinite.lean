import Mathlib

theorem relative_quotient_alias_phase (N M q d : ℚ) (hM : M ≠ 0) :
    (N/M)*(d-(N-M)*q)+(N-M)*((N*q-d)/M)=d := by
  field_simp
  ring

theorem relative_quotient_zak_dilation (N M q d : ℚ) (hM : M ≠ 0) :
    d-(N-M)*((N*q-d)/M)=(N/M)*(d-(N-M)*q) := by
  field_simp
  ring

theorem relative_quotient_alias_twist (M K d a : ℤ) :
    d+a*M+a*K=d+a*(M+K) := by ring

theorem relative_quotient_chirp (N M q d : ℚ) (hM : M ≠ 0) :
    N*q^2-(N*q-d)^2/M=-(N-M)*q^2+2*q*d-(d-(N-M)*q)^2/M := by
  field_simp
  ring

theorem relative_quotient_chirp_center (x M : ℚ) (hM : M ≠ 0) :
    -(x^2/M)+(x-M)^2/M= -2*x+M := by
  field_simp
  ring

theorem relative_quotient_sum_winding {n : ℕ} (K M : ℤ)
    (r rp h : Fin n → ℤ)
    (hw : ∀ i, r i-K-rp i=M*h i)
    (hp : (∑i,r i)=(∑i,rp i)) :
    M*(∑i,h i)=-(n:ℤ)*K := by
  classical
  calc
    M*(∑i,h i) = ∑i, M*h i := Finset.mul_sum ..
    _ = ∑i, (r i-K-rp i) := by simp_rw [←hw]
    _ = -(n:ℤ)*K := by simp [Finset.sum_sub_distrib,hp]

#print axioms relative_quotient_alias_phase
#print axioms relative_quotient_zak_dilation
#print axioms relative_quotient_alias_twist
#print axioms relative_quotient_chirp
#print axioms relative_quotient_chirp_center
#print axioms relative_quotient_sum_winding
