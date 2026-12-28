import Std
namespace Bgs.NativePlateauTransportGuard

private def a : Rat := 2375 / 1000000
private def z : Rat := 1287 / 1000000
private def b : Rat := 26 / 1000000
private def r : Rat := 54 / 100000
private def d2 : Rat := 95 / 1000000

theorem coupling_endpoint_arithmetic :
    (171 : Rat)^2 / 10000 * (3/7) * (7 : Rat)^183 / (10 : Rat)^160 < a^2 ∧
    ((51893 : Rat)/1000)^2 * (24*62/49) * (7 : Rat)^366 / (10 : Rat)^320 < z^2 := by
  decide +kernel

theorem prefix_tail_constants :
    a*a+26*a*z+(11/2)*z*z < d2 ∧ d2 < ((975 : Rat)/100000)^2 ∧
    (((51 : Rat)/100)*a*a+(41/100)*26*a*z+(35/100)*(11/2)*z*z)/(3/2) < b ∧
    b + (a*a/2)*122 + a*a/4 + 52*a*z + (11/2)*z*z < r := by
  decide +kernel

theorem signed_transport_total :
    (187432 : Rat)/114095 + 8/(3*343) < 1651/1000 ∧
    (4 : Rat)*354*b+(224/9)*r < 51/1000 ∧
    (2 : Rat)*(118/10)*3*(975/100000)/4 < 173/1000 ∧
    (376 : Rat)/100*((49/2)*12*d2+4*123/(7 : Rat)^6) < 121/1000 ∧
    ((1651 : Rat)+51+173+121)/1000 < 2 := by
  decide +kernel

end Bgs.NativePlateauTransportGuard

#print axioms Bgs.NativePlateauTransportGuard.coupling_endpoint_arithmetic
#print axioms Bgs.NativePlateauTransportGuard.prefix_tail_constants
#print axioms Bgs.NativePlateauTransportGuard.signed_transport_total
