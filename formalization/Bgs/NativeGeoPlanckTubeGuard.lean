import Std
namespace Bgs.NativeGeoPlanckTubeGuard

theorem two_tube_overlap (a b : Rat) :
    1-(1-a)*(1-b)-(a+b) = -(a*b) := by grind

theorem three_tube_overlap (a b c : Rat) :
    1-(1-a)*(1-b)*(1-c)-(a+b+c) =
      -(a*b+a*c+b*c)+a*b*c := by grind

theorem packet_normalization (n l : Rat) :
    (l*l)*(l*l)*n*n=l^4*n^2 := by grind

theorem dyadic_lag_loss (e : Rat) :
    (1-2*e)-1+e = -e := by grind

end Bgs.NativeGeoPlanckTubeGuard
