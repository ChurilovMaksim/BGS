import Lean

/-! Finite algebraic guards; no formalization of Egorov, spectral asymptotics, or analytic majorization. -/
namespace Bgs.GeneralWeylResonance

theorem centered_depth_sq (s a : Int) : (s-a)^2=s^2-2*s*a+a^2 := by grind

theorem shift_total (x y a : Int) : (x-a)+(y-a)=x+y-2*a := by omega

theorem shift_sum (xs : List Int) (a : Int) :
    (xs.map (fun x => x-a)).foldl (· + ·) 0 = xs.foldl (· + ·) 0 - (xs.length : Int)*a := by
  have aux : ∀ (ys : List Int) (u v : Int),
     (ys.map (fun x => x-a)).foldl (· + ·) u = ys.foldl (· + ·) v+u-v-(ys.length : Int)*a := by
    intro ys
    induction ys with
    | nil => intro u v; simp <;> omega
    | cons h t ih =>
      intro u v
      simp only [List.map_cons,List.foldl_cons,List.length_cons,Int.natCast_add]
      rw [ih (u+(h-a)) (v+h)]
      grind
  simpa using aux xs 0 0

theorem inverse_reciprocal_align (s k : Int) : (-s)*k = -(s*k) := by grind

theorem determinant_scalar_shift (dim a s : Int) : s-dim*a+dim*a=s := by omega

theorem nonzero_centered_linear (x y a : Int) (h : x=y+a) : x-a=y := by omega

theorem squared_cross_bound (x y : Int) (h : 0 ≤ (x-y)^2) :
    (x+y)^2 ≤ 2*(x^2+y^2) := by grind

theorem radial_clock_scaling (m R N : Int) :
    (m*R^2)*N^2 = m*(R*N)^2 := by grind

#print axioms centered_depth_sq
#print axioms shift_total
#print axioms shift_sum
#print axioms inverse_reciprocal_align
#print axioms determinant_scalar_shift
#print axioms nonzero_centered_linear
#print axioms squared_cross_bound
#print axioms radial_clock_scaling
end Bgs.GeneralWeylResonance
