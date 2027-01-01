import Std
namespace SmoothedDiameterFinite
/-- Independent endpoint jitters change true extreme spread by at most twice their radius. -/
theorem boundedJitterSpread (lo hi lo' hi' radius : Int)
  (h1 : lo-radius≤lo') (h2 : lo'≤lo+radius)
  (h3 : hi-radius≤hi') (h4 : hi'≤hi+radius) :
  (hi-lo)-2*radius≤hi'-lo' ∧ hi'-lo'≤(hi-lo)+2*radius := by omega
/-- The transformation U→−U interchanges and negates lower/upper endpoints. -/
theorem evenSpread (lo hi : Int) : (-lo)-(-hi)=hi-lo := by omega
/-- Exact telescope of any finite sequence of scalar weights, independent of dimension. -/
def differences : List Int → Int
  | [] => 0
  | [_] => 0
  | a::b::t => (a-b)+differences (b::t)

theorem telescope (a b : Int) (t : List Int) :
    differences (a::b::t) = a-b + differences (b::t) := by rfl
/-- True lower/upper endpoint membership follows from strictly increasing coordinate change. -/
theorem lowerMembership (x z m A : Int) (hz : z=x-A) : (m+z≥x) ↔ (m≥A) := by omega

theorem upperMembership (x t z m B : Int) (hz : z=x+t-B) : (m+z≤x+t) ↔ (m≤B) := by omega

theorem productSupportBudget (m a b : Nat) (ha : a≤m) (hb : b≤m) : a+b≤2*m := by omega
end SmoothedDiameterFinite
