# Exact quadratic determinant phase and Fourier self-inverse closure on every literal return-twist group

**Stable claim:** BGS-TRACE-1239

**Independently audited scoped theorem.** For any sufficiently large odd auxiliary integer dimension M (in particular every sufficiently large tower dimension), retain the literal plane kick and its r-step Floquet return on every invariant boundary twist of L^r, r≥1 arbitrary. The determinant as a function on the full finite twist group is, up to its zero-twist unit scalar, an explicitly quadratic phase **independent of M** with nondegenerate polar form. Consequently its Fourier coefficients have exact common modulus |Fix L^r|^{-1/2}; the exact finite-degree self-inverse symmetry becomes a complex-Hadamard convolution between complementary secular coefficient vectors. Combined with strict nonconstant half-pressure, the next-to-top secular coefficient has exponentially small individual root-group Fourier coefficients, uniformly for all r and sufficiently large M. This is genuine native multi-fibre finite-degree closure and arithmetic, not just the numerical all-character cap. It does not bound the literal unmarked Heisenberg trace or transfer from arbitrary twist averages to zero twist.

## 1. Physical conventions and all-fibre determinant

Use the physical plane Weyl operators from odd_trace_and_algebraic_rigidity.md §§2–3:
\[
 (\mathcal T_{(u,v)} f)(q)=e^{2\pi iM v(q-u/2)}f(q-u),\qquad
 \omega((u,v),(u',v'))=vu'-uv'.
\]
Thus \(\mathcal T_a\mathcal T_b=e(M\omega(a,b)/2)\mathcal T_{a+b}\), where e(s)=exp(2π is), and for integer n the honest lattice representation is \(R_n=(-1)^{n_qn_p}\mathcal T_n\). The normalized plane metaplectic \(\mu_L\) obeys \(\mu_L\mathcal T_v\mu_L^{-1}=\mathcal T_{Lv}\), with \(L=\begin{pmatrix}3&-4\\-2&3\end{pmatrix}\) and \(L\equiv I\bmod2\). The plane periodic kick \(\mathcal K_M\) is unitary and commutes with all R_n, as in the exact all-character comb proof recorded in physical_primitive_diagonal_phase_modulus_joint_20261208.md §1. The finite zero-twist bare metaplectic differs from the plane representative by a global scalar, which will cancel out of every determinant ratio here.

Let \(A=L^r-I\), \(G_r=\{y\in\mathbb R^2/\mathbb Z^2:Ay\in\mathbb Z^2\}\). Identify this with the invariant twist characters via \(\chi_y(n)=e(\omega(n,y))\). Let \(\mathcal H_y\) denote the twisted lattice-eigen-comb space \(R_n u=\chi_y(n)u\), with its usual induced M-dimensional Hilbert structure (all fibres can equivalently be identified by the comb quotient). By Weyl commutation, \(\mathcal T_{y/M}\) sends \(\mathcal H_0\) unitarily onto \(\mathcal H_y\), since \(R_n\mathcal T_{y/M}=e(\omega(n,y))\mathcal T_{y/M}R_n\); the comb shift and pointwise phases preserve the finite norm. The plane operator \(\mathcal U_M=\mathcal K_M\mu_L\) sends \(\mathcal H_y\) to \(\mathcal H_{Ly}\), and for y∈G_r its r-step return \(V_{M,r}(y)=\mathcal U_M^r|_{\mathcal H_y}\) is unitary on that time-invariant fibre.

The kick determinant on **every** fibre is 1 for odd M greater than all absolute Fourier indices of the actual centered finite Fourier polynomial (M>20 is ample). Indeed the plane centered Hamiltonian is a finite linear combination of nonzero integer-label quantized Fourier modes; the possible mixed half-period sign in its plane symbol only changes their coefficients. On \(\mathcal H_0\), a mode with label not divisible by M in both coordinates has trace zero by the finite Weyl shift/modulation formula. Conjugating to \(\mathcal H_y\) by \(\mathcal T_{y/M}\) multiplies such a mode by a scalar of modulus one. Thus the Hermitian kick generator has zero trace on every fibre and its exponential has determinant one. In the interaction-picture factorization of \(\mathcal U_M^r\) into r translated kick factors and \(\mu_L^r\), each translated factor preserves \(\mathcal H_y\) and is conjugate to the kick on another fibre, so also has determinant one. It follows that \(\det V_{M,r}(y)=\det(\mu_L^r|_{\mathcal H_y})\) exactly.

Take a lift y and write \(\Delta=Ay\in\mathbb Z^2\). Pull back the bare return to \(\mathcal H_0\) using the indicated fibre identification:
\[
 \mathcal T_{-y/M}\mu_L^r\mathcal T_{y/M}
 =e(-\omega(y,L^r y)/(2M))\,
       \mathcal T_{\Delta/M}\mu_L^r .
\]
On the zero-character comb \(u_j\), the physical fractional translation \(\mathcal T_{(a/M,b/M)}\) acts by shift j→j-a with scalar \(e(b(j-a/2)/M)\), with real half in this expression. Its determinant for odd M is \((-1)^{ab}\): the shift permutation has sign \((-1)^{a(M-1)}=1\), and the product of phases is \(e(b((M-1)/2-a/2))=(-1)^{ab}\). Taking the M-dimensional determinant therefore gives the exact relative twist phase
\[
 \boxed{\ \frac{\det V_{M,r}(y)}{\det V_{M,r}(0)}
     =\varphi_r(y):=(-1)^{\Delta_q\Delta_p}
                     e\big(-\omega(y,L^r y)/2\big).\ }          \tag{1}
\]
It is independent of M and the nonlinear kick; this is an exact consequence of the actual traceless periodic Hamiltonian, not removal of its effect from any other coefficients. For a trace convention using the conjugate twist parameter replace y by −y (the quadratic phase is even).

## 2. Nondegenerate quadratic phase and the exact flat Fourier determinant

The expression (1) is well-defined modulo integral changes of lift (also follows directly from the invariant fibre determinant). Here is its explicit polar calculation. For y,z lifts and \(\Delta=Ay,\Delta'=Az\), symplecticity of I+A gives
\(\omega(z,\Delta)=\omega(y,\Delta')+\omega(\Delta,\Delta')\).
Expanding the quadratic/sign factors in (1), the cross exponent is
\[
 \tfrac12(\Delta_q\Delta'_p+\Delta'_q\Delta_p
              -\omega(y,\Delta')-\omega(z,\Delta))
 =\Delta_q\Delta'_p-\omega(y,\Delta') .
\]
The first term is integral, so
\[
 \varphi_r(y+z)
    =\varphi_r(y)\varphi_r(z)\,e(-\omega(y,Az)).                 \tag{2}
\]
For integral n we have \(\varphi_r(n)=1\) because A has even entries. Also \(\omega(y,An)\) is integral by the same symplectic identity and Ay integral. This proves lift invariance directly from (2). The polar function \(B(y,z)=e(-\omega(y,Az))\) is a character in both finite group variables. It is nondegenerate: as z runs over \(A^{-1}\mathbb Z^2/\mathbb Z^2\), Az ranges over every integer vector modulo \(A\mathbb Z^2\); if B(y,z)=1 for all z then \(\omega(y,n)\) is integral for every integer n, forcing y integral.

Let g=|G_r|=|det(L^r-I)|=\lambda^r+\lambda^{-r}-2 with \(\lambda=3+2\sqrt2\). For \(\xi\in\widehat G_r\), normalize \(\hat f(\xi)=g^{-1}\sum_{y\in G_r}f(y)\overline{\xi(y)}\). Squaring the modulus of the unnormalized Fourier sum of \(\varphi_r\), use the difference y−z and (2): the inner sum of the polar character over z is zero unless difference=0, by nondegeneracy. The result is g, independently of \(\xi\). Exactly,
\[
                       |\widehat{\varphi_r}(\xi)|=g^{-1/2}
                 \quad\text{for every character }\xi.          \tag{3}
\]
Thus the full actual determinant twist law is a nondegenerate quadratic Gauss phase, not merely an arbitrary unit-valued determinant across fibres. Equivalently, for \(\xi=B(\cdot,z)\), \(\hat\varphi_r(\xi)=\hat\varphi_r(1)\overline{\varphi_r(z)}\) by completing the square via (2).

## 3. Exact Fourier-valued finite-degree closure

Write \(D_y(z)=\det(I-zV_{M,r}(y))=\sum_{k=0}^M c_k(y)z^k\) and \(p_j(y)=\operatorname{Tr}V_{M,r}(y)^j\). These are the actual r-step return traces at clocks j r with the appropriate lifted invariant twist. Since the finite return is unitary the ordinary self-inverse identity is \(c_{M-k}(y)=c_M(y)\bar c_k(y)\), \(|c_M(y)|=1\). In the group Fourier algebra, with unnormalized convolution on \(\widehat G_r\) and \(\tilde a(\xi)=\overline{a(\xi^{-1})}\), (1) gives precisely
\[
          \widehat c_{M-k}
                =c_M(0)\widehat\varphi_r*\widetilde{\widehat c_k}.
                                                               \tag{4}
\]
The convolution operator on ℓ²(\widehat G_r) is unitary because multiplication by \(\varphi_r\) is unitary on the normalized group function space. By (3) its matrix entries all have modulus g^-1/2: it is an exact complex Hadamard unitary. In particular for every k,
\[
          \|\widehat c_{M-k}\|_\infty
                       \le g^{-1/2}\|\widehat c_k\|_1 .         \tag{5}
\]
The exact Newton equations hold in this same Fourier algebra:
\[
  k\widehat c_k=-\sum_{j=1}^k\widehat c_{k-j}*\widehat p_j,
  \qquad \widehat c_0=\delta_1,\qquad \widehat c_k=0\ (k>M).
                                                               \tag{6}
\]
Combining (3),(4),(6) fixes the highest-degree convolution of all trace data and every complementary coefficient as an explicit flat quadratic Fourier transform. The multi-period character lifting in \(\widehat p_j\) is the one in the exact comb proof; no identification with an individually selected repeated root is claimed. In particular (6) at k>M starts only beyond the auxiliary rM clock, and does not bound any single unmarked native trace.

There is a quantitative consequence at complementary index one. The all-character exact root trace formula for the physical return gives \(p_1(y)=\sum_{x\in G_r} b_{M,r}(x)\chi_y(n(x))\), with winding class n(x)=Ax modulo A Z² in the structural conjugacy's indexing. This indexing is a bijection onto the winding quotient, and the characters as functions of y are distinct: if \(\omega(n,y)\) is integral for all y∈A^-1 Z², then \(n\in A\mathbb Z²\). For the last claim use \(\omega(n,A^{-1}m)=\omega(A^{-*}n,m)\) where \(A^{-*}= (L^{-r}-I)^{-1}\) under symplectic adjunction; \( (L^{-r}-I)\mathbb Z²=A\mathbb Z²\) since \(L^{-r}-I=-L^{-r}A\). Equivalently the perfect pairing is the elementary duality of the winding quotient and invariant twist characters established in the source comb bound. Thus \(\|\widehat c_1\|_1=\sum_x|b_{M,r}(x)|\). Even without the bijection, the upper bound by that sum would suffice.

The exact real-h Gaussian amplitude estimate and half-pressure periodic partition (TRACE-632, cross-tower action theorem) give uniformly in r≥1 and large M
\[
      \sum_x |b_{M,r}(x)|\le C e^{P r+C r/M^2},
           \qquad P=P_L(-\phi_\tau/2).
\]
The corresponding squared partition yields
\[
        \sum_x|b_{M,r}(x)|^2\ge c e^{-C r/M^2},
\]
using \(P_L(-\phi_\tau)=0\), the positive ground amplitude lower comparison and transverse ratio strictly below 1 (or for all sufficiently large r only, which is all asymptotic conclusions require). All constants may depend on the literal fixed τ. Since \(P_L(0)=\log\lambda\), \(P_L(-\phi_\tau)=0\), and the audited actual pressure has strictly positive curvature near -φτ (physical_primitive_diagonal_phase_modulus_joint_20261208.md, §5), convexity gives the strict inequality \(P<\tfrac12\log\lambda\). If equality held inside [0,1], convexity would force linearity on the whole interval, contradicting that curvature. Set \(\delta=\tfrac12\log\lambda-P>0\). By (5) and g≥cλ^r, for all sufficiently large M, uniformly r≥1,
\[
       \boxed{\quad \|\widehat c_{M-1}\|_\infty
                     \le C e^{-\delta r/2}.\quad}              \tag{7}
\]
The relative version
\(\|\widehat c_{M-1}\|_\infty/\|\widehat c_{M-1}\|_2
\le C e^{-\delta r/2}\)
also holds for a possibly larger fixed M threshold, by (4) exact ℓ² symmetry and the squared pressure lower bound. Consequently the normalized vector of next-to-top secular fibre Fourier coefficients is exponentially delocalized in this winding/dual index sense (its inverse participation ratio is at most C e^-δr). This is a selected actual whole-coefficient vector, not local spectral statistics of the return fibre or the unmarked original BGS target. The pressure gap may be extremely small at τ=10^-80, but is fixed and positive.


## 4. Complete pure-primitive top secular Fourier vector has the Gauss law

This extension combines §§1–3 with the independently audited **all-period exact primitive-only trace repeat deletion**. It is a full signed coefficient result across every actual invariant twist at return clock r (not merely the separately primitive-matched terms). Let \(p^\circ_j(y)\) be the full return trace \(p_j(y)\) at physical clock jr but retaining only actual geometric primitive roots of least physical period exactly jr, with their original lifted twist character and original monodromy trace. (Primitivity here is for the one-step geometric map, not abstract return-map symbolic primitivity.) For every r,j≥1 and every y∈G_r, the repeat-deletion proof gives
\[
                 |p_j(y)-p^\circ_j(y)|
                 \le C\min(1,M e^{-c jr})                       \tag{8}
\]
for large M, with constants independent of r,j,y. Indeed the full root mark in the exact twisted return trace is a bare character on G_{jr}, which restricts to a character on each subgroup G_d of true least period d|jr. For repeated roots with exponent k≥3 the absolute inverse-stability proof needs only modulus≤1 of that mark. For k=2, the audited all-dimension, all-period signed same-root two-positive-charge cap (cross-tower action theorem §6 (11), primitive restriction) applies to the restricted character, and the ground/transverse power error is absolute. Thus precisely the same proof of the zero-twist repeat bound holds uniformly over these invariant twists, including arbitrarily large jr; no new spectral cap on twisted traces is needed.

Form the exact pure primitive exponential germ
\[
      D_y^\circ(z)=\exp[-\sum_{j\ge1}p_j^\circ(y)z^j/j]
                     =D_y(z)e^{E_y(z)},\qquad
       E_y(z)=\sum_{j\ge1}(p_j(y)-p_j^\circ(y))z^j/j.
\]
Both sides agree initially inside the unit disk, where trace bounds \(|p_j|\le M\) and (8) ensure convergence of the grouped logarithmic series. For each M,r, (8) makes E_y analytic on |z|<e^{cr} with constant zero at origin, so D_y^\circ continues exactly as D_y times a zero-free factor and has the same M physical return zeros including multiplicities. This extension is a grouped analytic identity, not an assertion of exterior absolute single-orbit convergence. Write \(D_y^\circ(z)=\sum_{k\ge0}c_k^\circ(y)z^k\).

Set s=e^{-cr}, and write \(e^{E_y(z)}=\sum_{l\ge0}g_l(y)z^l\), \(g_0=1\). By (8), the coefficientwise nonnegative majorant of the exponential minus one is \((1-s z)^{-CM}-1\), because \(|[z^j]E|\le CM s^j/j\). In particular for sM<1,
\[
 \sum_{l\ge1}|g_l(y)|\,M^l\le(1-sM)^{-CM}-1=:\mathcal E_{M,r}.
\]
Uniformly for \(M^2 s\to0\), the last expression is \(O(M^2s)\) by \(-\log(1-sM)\le 2sM\). For the top coefficient at k=M, **exact self-inverse closure of the native characteristic polynomial** gives \(|c_{M-l}(y)|=|c_l(y)|\le\binom Ml\le M^l\), so convolution with the analytic zero-free factor yields
\[
     \sup_y |c_M^\circ(y)-c_M(y)|
                \le \mathcal E_{M,r}=O(M^2 e^{-cr}) .           \tag{9}
\]
This avoids the exponentially large 2^M loss of a generic coefficient estimate. More generally for every 0≤h≤M, use
\(\binom M{h+l}/\binom Mh\le M^l\) for allowed l to obtain the uniform normalized complement estimate
\[
  \sup_y \frac{|c_{M-h}^\circ(y)-c_{M-h}(y)|}{\binom Mh}
               \le\mathcal E_{M,r}.
\]
For the coefficients beyond the native degree, using \(l=k+j\) and \(|c_{M-j}|\le M^j\), for every k≥1,
\[
                 \sup_y|c^\circ_{M+k}(y)|
                    \le M^{-k}\mathcal E_{M,r}.                 \tag{10}
\]
The pure-primitive germ need not itself be a polynomial, but its almost exact closure at high complementary indices is uniform over all twists.

In particular choose any sequence r=r_M with \(M^2 e^{-c r_M}\to0\), e.g. a sufficiently large constant times log M with a diverging additional margin, or r/log M→∞. Combining (1),(3),(9) with Parseval gives the complete top-degree **signed primitive exponential coefficient** in Fourier norm:
\[
 \left\|\widehat c_M^\circ-
         c_M(0)\widehat\varphi_r\right\|_{\ell^2(\widehat G_r)}
           \le \mathcal E_{M,r}.
                                                               \tag{11}
\]
Since the comparison vector has ℓ² norm 1, its squared-modulus distribution is exactly uniform on the full g-element group. Cauchy–Schwarz implies
\[
 \sum_{\xi\in\widehat G_r}
   \left|\,|\widehat c_M^\circ(\xi)|^2-\tfrac1g\,\right|
         \le (2+\mathcal E_{M,r})\mathcal E_{M,r}\longrightarrow0.
                                                               \tag{12}
\]
After normalizing the left coefficient distribution to mass 1 the same total variation conclusion follows. Thus uniformly over **every** winding subset E⊂\widehat G_r, its squared amplitude mass in this full signed top coefficient equals |E|/g+o(1). No assumptions of matched orbit selection, independent primitive phases, or pointwise error relative to g^-1/2 are made. This uniform result uses both exact twist determinant arithmetic and sign-sensitive repeat suppression, and is a genuine phase constraint on the entire primitive-convolution top-degree coefficient at physical clock rM.

The output is a return secular coefficient at auxiliary level M, clock rM. Formula (6) can turn it into an exact grouped nonlinear trace identity, but cannot identify an original dimension-N trace at physical clock m from it: the lower-degree terms remain fully present and the lifted twists group many different primitive roots. In particular (11)–(12) are not a bound on p_M(y=0), not an individual distinct-primitive interference estimate, and not the unmarked BGS limit. Independent audit requested of the character-restricted repeat argument, coefficientwise majorant, binomial normalization and TV (11)–(12).


The independently audited scalar-ground replacement of the primitive-only note §5 strengthens this entire section further without any new marked cancellation: for every lifted character, the absolute primitive root error of replacing each \(\beta_{\gamma,M}\) by its exact ground eigenvalue \(\alpha_{\gamma,M}\) is bounded by \(C(.175\lambda/\sqrt5\,e^{C/M^2})^{jr}\), uniformly in the character. This follows from the ground/transverse norm, primitive count O(\(\lambda^{jr}/(jr)\)), and unstable product \(\Lambda\ge5^{jr}\); the fixed base is <1 for large M. Thus (8) holds, with a possibly smaller c, using **only exact scalar ground primitive amplitudes** for \(p_j^\circ\), and every coefficient estimate (9)–(12) follows verbatim. The exact spectral action and all dimension-dependent ground corrections are retained; no finite-order WKB phase is substituted. Consequently the complete scalar-ground primitive-convolution top coefficient itself has the same exact asymptotic Gauss Fourier distribution uniformly over all winding subsets.
