import Std
-- Clockwise error and witness decomposition are linear under a common cutoff coefficient.
theorem cutoffWitness (a b c : Int) : a*(b+c)=a*b+a*c := by grind
-- Same fixed K chosen before the lower clock exponent L, with explicit margin.
theorem exponentSelection (C q : Nat) :
  let K := C+3*q+6
  let L := K+4*(C+4)+7
  K>C+3*q+5 ∧ L>K+5 ∧ L>4*(C+3) := by omega
#print axioms cutoffWitness
#print axioms exponentSelection
