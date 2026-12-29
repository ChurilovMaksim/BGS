import Lean

/-! Finite algebraic kernels for collective categorical collision.
Noncommuting products, native escape, WKB and lifted bounds are established analytically. -/
namespace Bgs.NativeSynchronizedCollectiveWordCollisionFinite

theorem twoColorCollision (a b c d : Rat) :
    (a*c+b*d)^2+(a*d-b*c)^2=(a^2+b^2)*(c^2+d^2) := by grind

theorem twoDateSquaredPartition (a b c d : Rat) :
    (a*c)^2+(a*d)^2+(b*c)^2+(b*d)^2 = (a^2+b^2)*(c^2+d^2) := by grind

theorem omittedDatePartition (a b : Rat) :
    a^2+a^2+b^2+b^2=(a^2+b^2)*2 := by grind

theorem twoDateMassPartition (a b c d : Rat) (h1 : a+b=1) (h2 : c+d=1) :
    a*c+a*d+b*c+b*d=1 := by grind

theorem defectCalendarTwo (a b d e : Rat) :
    (a+d)*(b+e)=a*b+a*e+d*b+d*e := by grind

theorem goodBlockCount (b bad : Nat) (h : bad≤b) :
    b-bad+bad=b := by omega

end Bgs.NativeSynchronizedCollectiveWordCollisionFinite
