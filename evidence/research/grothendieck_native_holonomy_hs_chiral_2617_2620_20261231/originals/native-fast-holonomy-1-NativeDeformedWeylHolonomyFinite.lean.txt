import Mathlib.Tactic.Group
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Data.Real.Basic

theorem holonomy_ordinary_deck_phase (a b u l : ℤ) :
    u*a-(-b)*l=u*a+l*b := by ring

theorem holonomy_bare_label (a b : ℤ) :
    (3*(-b)+2*a,4*(-b)+3*a)=(-(-2*a+3*b),3*a-4*b) := by simp; ring

theorem holonomy_deck_cancellation {G : Type*} [Group G] (us uu gz gl : G)
    (h : us=gl*uu*gz⁻¹) : us⁻¹*gl*uu=gz := by rw [h]; group

theorem holonomy_all_clock_algebra {G : Type*} [Group G]
    (U S T Ss Ts us uu gz gl : G)
    (hs : Ss*us=U*S) (ht : Ts*uu=U*T)
    (hd : us=gl*uu*gz⁻¹) : Ss*gl*Ts⁻¹=U*(S*gz*T⁻¹)*U⁻¹ := by
  have hs' : Ss=U*S*us⁻¹ := by rw [←hs]; group
  have ht' : Ts=U*T*uu⁻¹ := by rw [←ht]; group
  rw [hs',ht',hd]
  group

theorem holonomy_fixed_point_qq : (196:ℚ)+8/10-392*(3/5)/100=24306/125 := by norm_num

theorem holonomy_trace_interval (tau p : ℚ)
    (ht : 0<tau) (ht' : tau≤1/(10^80:ℚ)) (hp : 3≤p) (hp' : p≤4) :
    (2:ℚ)<6-4*(tau*p*(24306/125)/2) ∧ 6-4*(tau*p*(24306/125)/2)<6 := by
  have hpp : 0<p := by linarith
  have hprod : 0<tau*p := mul_pos ht hpp
  have hle : tau*p≤(1/(10^80:ℚ))*4 := mul_le_mul ht' hp' (le_of_lt hpp) (by positivity)
  constructor <;> nlinarith

theorem holonomy_gram_error_exponents (eta delta lambda P C : ℝ)
    (h1 : 3*delta<eta*lambda/2) (h2 : 0<eta*lambda)
    (h3 : P*delta<1/4) (h4 : 2*delta<1/4) (h5 : C*eta<1/4) :
    3*delta-eta*lambda<0 ∧ -1+(P+2)*delta+C*eta<0 := by
  constructor <;> nlinarith

#print axioms holonomy_ordinary_deck_phase
#print axioms holonomy_bare_label
#print axioms holonomy_deck_cancellation
#print axioms holonomy_all_clock_algebra
#print axioms holonomy_fixed_point_qq
#print axioms holonomy_trace_interval
#print axioms holonomy_gram_error_exponents
