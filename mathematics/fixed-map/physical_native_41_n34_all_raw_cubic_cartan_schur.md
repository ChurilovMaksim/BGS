# Companion: literal Cartan interval norm at \(N=41^{34}\)

This proves the operator estimate used in [All native rails: third ordered Taylor coefficient](physical_native_41_n34_all_raw_cubic.md). Use exactly the \(p,N,R,k,m\), raw table, Weyl convention, and useful notation from §1 there. For every contiguous interval \(I\) of physical dates in \(\{0,\ldots,m-1\}\) it gives
\[
B_I=\sum_{j\in I} M^j A M^{-j},\qquad \|B_I\|_\infty\le A_*,
\qquad A_*<1.785\cdot10^{32}. \tag{15}
\]
The rational \(A_*\) is specified in §6 below and evaluated by the annex's [exact verifier](../../computations/verification/replay_native_n34_all_raw_cubic.mjs). No independent weights, change of original interval start, asymptotic exponential-sum input, or assumption about a solely primitive path is used.

## 1. Split positions and exact Fourier interval weight

The determinant of \((u,v)\mapsto(u+rv,-(u-rv)/(2r))\) is one. The split intertwines \(S\) with \(\operatorname{diag}(\lambda,\lambda^{-1})\). It is implemented on Weyls by a unitary: the two image Weyls \(X',Z'\) obey \(X'Z'=e_N(1)Z'X'\) and have \(N\)-th powers \(1\). Starting from a \(Z'\)-eigenvector of eigenvalue \(1\) and applying negative powers of \(X'\) produces an orthonormal clock basis of all \(N\) eigenvalues; such a vector exists by starting with any eigenvector and cycling the eigenvalue. In that basis the image generators act as the original shift and clock. The exact product phases then identify every split Weyl. This establishes invariance of the norms and does not erase any Weyl phase. The p-adic choices are fixed by \(r\equiv17\bmod p\) and \(\rho=\lambda^5\), with
\[
\log\rho=p\epsilon,\qquad \epsilon\in\mathbb Z_p^\times .
\]

Fix a raw label and one of its five physical date residues. Its contribution, with the coefficient in (2) temporarily removed, is
\[
T=\sum_{j\in J} D_{(a\rho^j,b\rho^{-j})},
\]
where \(a,b\) are units, and \(J\) is the corresponding contiguous principal-index interval of length at most \(k\). The dilation \(V_g f(x)=f(g^{-1}x)\) satisfies \(V_gD_{(a,b)}V_g^{-1}=D_{(ag,b/g)}\). On the position orbit \(p^v c\rho^j\), with \(c=1,\ldots,40\) and \(0\le v\le33\), an orthonormal basis of dilation characters has values
\[
(R/p^v)^{-1/2} e_R(\theta j),\qquad \theta=0\bmod p^v
\]
on that orbit and zero off it. There are \(R/p^v\) positions in the orbit, since \(\rho\) is a principal-unit generator; the origin \(x=0\) is a separate one-dimensional orbit. The absolute multiplier for the matrix entry from frequency \(\theta\) to \(\theta'\) is exactly
\[
 w(h)=\frac{1}{R}\left|\sum_{j\in J} e_R(-hj)\right|,\qquad h=\theta'-\theta .
 \tag{16}
\]
Indeed the dilation eigenvalues supply the summands in (16), and the rest of the matrix element is the same bare Weyl matrix element for each \(j\). The interval's actual start introduces only a common phase at fixed \(h\) and no change of the magnitude. If \(|h|_R\) denotes the least centered absolute representative, the geometric sum gives \(w(h)\le \min(\mu,1/(2|h|_R))\) for \(h\ne0\), and \(w(0)\le\mu\), where \(\mu=k/R\).

## 2. Primitive entries and dual occupancy

Suppose \(x=c\bmod p\), with nonzero \(c\) and \(c+a\), so both positions are primitive. Write \(c_{\rm out},c_{\rm in}\) for nonzero representatives of \(c,c+a\). The product of the two state normalizations is \(1/R\); after taking out the weight (16), the matrix element is the complete sum on the disk of the phase
\[
\Phi(x)=b(x+a/2)+(\theta/\epsilon)\log((x+a)/c_{\rm in})
                     -(\theta'/\epsilon)\log(x/c_{\rm out})\pmod{p^{34}} .
\]
This follows from \(e_R(\theta \log(x/c)/\log\rho)=e_N((\theta/\epsilon)\log(x/c))\). Its derivative is
\[
\Phi'(x)=\frac{b x^2+B x-a\theta'/\epsilon}{x(x+a)},\qquad
B=ba-h/\epsilon,\qquad
\Delta=B^2+4ba\theta'/\epsilon . \tag{17}
\]
All denominator factors are units on the disk. Stationarity in this fixed first residue restricts \(h\) to one class modulo \(p\) in any row (coefficient of \(h\) in the numerator \(-c/\epsilon\)) and any column (substitute \(\theta'=\theta+h\), giving \(-(c+a)/\epsilon\)). At a double stationary residue \(B=-2bc\bmod p\). The derivative of \(\Delta\) in \(h\) is \(4bc/\epsilon\bmod p\) in the row, and \(4b(c+a)/\epsilon\bmod p\) in the column; both are units. Consequently \(\Delta=0\bmod p^j\) restricts \(h\) to at most one finer class modulo \(p^j\) in each row or column, by simple-root lifting inside the specified first residue. The complete-sum sizes, including the zero nonstationary cases, are given in §4.

## 3. Nonprimitive entries, fixed tag, and origin

A Weyl with a unit shift cannot connect two positions both zero modulo \(p\). First consider output \(x=p^v y\) with \(1\le v\le33\) and \(y=c\bmod p\ne0\), so the input \(x+a\) is primitive. Its output frequency satisfies \(p^v\mid\theta'\). Subtracting a constant and factoring \(p^v\) from the phase leaves a phase modulo \(p^{n_v}\), \(n_v=34-v\), on the fixed unit \(y\)-disk. Its derivative is
\[
\frac{b p^v y^2+B y-a(\theta'/p^v)/\epsilon}{y(a+p^v y)} . \tag{18}
\]
For example, the initial phase uses \((\theta'/\epsilon)\log(y/c)\) for the nonprimitive state, and
\(\log((p^v y+a)/c_{\rm in})=\log(a/c_{\rm in})+\log(1+p^v y/a)\)
for the primitive state. Its normalization relative to \(1/R\) is \(p^{v/2}\).

Let \(d=\min(v,v_p(B),v_p(\theta'/p^v))\). If \(d\ge n_v-1\), use the trivial complete-sum bound \(p^{v/2+n_v-1}\), with \(h\) in the \(B=0\) class modulo \(p^{n_v-1}\). Otherwise phase differences on the fixed \(y\)-disk can be divided by \(p^d\), by the integral derivative (18) after division and termwise integration on the disk. The effective phase modulo \(p^{n_v-d}\) repeats \(p^d\) times on the original set of arguments. If \(d<v\), its derivative's numerator modulo \(p\) is either a nonzero constant or a nonconstant linear expression. The first is nonstationary and sums to zero; the second has at most one simple root in the disk. The resulting bound is
\[
 p^{v/2+d+\lceil (n_v-d)/2\rceil};
 \qquad h=\epsilon ab\bmod p^d. \tag{19}
\]
Here and below a residue modulo \(p^0\) imposes no restriction.

If \(d=v<n_v-1\), the effective exponent is \(w=34-2v\ge2\) and the numerator of the divided derivative is quadratic with unit leading term \(b\). The normalization and repeat count together are \(p^{3v/2}\). The following row and column restrictions hold in addition to the basic tag \(h=\epsilon ab\bmod p^v\).

* In a fixed row, \(\theta'\) is divisible by \(p^{2v}\). Along the tag class let \(h=h_{\rm tag}+p^v t\). Stationarity gives a unit linear coefficient of \(t\), and at a double stationary root the discriminant also has unit derivative in \(t\), by the same calculation with the fixed residue \(y=c\ne0\) as in (17).
* In a fixed column, the condition \(p^{2v}\mid\theta'=\theta+h\) puts \(h\) in a single class \(h_*+p^{2v}t\). If this is inconsistent with the tag class there is no contribution. Otherwise the coefficient \(B/p^v\) changes by a multiple of \(p^v\) per unit change in \(t\), and the constant term of the divided numerator changes by \(-a/\epsilon\). Thus the first stationarity and the discriminant have unit derivatives in \(t\) modulo \(p\). This allows at least as fine a class as the row argument.

In particular in both directions a simple stationary residue uses one class modulo \(p^{v+1}\) and discriminant valuation \(\ge j\) uses one class modulo \(p^{v+j}\) on the double root branch. Only precisions at most \(33\) are needed in §6. The block with primitive output and nonprimitive input has the same bounds by adjoint: \((a,b)\) changes to \((-a,-b)\) and \(ab\) is unchanged. At the position origin \(x=0\), the bare matrix entry between it and the appropriate primitive orbit has modulus \(R^{-1/2}\), hence the weighted entry has modulus \(\sqrt R\,w(h)\). Schur gives the origin block bound \(\sqrt R\,W(0,0)\), with \(W\) defined in §5.

## 4. Complete quadratic stationary sums at the needed precisions

We use the following elementary estimates for a phase modulo \(p^w\) on a fixed first residue, with derivative a quadratic numerator of unit leading coefficient \(b\) divided by a unit denominator of the form in (17) or (18) after normalization. The only \(w\)'s for the quadratic case are even; \(w\) also denotes the corresponding effective phase exponent after removing repeats. Integrals and expansions here are differences of phases within an integral residue disk.

Two elementary facts justify the digit splits. On a ball \(y=y_c+p^L u\), \(L\ge1\), the denominator and its inverse expand in \(\mathbb Z_p\) with degree \(j\) coefficients after the constant divisible by \(p^{Lj}\). For first-order high-digit expansions of a phase with integral derivative the higher-degree terms are zero modulo \(p^{2L}\): dividing the degree \(j\) term by \(j\) when integrating loses at most \(v_p(j)\), and \(jL-v_p(j)\ge2L\) for \(j\ge2\) at \(p=41\). More generally, if after dividing the derivative by its value at the center the integrated terms beyond the linear term are divisible by \(p\), the phase on that ball is its center value plus \(p^L\Phi'(y_c)(u+p g(u))\) with \(g\) an integral convergent series. The map \(u+p g(u)\) is a bijection on each finite \(p\)-power grid: its differences have the valuation of \(u-u'\). Summing a nontrivial additive character of that form over the ball gives zero when \(L+v_p(\Phi'(y_c))<w\).

In the simple root case for an exponent \(w\ge2\), split at depth \(\ell=\lceil w/2\rceil\). The high sum is zero unless the derivative vanishes modulo \(p^{w-\ell}\); in the fixed residue a simple root has one such class, which gives at most \(p^\ell\) in absolute value. A nonstationary disk vanishes by the same split (or the immediately preceding bijection). For \(w=2\), a split at depth \(1\) gives the bound \(p\) for *every* stationary first residue, whether simple or double. This is the special \(w=2\) bound.

For \(w>2\), write \(J_0=\lfloor w/3\rfloor\) and \(\nu=v_p(\Delta)\), where the centered quadratic numerator is \(b[(y-y_*)^2-\Delta/(4b^2)]\); allow \(\nu=\infty\). A double stationary residue is the residue of \(y_*\). Put \(z=y-y_*\), \(t_0=\Delta/(4b^2)\). For \(s_0=v_p(z)<\nu/2\), subdivide the shell into balls of depth \(L=s_0+1\). On each ball the derivative has valuation \(2s_0\); the normalized numerator has first-degree coefficient of valuation at least \(1\) and second-degree coefficient of valuation at least \(2\). Multiplying by the unit denominator expansion and integrating preserves \(p\)-divisibility of the higher phase coefficients, because \(p=41\). This gives exact cancellation whenever \(3s_0+1<w\). If \(\nu<2J_0\), the central ball \(z\in p^{\lfloor\nu/2\rfloor+1}\mathbb Z_p\) has derivative valuation \(\nu\). Its normalized numerator has a second-degree coefficient divisible by \(p\); the denominator expansion again yields integral higher coefficients still divisible by \(p\) after integration (in degree \(j\ge3\) the derivative coefficient is already divisible by at least \(p^{j-1}\) before dividing by \(j+1\)). It cancels because \(\nu+\lfloor\nu/2\rfloor+1<w\). For odd \(\nu<2J_0\) this covers the whole disk.

For even \(\nu=2j\), \(1\le j<J_0\), the remaining part has \(z=p^j u\) with \(u\) a unit. The derivative in \(u\) factors \(p^{3j}\) and the divided first-digit numerator is a unit multiple of \(u^2-t_0/p^{2j}\). Only at most two simple residue roots survive. At such a residue the normalized complete sum modulo \(p^{w-3j}\) costs \(p^{\lceil(w-3j)/2\rceil}\); there are \(p^{2j}\) repeats in \(u\) on the actual grid modulo \(p^{w-j}\). Thus the bound in this tier is \(2p^{\lceil(w+j)/2\rceil}\).

For \(\nu\ge2J_0\), every shell of depth \(<J_0\) cancels. Put \(z=p^{J_0}u\) on the remaining disk. The divided phase modulus is \(p^r\), \(r=w-3J_0\in\{0,1,2\}\). If \(r=0\) the phase is constant; if \(r=1\) it is a unit-coefficient cubic plus a linear term modulo \(p\), up to a constant. This follows by integrating the divided numerator \(b(u^2-t_0/p^{2J_0})\) and noting the denominator variation is divisible by \(p^{J_0}\); \(3\) is a unit, and the higher integrated coefficients remain divisible by \(p\). For \(r=2\), split \(u\) at one digit: there are at most two first residues where the quadratic derivative vanishes, and each contributes at most \(p\) from the high digit. Including repeated arguments, the common tier bound is
\[
 C_r p^{w-J_0-r},\qquad (C_0,C_1,C_2)=(1,12.474,2p). \tag{20}
\]
For \(r=1\), the finite constant is strict. The verifier examines all \(A\ne0,B\) in \(\mathbb F_{41}\) and the real cosine sum of \(e_{41}(Ax^3+Bx)\), with imaginary part exactly zero by \(x\mapsto -x\). It encloses \(\pi=16\arctan(1/5)-4\arctan(1/239)\) by rational alternating series, calculates cosines using degree \(36\) with explicit remainder \(4^{38}/38!\), and includes the integer rounding errors. The Machin identity follows by the equal positive real and imaginary parts of \((5+i)^4/(239+i)\). This finite table is the only cubic complete-sum numerical input; it is a strict rational enclosure for every involved coefficient, not empirical sampling.

## 5. Fourier mass of a dual class

Set \(h_0=\epsilon ab\bmod R\). For \(0\le d\le s\le33\) define the following upper bound on the weight in one class modulo \(p^s\), contained in the actual native tag class \(h=h_0\bmod p^d\) if \(d>0\):
\[
\begin{split}
 t_d&=\begin{cases}\mu,&d=0,\\ \min(\mu,1/(2|h_0|_{p^d})),&d>0,\end{cases}\\
 W(s,d)&=t_d+\frac{2+(15/4)(33-s)}{p^s},
\end{split} \tag{21}
\]
and take the minimum with \(2\mu+108/p^s\) whenever \(p^s\mu<1/4\). Here \(|h_0|_{p^d}\) is the least centered positive distance to zero in its congruence class; it is nonzero for every \(d>0\) since \(ab\) and \(\epsilon\) are units. The nearest representative in the class modulo \(p^s\) is bounded by the first term \(t_d\) in weight. The remaining centered representatives at distance level \(\ell\ge1\) are at least \((\ell-1/2)p^s\) from zero, at most two per level. Their harmonic sum contributes at most \([2+\log(R/p^s)]/p^s\). The verifier proves \(\log41<15/4\) and \(\log(2k)<107\) via finite lower exponential series. For the second form let \(A=(2\mu p^s)^{-1}>2\) and \(K=\lfloor A+1/2\rfloor\). Bounding weights by \(\mu\) through level \(K\) costs at most \(2\mu+1/p^s\), including the nearest term. Beyond this the decreasing harmonic integral costs at most \(p^{-s}\log[(R/(2p^s))/(A-1)]\le p^{-s}\log(2R\mu)\) when the tail is nonempty. This proves both formulas, including the shifted physical intervals.

## 6. Schur assembly and exact rational cap

For a fixed primitive orbit pair apply §4 with \(w=34\), use (21) for every row and column, and add bounds for the stationary cases. For general even \(w>2\) and repeat parameter \(v\), the following table specifies the factors used in the code and their allowed class precisions \(s\):
\[
\begin{array}{c|c|c}
\text{tier} &\text{weight before }W(s,d)&s\\ \hline
\text{simple} & p^{3v/2+w/2}&v+1\\
\nu=2j,\ 1\le j<J_0 &2p^{3v/2+\lceil(w+j)/2\rceil}&v+2j\\
\nu\ge 2J_0 & C_r p^{3v/2+w-J_0-r}&v+2J_0 .
\end{array}
\]
For the primitive case use \(v=d=0\). For \(w=2\) replace the entire table by \(p^{3v/2+1}\) at \(s=v+1\). These precision classes are valid even if we enlarge an exact tier to the corresponding minimum valuation condition. For fixed \((a,b)\), every primitive leading position residue has just one possible primitive residue at the other end, so the resulting scalar Schur cap applies to the whole primitive--primitive matrix. Let \(P_*\) be the rational sum of the table's terms with \(v=d=0\), computed with the rational square-root guard of the verifier. It satisfies \(P_*<1.743\cdot10^{29}\).

For a fixed nonprimitive valuation/residue orbit \(v=1,\ldots,33\), the Schur upper \(L_v(q)\) is the sum of:
1. the simple-linear terms from (19) times \(W(d,d)\) for \(0\le d<\min(v,n_v-1)\);
2. if \(v<n_v-1\), the quadratic table (including its \(w=2\) case) with \(w=34-2v,d=v\), weighted by \(W(s,v)\);
3. if \(v\ge n_v-1\), instead the trivial \(p^{v/2+n_v-1}\) term weighted by \(W(n_v-1,n_v-1)\).

In item 2 the weight's numerical tag is the actual \(h_0=-\epsilon q/(2r)\bmod R\); the same is true of every item with a positive tag depth. There is only one possible primitive leading residue incident to this particular nonprimitive block. For the mixed operator in one direction, outputs at the 40 residue orbits at each \(v\) and the origin are orthogonal. Therefore its squared norm is at most
\[
 D_q=40\sum_{v=1}^{33} L_v(q)^2+\bigl(\sqrt R\,W(0,0)\bigr)^2. \tag{22}
\]
In the other direction the adjoint argument gives the same cap. Their combined mixed matrix has these two off-diagonal blocks and zero diagonal blocks, so its norm is their maximum, not their sum. For half-integral powers in (22) the verifier rounds \(\sqrt{41}\) up to \(6.403125\). Define \(M_q\) to be the next integer multiple of \(10^{27}\) strictly above the square root of the resulting rational \(D_q\). The verifier prints these twelve caps individually.

For a fixed raw rail the five date residues have distinct nonzero first split residues. The mixed blocks out of the zero-mod-\(p\) space therefore have disjoint primitive outputs, and those into that space have disjoint primitive inputs. In each direction their combined bound is \(\sqrt5\,M_q\), by the squared-sum inequality on the disjoint side; the off-diagonal matrix still costs a maximum. Combining the five primitive--primitive blocks costs at most \(5P_*\). Finally sum the actual raw rails by triangle, using the rounded raw masses in §2 of the main annex. The verifier checks the weighted \( \sum_{\text{raw }u,v} c_{u,v}^+ M_{u^2-2v^2}<7.93\cdot10^{31}\), where \(c_{u,v}^+\) denotes the individual rounded mass in that section. The uniform interval bound (15) follows with the precise rational choice
\[
 A_*=5(1.151)P_*+
   (2.23607)\sum_{\text{raw }u,v}c_{u,v}^+M_{u^2-2v^2}
   <1.785\cdot10^{32}, \tag{23}
\]
since \(2.23607>\sqrt5\). This proves the claimed bound with all norm tags and with the full nonprimitive and origin components. No uniform estimate at other dimensions or other clock lengths is implicit.
