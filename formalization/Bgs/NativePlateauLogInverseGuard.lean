import Std
namespace Bgs.NativePlateauLogInverseGuard

theorem weight_mass_first_class (n q : Rat) (h : n=4*q+1) (hn : n≠0) :
    16+32*(q-4*q*(q+1)/n+(8/3)*q*(q+1)*(2*q+1)/n^2)
      = 8*n/3+64/(3*n)-8/n^2 := by grind

theorem weight_mass_second_class (n q : Rat) (h : n=4*q+3) (hn : n≠0) :
    16+32*(q-4*q*(q+1)/n+(8/3)*q*(q+1)*(2*q+1)/n^2)
      = 8*n/3+64/(3*n)+8/n^2 := by grind

theorem permutation_phase_span_constant :
    (2 : Rat)*(1/4)=1/2 ∧ (12 : Rat)*4^2=192 := by decide +kernel

end Bgs.NativePlateauLogInverseGuard

#print axioms Bgs.NativePlateauLogInverseGuard.permutation_phase_span_constant
