import Mathlib.Data.Int.Basic
import Mathlib.Tactic

namespace Bgs.NativeLacunaryContacts

theorem affine_prefactor_double (R B j e q d : ℤ)
    (hd : d=R+B-j-e-q) :
    -R+d+2*q+e=B+q-j := by omega

theorem opaque_endpoint_loss (B q : ℤ)
    (hq : q≤2*(B-1)) : B+q≤3*B-2 := by omega

theorem single_island_fixed (B q : ℤ) (hb : B=1) (hq : 0≤q)
    (h : q≤2*(B-1)) : q=0 := by omega

#print axioms affine_prefactor_double
#print axioms opaque_endpoint_loss
#print axioms single_island_fixed
end Bgs.NativeLacunaryContacts
