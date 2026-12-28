import Std
namespace Bgs.NativeComovingPlateauGuard

theorem opposite_displacements_preserve_product_phase
    (x y d : Rat) : (x+d)+(y-d)=x+y := by grind

theorem midpoint_pair_preserves_phase (x y t : Rat) :
    (x+y)/2+t+((x+y)/2-t)=x+y := by grind

theorem affine_interpolation (lo hi t : Rat) :
    lo + t*(hi-lo) = (1-t)*lo+t*hi := by grind

theorem target_mix_examples :
    ((2 : Rat)/100)*(8/3)+(98/100)*(2*(8/3)/100) < 1/5 ∧
    ((98 : Rat)/100)*100*(8/3)>200 := by decide +kernel

end Bgs.NativeComovingPlateauGuard

#print axioms Bgs.NativeComovingPlateauGuard.target_mix_examples
