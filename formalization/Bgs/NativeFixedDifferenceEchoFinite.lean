import Mathlib

theorem echo_signed_sample_half (N M j d l : ℚ)
    (hN : N ≠ 0) (hM : M ≠ 0) :
    j/N+((N-M)*(j/N)-d-l/2)/M=(j-d-l/2)/M := by
  field_simp [hN,hM]
  ring

theorem echo_generator_first_order (N M q d l u : ℚ) :
    N-M+u*l/2-u*((N-M)*q-d-l/2)=(N-M)+u*(d+l-(N-M)*q) := by ring

theorem echo_chirp_phase (N M q d : ℚ) (hM : M ≠ 0) :
    N*q^2-(N*q-d)^2/M=-(N/M)*(N-M)*q^2+2*(N/M)*q*d-d^2/M := by
  field_simp
  ring

theorem echo_fourier_pair_phase (N M q p d e : ℚ) (hM : M ≠ 0) :
    N*q*p-(N*q-d)*(N*p-e)/M=-(N/M)*(N-M)*q*p+(N/M)*(q*e+p*d)-d*e/M := by
  field_simp
  ring

theorem echo_compact_translation_phase (N M q d l : ℚ) (hN : N ≠ 0) (hM : M ≠ 0) :
    q+l/(2*N)-(N*q-d)/M-l/(2*M)=(d-(N-M)*q-(N-M)*l/(2*N))/M := by
  field_simp [hN,hM]
  ring

theorem echo_relative_residue (N M j k : ℤ) :
    M*j-N*k=N*(j-k)-(N-M)*j := by ring

theorem echo_section_twist (N M j d : ℤ) :
    (j+N)-(d+N-M)=j-d+M := by ring

theorem echo_bare_word :
    -((!![1, 0; 2, 1] : Matrix (Fin 2) (Fin 2) ℤ) *
      (!![1, -2; 0, 1] : Matrix (Fin 2) (Fin 2) ℤ) *
      (!![1, 0; 2, 1] : Matrix (Fin 2) (Fin 2) ℤ)) = !![3, 2; 4, 3] := by
  ext i j
  fin_cases i <;> fin_cases j <;> decide

theorem echo_bare_connection_gradient (q p : ℝ) :
    -(3*q-4*p)*(-2) = 6*q-8*p ∧
    -(3*q-4*p)*3+q = -8*q+12*p := by constructor <;> ring

theorem echo_radial_scalar_bound (r c : ℝ) (hr : 0 ≤ r) (hc : c ≤ 1) :
    (r-1)^2 ≤ r^2+1-2*r*c := by
  nlinarith [mul_nonneg hr (sub_nonneg.mpr hc)]

theorem echo_shifted_fejer_weight (T j : ℝ) (hT : 0 < T) (hj : j ≤ T) :
    (1:ℝ)/2 ≤ 1-j/(2*T) := by
  have hh : j/(2*T) ≤ 1/2 := by
    apply (div_le_iff₀ (by positivity : 0 < 2*T)).2
    linarith
  linarith

#print axioms echo_signed_sample_half
#print axioms echo_generator_first_order
#print axioms echo_chirp_phase
#print axioms echo_fourier_pair_phase
#print axioms echo_compact_translation_phase
#print axioms echo_relative_residue
#print axioms echo_section_twist
#print axioms echo_bare_word
#print axioms echo_bare_connection_gradient
#print axioms echo_radial_scalar_bound
#print axioms echo_shifted_fejer_weight
