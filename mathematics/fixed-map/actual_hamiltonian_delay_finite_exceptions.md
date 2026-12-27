# Actual Hamiltonian observations have finite critical and equal-record exceptions

**Claim:** `BGS-TRACE-1095`.

This is a fixed-pin result for the literal nonlinear torus map \(F=\Phi_g^{-\kappa}\circ S^{-1}\) written in radians; here \(\kappa\) denotes its effective Hamiltonian time in the standard radians Poisson convention (thus \(\kappa=2\pi\tau\) if the time in turn coordinates was \(\tau/(2\pi)\)). A sign or orientation change just uses both date directions. The quantization is the unchanged zero-boundary \(U_N=e^{iN\tau A_N}M_N\), \(\tau=10^{-80}\), \(N=41^n\). This does not imply microscopic angular UI or the unmarked BGS limit. This note proves only the geometric finite-exception statement. Quantitative stationary graph coercivity and unrestricted quantum gap estimates would require further arguments and are not asserted here.

## 1. Literal fixed-point exceptions, exact unique maximum, and a regular singleton

In radians put \(x=\cos7u\), \(b(u)=(1+\cos u)(.1+.01\sin u)\), \(a_0(u)=(1-\cos u)/100\), \(h(p)=-.6\cos p+.8\sin p\). The actual symbol is
\[
 g=x(1-b)+b-.1+(1+x)a_0h .
\]
On each of the rails \(u=0,\pi\), \(dg=0\) for every \(p\); the values are respectively .9 and −1.1. Thus the points \((0,0),(0,\pi),(\pi,0),(\pi,\pi)\) are fixed by the exact kick and by \(S\equiv I\pmod2\), and hence by \(F\). Each same-rail pair is a true opposite-point equality of **all** Hamiltonian observations, and all their observation derivatives vanish at these four fixed points. In particular no global lower chord metric or global immersion is possible for this literal symbol.

Nevertheless \(g\) has a unique global maximum \(z_*=(u_*,p_*)\), and is regular there for the combined two dates \(j=1,2\). The upper envelope in \(p\) is
\[
 G(u)=.92-.02\cos u-(1-\cos7u)C(u),\qquad C=1-b+a_0 .
\]
Here \(C\ge .78,\ |C'|\le .14,\ |C''|\le .16\) by differentiating \(b,a_0\). At \(u_0=6\pi/7\), \(G(u_0)=.92+.02\cos(\pi/7)>.93798\), using \(\cos(\pi/7)>1-(\pi/7)^2/2>.899\). Since the baseline is at most .94, every maximum has \(1-\cos7u<.003\); thus its distance to some \(2\pi k/7\) is \(<.08/7<.012\), by \(1-\cos .08>.003\). For centers of index \(|k|\le2\), \(\cos u>-.24\) in these neighborhoods (use \(\cos(4\pi/7)=-\sin(\pi/14)>-.225\) and the cosine Lipschitz bound). Their baseline is at most .9248 and cannot maximize. In the two remaining neighborhoods of \(\pm u_0\),
\[
 G''=.02\cos u+x'' C+2x'C'-(1-x)C''<-37 ,
\]
using \(x>\cos .08>.9968,\ x''=-49x,\ |x'|<.56\). Hence there is at most one maximizer in either neighborhood. For positive \(u\) there,
\[
 G(u)-G(-u)=.02(1-x)(1+\cos u)\sin u>0
\]
except at its central rail. The derivative at either central rail is \(.02\sin u\ne0\), so a negative-side maximum loses to its reflection. Strict concavity and \(0<G'(u_0)<.01\) give \(u_0<u_*<u_0+.0003\). The positive coefficient of \(h\) forces its unique maximizer \(p_*=\arccos(-.6)\in(2.2142,2.2144)\); the bracket follows, for example, by alternating Taylor bounds for cosine at these two rational endpoints.

At this rectangle the first coordinates of \(S^{-1}z_*\) and \(S^{-2}z_*\), represented near −.78 and −1.08 respectively, are in \((-.780,-.777)\) and \((-1.086,-1.074)\). The second interval includes the addition of \(2\pi\) to \(17u_*-24p_*\). These bounds follow directly from the displayed \(u,p\) rectangles and \(3.1415926<\pi<3.1415927\). Their \(7u\) sines are \(>.72\) and \(<-.9\), respectively (reduce by \(2\pi\) and use \(\sin t\ge t-t^3/6\) in the resulting positive intervals). As
\[
 g_u=x'(1-b+a_0h)+(1-x)b'+(1+x)a_0'h,\quad
 g_p=(1+x)a_0h',
\]
with \(1-b+a_0h\ge.76\), the absolute remainder in the \(g_u\) formula at most .28, \(|g_u|\le7.42,\ |g_p|\le.04\), the first \(g_u\) component \(a\) is \(<-3.5\), and the second \(c\) is \(>4.5\). Denote their \(p\)-components by \(b_1,d_1\). The matrix carrying rows to \(D(g\circ S^{-1}),D(g\circ S^{-2})\) has determinant
\[
 -4 a c+3a d_1-3 b_1c+2 b_1d_1>61.
\]
To transfer to literal \(F,F^2\), \(\|g\|_{C^3}\) and the Hamiltonian vector field's \(C^2\) norm are bounded conservatively by \(10^4\) from its Fourier support \(|k|\le9,|\ell|\le1\) and coefficient sum \(<2\) (in radians). Gronwall for the fixed flow and \(\|S^{-1}\|<7\) give \(\|F-S^{-1}\|_{C^1}+\|F^2-S^{-2}\|_{C^1}<10^8|\kappa|\). The determinant error is then \(<10^{20}|\kappa|\ll1\). This verifies a regular singleton at the actual pin, with no numerical assumption about the spectrum. In particular one two-date determinant is nonzero as an analytic function.

The two same-rail distinct fixed pairs are locally isolated in the literal equality relation for five dates. At their individual points the Hessians have only the \(uu\) entry \(H_i\). The quadratic coefficients at the upper and lower rail are respectively \(-19.6+.01h(p_i)\) and \(24.6+.49h(p_i)\), nonzero and distinct for \(p_i=0,\pi\) on each rail. The actual derivative of \(F\) there is the shear of \(S^{-1}\) with trace \(6-4\kappa H_i\), same upper-right −4, so distinct positive hyperbolic eigenvalues \(\lambda_i>1\) across a same-rail opposite pair. The first-coordinate form of \(DF^j\) is \(a_i\lambda_i^j+b_i\lambda_i^{-j}\) evaluated on a displacement. The quadratic difference of the delays is a linear combination of \(1,\lambda_1^{2j},\lambda_1^{-2j},\lambda_2^{2j},\lambda_2^{-2j}\). If it vanishes at \(j=0,\ldots,4\), the Vandermonde system forces all coefficients zero, hence all displacements zero (the first two position forms span). Compactness on the displacement unit sphere and Taylor remainder give a lower chord difference \(c_\tau(|u|^2+|v|^2)\) near the opposite pair. At any one fixed point, the first three position covectors have distinct slopes, so near that point the three delay gradients have smallest singular value \(\gtrsim|z-z_i|\) on its punctured neighborhood.

## 2. Finite analytic delay map: critical points and opposite pairs are finite

Use the ordinary finite connected real-analytic stratification of relatively compact semianalytic sets; a reference is [Bierstone–Milman, *Semianalytic and subanalytic sets*, Publ. Math. IHES 67 (1988), Corollary 2.11, Theorems 0.1 and 5.1](https://www.numdam.org/item/PMIHES_1988__67__5_0.pdf). Also used below: relatively compact subanalytic sets of dimension at most one have finite length, e.g. by analytic uniformization of their compact closure or finite analytic parametrizations. Here is why infinite date lists cause no extra issue. Start with a compact finite real-analytic common zero locus. Stratify into finitely many connected analytic pieces. A piece either satisfies every additional equation identically, or one chosen equation cuts it to strictly smaller dimension by analytic identity. Add one such equation per bad piece, stratify the remaining bad sets, and repeat; their maximal dimension drops. After finitely many rounds the complete common zero set is defined by a finite sublist. This argument applies on the compact tori here with all equations globally analytic and avoids a claim about arbitrary descending families of subsets.

Apply this to the determinants of every pair of delay gradients \(d(g\circ F^j)\) with \(j\in\mathbb Z\), starting with the nonzero determinant from Section 1. The all-date critical set \(C\) is finite-analytic, proper of dimension at most one, and invariant in both directions under \(F\) by chain rule. If it contained a positive-length regular arc, either its unstable tangent projection is nonzero on some subarc, giving exponentially expanding lengths under forward iteration, or the stable projection gives the same backward. The iterated arcs are injective and stay in the same fixed finite-length set, impossible. Thus \(C\) is finite, and finitely many dates already have that critical set.

Likewise the genuine all-date equality relation \(\mathcal E=\{(x,y):g(F^j x)=g(F^j y)\ \forall j\in\mathbb Z\}\) is cut out by finitely many of the analytic equations (start with a finite date list with the above immersion). Enlarge to one common finite map \(H=(g\circ F^j)_{j\in\mathcal J}\) with critical set \(C\), equality relation exactly \(\mathcal E\), and including \(0,1,2\). Every fiber of \(H\) is finite: an infinite compact analytic fiber would have a positive-dimensional analytic arc, whose tangents force infinitely many critical points. Set \(B=H^{-1}(H(C))\), also finite. On the connected punctured torus \(X_0=\mathbb T^2\setminus B\), an equality partner also lies in \(X_0\). Both branches immerse. Locally about such \((x,y)\), choose two coordinates of \(H(y)\) with invertible Jacobian. Every equality point in a small product chart must be on the analytic graph \(y=h(x)\) furnished by those coordinates. A 2-dimensional equality germ there makes all the other equations vanish identically along this local graph by analytic identity.

It follows that the set of \(x\in X_0\) possessing an off-diagonal 2-dimensional equality germ is open and closed relative to \(X_0\). For closedness, take such \(x_n\to x\in X_0\) and partners \(y_n\to y\) after subselection. Then \(y\in X_0\); \(y=x\) is excluded by local injectivity of \(H\). In the selected two-coordinate graph chart near \((x,y)\), the remaining analytic equations vanish on a nonempty open subset supplied by a nearby 2-dimensional germ, hence vanish on the connected graph domain near \(x\). The singleton regular fiber of \(z_*\) makes this open-closed set empty. Pairs with one coordinate in \(B\) are finite (finite fibers), so the entire off-diagonal relation has dimension at most one. It is relatively compact subanalytic and has finite total length. It is invariant under \(F\times F\), itself Anosov, and no positive-length arc can be contained in an invariant finite-length set by the same forward/backward expansion. Therefore
\[
 \boxed{\quad \mathcal E=\Delta_{\mathbb T^2}\ \cup\ \{\text{finitely many off-diagonal periodic pairs}\}.\quad}
\]
This is a literal pinned conclusion; no quantitative perturbation from a bare-torus algebraic geometry threshold is used. It is **not** global point separation or immersion. The explicit same-rail fixed pairs show the finite defects are nonempty. For a simpler area-a.e. variant alone, every dense orbit enters the singleton-max regular neighborhood, so an equality partner eventually enters the same injective delay chart; equality at that date forces equality of the pair by invertibility. The finite-exception statement can serve as a geometric input to a separate quantum-gap argument; no such gap is proved in this note.
