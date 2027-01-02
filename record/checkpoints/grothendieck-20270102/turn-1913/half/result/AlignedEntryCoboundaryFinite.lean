import Std
-- Three-step scalar telescoping pattern, retaining conjugated intermediate terms.
theorem alignedTelescope (f0 f1 f2 g1 g2 g3 : Int) :
  (f0-g1)+(f1-g2)+(f2-g3)=f0-g3+(f1-g1)+(f2-g2) := by grind
-- Formal expansion of two effects; linear terms and terminal remain explicit.
theorem quadraticDefect (c h : Int) :
  (1+c-h)^2 = 1+2*c+c*c-2*h-2*c*h+h*h := by grind
-- One-short-clock polynomial identity at the scalar level.
theorem shortShift (z : Int) : 1-z^3=(1-z)*(1+z+z*z) := by grind
#print axioms alignedTelescope
#print axioms quadraticDefect
#print axioms shortShift
