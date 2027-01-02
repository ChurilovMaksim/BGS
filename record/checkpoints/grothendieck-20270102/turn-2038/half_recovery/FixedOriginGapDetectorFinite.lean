import Std
-- Exact shifted local-resolvent product endpoint expansion.
theorem endpointProduct (p E F n : Int) : (p-E)*(p+n+F)=p*p+n*p+p*(F-E)-E*(n+F) := by grind
-- Same-field lower endpoint is real: imaginary cross of a scalar with itself.
theorem imaginarySelfMixed (a b : Int) : b*a-a*b=0 := by grind
-- Bilinear height finite differences cancel an additive one-field endpoint.
theorem mixedDifferenceEndpoint (a b c d : Int) : (a+b)-(a+d)-(c+b)+(c+d)=0 := by grind
#print axioms endpointProduct
#print axioms imaginarySelfMixed
#print axioms mixedDifferenceEndpoint
