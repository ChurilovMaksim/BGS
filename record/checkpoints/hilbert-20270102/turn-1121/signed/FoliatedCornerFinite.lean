import Lean

/-! Discrete and algebraic kernels of the exact native foliated corner theorem.
No asymptotic Weyl cap, invariant-foliation smoothness or limiting BGS theorem is
claimed to be formalized. No dependency beyond the project's pinned Lean core. -/
namespace Bgs.FoliatedCornerFinite

/-- Cayley recurrence for the fixed, oriented bare map. -/
theorem cayley (x y : Int) :
  3*(3*x-4*y)-4*(-2*x+3*y)=6*(3*x-4*y)-x ∧
  -2*(3*x-4*y)+3*(-2*x+3*y)=6*(-2*x+3*y)-y := by grind

theorem twoBlockClosure (a b x y c d : Int) (h : y=a*x+c) (h' : x=b*y+d) :
  (1-b*a)*x=b*c+d := by grind

theorem fourBlockClosure (a b c d x₁ x₂ x₃ x₄ h₁ h₂ h₃ h₄ : Int)
    (e1 : x₂=a*x₁+h₁) (e2 : x₃=b*x₂+h₂) (e3 : x₄=c*x₃+h₃)
    (e4 : x₁=d*x₄+h₄) :
    (1-d*c*b*a)*x₁=d*c*b*h₁+d*c*h₂+d*h₃+h₄ := by grind

theorem cyclicUniqueness (l x y c : Int) (h : 0 < l-1)
   (hx : (1-l)*x=c) (hy : (1-l)*y=c) : x=y := by
   have h' : (l-1)*(x-y)=0 := by grind
   rcases Int.mul_eq_zero.mp h' with hz | hz <;> omega

/-- The ceiling and high-power split requires no independent dates. -/
theorem highBlockLength (b q r D : Nat) (hr : r<b) (hg : D=b*q+r) :
   D<b*(q+1) ∧ b*(q+1)≤D+b := by rw [Nat.mul_add]; omega

theorem longPowerRate (p b D : Nat) (hp : 3≤p) (hk : D≤p*b) :
   177*b + 15*D ≤ 80*(p*b) := by
   have t := Nat.mul_le_mul_right b hp
   omega

theorem separatedRate (D d : Nat) (hd : D≤2*d) : 15*D ≤ 87*d := by omega

/-- Telescoping the exact (cleared-denominator) density ratio along two pieces. -/
theorem normalizedJacobian (u₁ u₂ r₁ r₂ a b c d : Int)
   (h₁ : u₁*b=r₁*a) (h₂ : u₂*d=r₂*c) : (u₁*u₂)*(b*d)=(r₁*r₂)*(a*c) := by
   calc (u₁*u₂)*(b*d)=(u₁*b)*(u₂*d) := by grind
        _=(r₁*a)*(r₂*c) := by rw [h₁,h₂]
        _=(r₁*r₂)*(a*c) := by grind

/-- Finite mixed increments of a product, including both crossed edge terms. -/
theorem mixedProduct (a b c d e f g h : Int) :
   d*h-b*f-c*g+a*e =
     (d-b-c+a)*h + b*(h-f-g+e)
     + (b-a)*(g-e) + (c-a)*(h-g) := by
  -- With the first displayed split above the residual first-coordinate endpoint is b.
  grind

/-- Eight times the two Q(sqrt(2)) frame coefficients in the literal bare eigenbasis. -/
def frameR (x y : Int) : Int := 4*x*y
def frameI (x y : Int) : Int := x^2-2*y^2
def deckR (x y i j : Int) : Int := 8*i*y+frameR x y-frameR (x+i) (y+j)
def deckI (x y i j : Int) : Int := frameI x y-frameI (x+i) (y+j)
theorem deckCompose (x y i j k l : Int) :
  deckR x y i j + deckR (x+i) (y+j) k l =
    deckR x y (i+k) (j+l) + 8*k*j ∧
  deckI x y i j + deckI (x+i) (y+j) k l = deckI x y (i+k) (j+l) := by
   unfold deckR deckI frameR frameI; grind

def horR (x y a b c d : Int) : Int := 4*(x*(d-b)-y*(c-a))
def horI (x y a b c d : Int) : Int := -2*(x*(c-a)-2*y*(d-b))
theorem horizontalCompose (x y a b c d e f : Int) :
   horR x y a b c d + horR x y c d e f = horR x y a b e f ∧
   horI x y a b c d + horI x y c d e f = horI x y a b e f := by
    unfold horR horI; grind

end Bgs.FoliatedCornerFinite
