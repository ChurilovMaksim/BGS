# Mixed-depth curvature of the actual 41-adic generator and a quadratic spectral freedom quota

This note strengthens the growing lower bound in the native mixed spectral matroid theorem (SHA-256 `616b574f061673cc3416d831661dd87fcca676796f249ae9b81a1f5f8c25c16c`). Its exact rank formula, product symmetry and field transfer are used unchanged. The new input is the valuation and leading residue of an actual **four-corner rectangle with two different digit depths**. Pointwise first-gap bounds alone would not survive this subtraction.

## Result

At $N=41^n$, choose a native Jacobi base branch $\beta$, and two distinct depths $A=41^i<B=41^j$, $1\le i<j\le n-1$. Write $\vartheta_{ab}$ for the four true normalized generator roots with this base branch and tile indices $aA/41+bB/41$, $a,b\in\{0,1\}$. In the local uniformizer convention of [TRACE-826](physical_native_41_late_clock_gaussian_plateau.md) §§3.1--3.3 and [TRACE-1474](native_all_level_projective_independence_late_haar_plateau.md),
$$ v_\pi(\vartheta_{11}-\vartheta_{10}-\vartheta_{01}+\vartheta_{00})=A+B-2-s_\beta. \tag{1} $$
After dividing by $x_A x_B$, where $x_Q=(\zeta_N^Q-1)/\eta$, the leading residue is the normalized leading residue of twice the base quadratic coefficient $2\beta_2$ (at valuation $-s_\beta$). Thus the physical generator linear form with coefficients $1,-1,-1,1$ has fractional $41$-adic valuation numerator $A+B-s_\beta$ over $40\cdot41^{n-1}$, whenever $s_\beta\in\{1,\ldots,7\}$. The distinct-depth pairs are additional to the previously controlled repeated-depth triples.

Put
$$ H(n)=23n-11+11\binom{n-1}{2}. $$
For each nonempty finite set $I$ of native levels the joint generator-frequency rank $f(I)$ satisfies
$$ f(I)\ge 1+\sum_{d\in I}H(n_d). \tag{2} $$
Consequently **every arbitrary selection** of at most $H(n)$ actual fixed-$\tau$ Floquet eigenvalues from each $N=41^n$, with one further arbitrary eigenvalue permitted in any one block, is jointly algebraically independent over $\overline{\mathbb Q}$. This holds on the whole tower in the finitary sense. In particular at one level the guaranteed quota grows as $(11/2)(\log_{41}N)^2+O(\log N)$; it is a guaranteed lower bound, not a purported exact generator rank or independence of the whole complete spectrum. All Laurent-injectivity and unrestricted finite charge-library interpolation consequences of the earlier theorem apply at this larger quota.

## The open-child rectangle, without subtracting unknown leading residues

Use the common $\pi=\zeta_N-1$, $v_\pi(\eta)=1$ at the fixed 41-adic place. Write $T_Q(u)=\zeta_N^Q u+x_Q$; it is exactly the translation of the child coordinate by one digit, with $v_\pi(x_Q)=Q-1$. Let $f(u)$ be the zero-lower-tile branch of the genuine **length $A$** path for $\beta$. Its first divided differences on its disk have valuation $m_\beta$, and all its second divided differences have valuation $-s_\beta$ with the *same* leading residue as $\beta_2$, including repeated arguments. These are precisely the uniform assertions of TRACE-826 §3.2 and do not assume three or more analytic derivatives under gluing. The four arguments below are in its disk, as $A-1$ is at least the required radius valuation.

Set $x=x_A$, $y=x_B$, $r=T_A(y)=x+y+\eta xy$. For ordinary divided differences the exact identity is
$$ f(r)-f(x)-f(y)+f(0)
 =xy\left(f[0,x,r]+(1+\eta y)f[0,y,r]+\eta f[x,r]\right). \tag{3} $$
Indeed subtract $y f[0,y]$ from $y(1+\eta x)f[x,r]$ and vary the two arguments of $f[x,r]-f[0,y]$ one at a time through $f[0,r]$. The first two second differences on the right have identical nonzero normalized residues, and $1+\eta y$ has residue one. Their sum has residue twice the original residue, still nonzero in characteristic $41$. The third term has strictly larger valuation $1+m_\beta$. This proves (1) with its asserted leading coefficient for the ideal four children $f(T_A^a T_B^b(0))$.

## Why the true joined four-corner observable retains the same leading coefficient

The correction $E$ at any join of size $Q$ is Tate analytic on $v_\pi(u)\ge Q-1$ with Gauss valuation at least $3Q-32$, and its first divided differences there have valuation at least $2Q-31$ (TRACE-826 §3.2). For each $a=0,1$ let $F_a(u)$ be the branch of the size-$B$ path with tile index $aA/41$. At the joins $A<Q<B$ its higher digits are all zero, whose exact affine child substitution is the identity. Telescoping the joins therefore gives, at both $u=0$ and $u=y$,
$$ F_a(u)= f(T_A^a(u))+\sum_{Q=A,\,41A,\ldots,B/41} E_{Q,a}(u). $$
At $Q=A$ the shift $T_A^a$ is already displayed in the main term; its correction is an analytic function of the *parent* coordinate $u$. For each of these errors, the $b$-difference $E_{Q,a}(y)-E_{Q,a}(0)$ has valuation at least $(B-1)+2Q-31$. This is strictly greater than $A+B-2-s_\beta$, because $A-30+s_\beta>0$. No cancellation between the errors for the two values of $a$ is assumed.

At the join $Q=B$ the child coordinate is exactly $T_B^b(0)$; all higher digits are zero. The *separate pointwise* errors from this and higher joins have valuation at least $3B-32>A+B-2-s_\beta$. These are the only errors which may be bounded pointwise without a $b$-difference. Together the estimates compare the four actual roots with (3) at strictly higher order, proving (1) for the actual glued matrix, not for opened tiles.

## Distinct conductors and independent physical eigenvalues

The factor from normalized roots back to scaled generators is a common $41$-adic unit times $41^n\eta^2$ since the four coefficients sum to zero. This adds $2$ to the numerator and an integer to the valuation. For $s=1,\ldots,7$ the numbers $A+B-s$ are positive, below $40\cdot41^{n-1}$, and prime to $41$. For each pair of depths there are eleven linearly independent initial forms across these seven grades: when $s=1,3,5,6$ both real and pure quadratic residue lines for the true $\beta_2$ occur, as proved from the exact discriminant table in the precursor. The common nonzero residue factor from $2x_Ax_B$ does not change this dimension.

Here is a direct disjointness check. Within the new and old curvature grades (two powers with repetitions allowed), equality of two numerators forces equality of $s$ by reduction modulo $41$; unique base-41 expansion of $41^i+41^j$, allowing a digit $2$ on the diagonal, then gives the same unordered depth pair. The first-derivative grades $Q+m+1$ have residues $9,\ldots,16$ modulo $41$, disjoint from $-s=34,\ldots,40$. The base grades are $2,\ldots,9$, with $9$ potentially sharing a residue but never equal to a higher first grade. Distinct dimension levels again have different reduced 41-primary denominators. In a rational linear relation the minimum valuation terms therefore belong to one level/grade; there are at most two and their initial lines are independent over $\mathbb F_{41}$. The single additional original generator eigenvalue at integer valuation, as in the precursor, accounts for the one common $+1$. There are $\binom{n-1}{2}$ genuinely mixed depth pairs in addition to the prior $23n-11$ forms. This proves (2). The specified-selection conclusion follows from the precursor's exact rank/Hall criterion applied to every subset of blocks. No quantitative Heisenberg-clock or BGS universality conclusion follows.
