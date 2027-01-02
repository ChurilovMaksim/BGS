import Std.Tactic

theorem reflectionClock (p a b N : Int) :
  p+N-a-b-(N-b)=p-a ∧ p+N-a-b-(N-a)=p-b := by omega

theorem strictUpper (a b N : Int) (h : a+b<N) : N < (N-b)+(N-a) := by omega

theorem seamFixed (a b N : Int) (h : a+b=N) : N-b=a ∧ N-a=b := by omega

theorem involutionClock (p a b N : Int) : (p+N-a-b)+N-(N-b)-(N-a)=p := by omega

#print axioms reflectionClock
#print axioms strictUpper
#print axioms seamFixed
#print axioms involutionClock
