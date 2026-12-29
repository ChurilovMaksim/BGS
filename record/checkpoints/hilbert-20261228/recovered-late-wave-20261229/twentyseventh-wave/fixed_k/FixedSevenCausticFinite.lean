import Std
/-! Exact narrow native lattice, stripe, orbit and perturbative margin kernels.
Not the smooth Hamiltonian/Koopman or semiclassical part. -/
namespace Bgs.FixedSevenCausticFinite

def det (a b c d : Int) : Int := a*d-b*c

theorem transformedBases : det 3 (-2) (-4) 3=1 ∧ det 17 (-12) (-24) 17=1 ∧
    4*(17:Int)+3*(-24) = -4 ∧ 4*(-12:Int)+3*17=3 := by decide

theorem normalAndTangent : det (-24) 17 (-4) 3 = -4 ∧
    det 0 1 (-4) 3 = 4 ∧ det 0 1 3 (-2) = -3 ∧ det (-4) 3 3 (-2) = -1 := by decide

theorem halfGridStable (j m:Int) : (2*j+1+8*m)%2=1 := by omega

theorem orbitInjection (a b c d : Int) (ha : 0≤a) (ha' : a<7)
    (hb : 0≤b) (hb' : b<7) (hc : 0≤c) (hc' : c<7) (hd : 0≤d) (hd' : d<7)
    (hq : (4*a)%7=(4*c)%7) (hp : (-3*a-b)%7=(-3*c-d)%7) :
    a=c ∧ b=d := by omega

theorem tangentialFrequency (a b:Int) :
    (-4)*(a*(-12)+b*17)-3*(a*17+b*(-24))=4*b-3*a := by omega

theorem uniqueMinusThree (a b:Int) (ha : a=1 ∨ a= -1) (h : 4*b-3*a= -3) :
    a=1 ∧ b=0 := by omega

theorem exactCarrierResidue (b:Int) : (28*b)%7=0 := by omega

/-- 12/1400-5000 M^3 tau > 1/200, cleared at M=10^16,tau=10^-80. -/
theorem literalThirdMargin : (5000*1400*10^48:Nat) < 5*10^80 := by decide

end Bgs.FixedSevenCausticFinite
#print axioms Bgs.FixedSevenCausticFinite.transformedBases
#print axioms Bgs.FixedSevenCausticFinite.normalAndTangent
#print axioms Bgs.FixedSevenCausticFinite.halfGridStable
#print axioms Bgs.FixedSevenCausticFinite.orbitInjection
#print axioms Bgs.FixedSevenCausticFinite.tangentialFrequency
#print axioms Bgs.FixedSevenCausticFinite.uniqueMinusThree
#print axioms Bgs.FixedSevenCausticFinite.exactCarrierResidue
#print axioms Bgs.FixedSevenCausticFinite.literalThirdMargin
