import Mathlib

theorem center_fourier_twisted_phase (N M j k jp kp a b : ℚ)
    (hN : N ≠ 0) (hM : M ≠ 0) :
    (((j-k)-(N-M)*(k+a)/M)*(jp+b)/N + (jp-kp)*(k+a)/M)
     = (j+a)*(jp+b)/N-(k+a)*(kp+b)/M := by
  field_simp [hN,hM]
  ring

theorem center_chirp_twisted_alias (M k a t c : ℚ) (hM : M ≠ 0) :
    c/2*(-(k+a-t*M)^2/M+(k+a)^2/M)=c*t*(k+a)-c*M*t^2/2 := by
  field_simp
  ring

theorem center_first_weyl_wrap (N M j k l h t : ℤ) :
    j-k+t*M+l-h*(N-M)=(j+l-h*N)-k+(t+h)*M := by ring

theorem center_second_weyl_wrap (M j k l g t : ℤ) :
    j-k+t*M+l=j-(k-l-g*M)+(t-g)*M := by ring

theorem center_hyperbolic_base_word :
    let J : Matrix (Fin 2) (Fin 2) ℤ := !![0,-1;1,0]
    let Ji : Matrix (Fin 2) (Fin 2) ℤ := !![0,1;-1,0]
    let C : Matrix (Fin 2) (Fin 2) ℤ := !![1,0;2,1]
    J*J*(J*C*Ji)*C*(J*C*Ji)=!![3,-4;-2,3] := by
  dsimp
  ext i j
  fin_cases i <;> fin_cases j <;> decide

#print axioms center_fourier_twisted_phase
#print axioms center_chirp_twisted_alias
#print axioms center_first_weyl_wrap
#print axioms center_second_weyl_wrap
#print axioms center_hyperbolic_base_word
