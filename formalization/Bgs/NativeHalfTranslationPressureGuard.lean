import Std
namespace Bgs.NativeHalfTranslationPressureGuard

def hessianScaled (q p : Bool) : Int :=
  -196000 * (if q then -1 else 1) + 100 * (if q then 8 else 392)
    - 6 * (if p then -1 else 1) * (if q then 392 else 8)

theorem protectedHessians :
    (hessianScaled false false, hessianScaled false true,
      hessianScaled true false, hessianScaled true true) =
      (-156848, -156752, 194448, 199152) := by decide

def cleared (v0 v1 num den : Int) : Prop :=
  (v0 + 2 * v1) * den = num * (64 * 4000^2)

theorem firstRate : cleared 248957777600 (-224) 972491317 4000000 := by
  unfold cleared
  decide

theorem secondRate : cleared 23527200 (-224) 735211 32000000 := by
  unfold cleared
  decide

theorem thirdRate : cleared 248951192800 0 311188991 1280000 := by
  unfold cleared
  decide

abbrev Mat := Int × Int × Int × Int

def mul : Mat → Mat → Mat
  | (a,b,c,d),(e,f,g,h) => (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)

def mod8 : Mat → Mat
  | (a,b,c,d) => (a%8,b%8,c%8,d%8)

def cat : Mat := (3,-4,-2,3)

theorem catFourthMod8 : mod8 (mul (mul cat cat) (mul cat cat)) = (1,0,0,1) := by decide

theorem nonHalfSeparation :
    (21 : Int)^2 * 8 < 9 * 20^2 ∧ 9 * 10^2 < 11^2 * 8 := by decide

end Bgs.NativeHalfTranslationPressureGuard

-- Named axiom disclosures for the existing finite proofs; no proposition changes.
set_option pp.fullNames true
#print axioms Bgs.NativeHalfTranslationPressureGuard.protectedHessians
#print axioms Bgs.NativeHalfTranslationPressureGuard.firstRate
#print axioms Bgs.NativeHalfTranslationPressureGuard.secondRate
#print axioms Bgs.NativeHalfTranslationPressureGuard.thirdRate
#print axioms Bgs.NativeHalfTranslationPressureGuard.catFourthMod8
#print axioms Bgs.NativeHalfTranslationPressureGuard.nonHalfSeparation
