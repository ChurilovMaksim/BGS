import Lean

/-! Finite guard and phase algebra for the all-order smooth-control comparison.
No asymptotic theorem is asserted by these Lean declarations. -/
namespace Bgs.FixedSmoothControlledHeisenbergFinite

theorem nonzeroCharacterMod (u L:Int) (hp:0<u) (hl:u<L) : u%L≠0 := by
 have h:Int.emod u L=u := Int.emod_eq_of_lt (by omega) hl
 change Int.emod u L ≠ 0
 rw [h]; omega

theorem smallPositiveSideband (e h a L:Int) (h1:0<e*h+a) (h2:e*h+a<L): (e*h+a)%L≠0:=nonzeroCharacterMod _ _ h1 h2

theorem protectedOffset (x x0 v R g:Int) (h1:x-x0≤R) (h2:x0-x≤R) (h3:v≤R) (h4:-v≤R) (h5:2*R<g) : x+v-x0<g ∧ x0-(x+v)<g := by omega

theorem midpointShiftPhase (a j P v:Int): a*(2*(j+P)+v)-a*(2*j+v)=2*a*P := by grind

theorem signedSystemDegree (e h1 h2 a1 a2:Int): (e*h1+a1)+(e*h2+a2)=e*(h1+h2)+(a1+a2) := by grind

theorem inverseDegree (e h a:Int): e*(-h)+a=a-e*h := by grind

theorem guardOddComplement (x l k g:Nat) (he:l*(2*k+2*g)≤2*x+1): (2*x+1-l*(2*k+2*g))%2=1 := by
 have hh:l*(2*k+2*g)=2*(l*(k+g)) := by grind
 rw[hh] at he ⊢; omega

#print axioms nonzeroCharacterMod
#print axioms smallPositiveSideband
#print axioms protectedOffset
#print axioms midpointShiftPhase
#print axioms signedSystemDegree
#print axioms inverseDegree
#print axioms guardOddComplement
end Bgs.FixedSmoothControlledHeisenbergFinite
