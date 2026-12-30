import Mathlib.Tactic.Ring
import Mathlib.Tactic.Group
import Mathlib.Data.Real.Basic

theorem fractional_vertex_tangent_area (a1 a2 b1 b2 : ℝ) :
  b1*(-a2)-(-b2)*a1=a1*b2-a2*b1 := by ring

theorem fractional_vertex_relative_rectangle {G : Type*} [Group G]
    (Ux Uxr Uxw Uxwr : G) :
    (Uxwr*Uxw⁻¹)*(Uxr*Ux⁻¹)⁻¹=Uxwr*Uxw⁻¹*Ux*Uxr⁻¹ := by group

theorem fractional_vertex_incoming_correction {G : Type*} [Group G]
    (U V Tin Tout : G) :
    (Tout*U⁻¹)*(V*Tin)=Tout*(U⁻¹*(V*U⁻¹)*U)*Tin := by group

theorem fractional_vertex_lift_add (a b x r w : ℝ) :
    a*(x+r+w)+b=(a*x+b)+a*r+a*w := by ring

theorem fractional_vertex_tangent_scaling (e a b c d : ℝ) :
    (e*a)*(e*d)-(e*b)*(e*c)=e^2*(a*d-b*c) := by ring

#print axioms fractional_vertex_tangent_area
#print axioms fractional_vertex_relative_rectangle
#print axioms fractional_vertex_incoming_correction
#print axioms fractional_vertex_lift_add
#print axioms fractional_vertex_tangent_scaling
