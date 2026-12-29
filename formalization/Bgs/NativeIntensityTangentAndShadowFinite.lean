import Std
/-! Finite algebraic kernels for the two-clock response inverse. This does not claim
to formalize the analytic branch transfer, Lindemann--Weierstrass, or Haar measure. -/
namespace Bgs.NativeIntensityTangentAndShadowFinite

theorem greedyOrdinal {r : Nat → Nat} {j g alt : Nat}
    (hfirst : ∀ i < g, r i < j) (hother : j ≤ r alt) : g ≤ alt := by
  by_cases ha : alt < g
  · have := hfirst alt ha
    omega
  · omega

theorem strictSwap (a b m n : Int) (hab : b < a) (hmn : n < m) :
    b*m+a*n < a*m+b*n := by
  have h := Int.mul_pos (show 0<a-b by omega) (show 0<m-n by omega)
  simp [Int.sub_mul, Int.mul_sub] at h
  omega

/-- Component deficit accepts negative competitor slopes. -/
theorem rankPairDeficit (h h' b b' : Int) (hh : h' ≤ h) (hb : b' ≤ b)
    (hp : 0 < h') (bp : 0 < b) :
    0 ≤ h*b-h'*b' ∧ (h*b=h'*b' → h=h' ∧ b=b') := by
  have e : h*b-h'*b' = (h-h')*b + h'*(b-b') := by grind
  have d1 := Int.mul_nonneg (show 0 ≤ h-h' by omega) (show 0 ≤ b by omega)
  have d2 := Int.mul_nonneg (show 0 ≤ h' by omega) (show 0 ≤ b-b' by omega)
  constructor
  · omega
  · intro hx
    constructor
    · by_cases eq : h=h'
      · exact eq
      · have := Int.mul_pos (show 0 < h-h' by omega) bp
        omega
    · by_cases eq : b=b'
      · exact eq
      · have := Int.mul_pos hp (show 0 < b-b' by omega)
        omega

/-- Choosing the alternate sign on flagged atoms changes the sum by twice
the original subset sum. This is the shared algebra of the sine/cosine decoders. -/
def orig (l : List (Int × Bool)) : Int := (l.map Prod.fst).sum
def toggled (l : List (Int × Bool)) : Int := (l.map fun (a,b) => if b then -a else a).sum
def selected (l : List (Int × Bool)) : Int := (l.map fun (a,b) => if b then a else 0).sum
theorem signFlip (l : List (Int × Bool)) : orig l - toggled l = 2*selected l := by
  induction l with
  | nil => simp [orig,toggled,selected]
  | cons p l ih =>
    obtain ⟨a,b⟩ := p
    cases b <;> simp [orig,toggled,selected] at * <;> omega
theorem equalReadings (l : List (Int × Bool)) (h : orig l = toggled l) : selected l=0 := by
  have := signFlip l
  omega

def fac (x : Int) (l : List Int) : Int := (l.map fun a => 1+x*a).prod
def paired (x : Int) (l : List Int) : Int := (l.map fun a => 1-x^2*a^2).prod
theorem pairedFactors (x : Int) (l : List Int) :
    fac x l * fac (-x) l = paired x l := by
  induction l with
  | nil => simp [fac,paired]
  | cons a l ih =>
    have h1 : fac x (a::l) = (1+x*a)*fac x l := by simp [fac]
    have h2 : fac (-x) (a::l) = (1+(-x)*a)*fac (-x) l := by simp [fac]
    have h3 : paired x (a::l) = (1-x^2*a^2)*paired x l := by simp [paired]
    rw [h1,h2,h3,← ih]
    grind
def evenOdd (x : Int) : List Int → Int × Int
  | [] => (1,0)
  | a::l => let p := evenOdd x l; (p.1+x*a*p.2,p.2+x*a*p.1)
theorem paritySplits (x : Int) (l : List Int) :
    fac x l = (evenOdd x l).1+(evenOdd x l).2 ∧
    fac (-x) l = (evenOdd x l).1-(evenOdd x l).2 := by
  induction l with
  | nil => simp [evenOdd,fac]
  | cons a l ih =>
    have h1 : fac x (a::l) = (1+x*a)*fac x l := by simp [fac]
    have h2 : fac (-x) (a::l) = (1+(-x)*a)*fac (-x) l := by simp [fac]
    simp only [evenOdd,h1,h2,ih.1,ih.2]
    constructor <;> grind
theorem evenNumerator (x : Int) (l : List Int) :
    fac x l + fac (-x) l = 2*(evenOdd x l).1 := by
  obtain ⟨h1,h2⟩ := paritySplits x l
  omega

/-- Full turns are in the annihilator exactly if a common divisor allows them. -/
theorem bezoutAlignment (m h d A B x y u v : Int)
    (hm : m*(x-y)=u) (hh : h*(x-y)=v) (hd : A*m+B*h=d) :
    d*(x-y)=A*u+B*v := by rw [←hd,←hm,←hh];grind

end Bgs.NativeIntensityTangentAndShadowFinite

#print axioms Bgs.NativeIntensityTangentAndShadowFinite.greedyOrdinal
#print axioms Bgs.NativeIntensityTangentAndShadowFinite.strictSwap
#print axioms Bgs.NativeIntensityTangentAndShadowFinite.rankPairDeficit
#print axioms Bgs.NativeIntensityTangentAndShadowFinite.signFlip
#print axioms Bgs.NativeIntensityTangentAndShadowFinite.equalReadings
#print axioms Bgs.NativeIntensityTangentAndShadowFinite.pairedFactors
#print axioms Bgs.NativeIntensityTangentAndShadowFinite.paritySplits
#print axioms Bgs.NativeIntensityTangentAndShadowFinite.evenNumerator
#print axioms Bgs.NativeIntensityTangentAndShadowFinite.bezoutAlignment
