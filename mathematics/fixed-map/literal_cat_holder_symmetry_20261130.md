# A Hölder obstruction to reversing the literal kicked cat

For the [literal classical map and kick](fixed_model_symmetry_theorem.md), put \(G_\kappa=S\circ\Phi_g^\kappa\) and \(t=|\kappa|\in(0,10^{-12}]\). Every topological reversor, and every topological commuter other than an iterate of \(G_\kappa\), fails to be locally \(\alpha\)-Hölder at a fixed point or a period-three point if \(\alpha\ge1-t/50\). In particular there is no Lipschitz reversor. This is a classical result; it does not preclude an eigenbasis antiunitary at any individual dimension or prove a quantum symmetry class.

## Regularity forces an inequality of periodic exponents

At a hyperbolic periodic point of an area-preserving two-dimensional map with period monodromy trace \(T>2\), let \(\ell(T)=\operatorname{arcosh}(T/2)\). The local stable branch converges to the point under positive iterates of the period map at logarithmic rate \(-\ell(T)\). In a smooth local curve coordinate the ratio of successive distances tends to the stable multiplier; taking Cesàro means of its logarithm gives this rate. The same rate holds on the unstable branch for inverse iterates since the multipliers are reciprocal.

If a homeomorphism intertwines the map with itself or its inverse, take a nonperiodic stable point sufficiently near the source periodic point and iterate. Its image converges under the corresponding positive or negative iterates to the target periodic point and is eventually on its local stable branch for those iterates. A pointwise bound \(d(Hx,Hp)\le C d(x,p)^\alpha\) at the source then gives \(\ell(T_{\rm target})\ge\alpha\ell(T_{\rm source})\). Only the regularity of \(H\) at the source is used.

## Apply the established trace gaps

Use the structural conjugacy and complete affine candidate classification in [FM-001, Sections 3.2–3.3](fixed_model_symmetry_theorem.md#32-fixed-points-and-topological-candidates). If the candidate permutes the four fixed points nontrivially, its permutation has a descending trace step because the four traces are distinct. Equation (7) gives a drop at least \(48\pi^2t/125>3t\). Those traces are in \((2,7)\), where \(\ell'>1/7\) and \(\ell<2\). The target-to-source exponent ratio is less than \(1-3t/14<1-t/50\).

If all four points are fixed, remove an iterate from the affine candidate. A remaining nontrivial candidate acts on the certified period-three orbit by one of \(-I,R_0,-R_0\). Each is an involution and exchanges that orbit with another; multiplying back by the iterate only rotates within the image orbit. Thus a descending step is available in whichever direction has larger source trace. Equations (7b–c) give a trace drop greater than \(4000t\), and the individual remainder and linear estimates in the same section give traces in \((2,200)\) for \(t\le10^{-12}\). On that interval \(\ell'>1/200\) and \(\ell<6\). The exponent ratio is less than \(1-(4000/1200)t<1-t/50\). The periodic exponent inequality contradicts the stated Hölder exponent in both cases.

The same argument proves that any conjugacy between \(G_\kappa\) and the bare linear \(S\), in either direction, fails to be locally \(\alpha\)-Hölder at some fixed point for \(\alpha\ge1-400t\). The four linear traces are all six; the perturbed fixed-point traces include one greater than six by \(6000t\) and one less by \(6000t\), by (7). Choose the appropriate fixed point according to the direction of conjugacy and apply the bounds on \((2,7)\).

