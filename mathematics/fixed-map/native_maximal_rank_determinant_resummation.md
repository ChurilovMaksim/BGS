# Determinant resummation of the maximal-positive-gap contribution

**BGS-TRACE-1023.**
Consider the literal zero-character fixed map \(U=U_N\) at \(\tau=10^{-80}\), \(N=41^n\). The convention for the original signed dictionary expansion, elementary insertion order, eligibility, geometric overlap truncation and rank-one sewing is that of [the three-cycle theorem](native_foreign_three_cycle_cancellation.md). We study its maximal-positive-gap part, with exactly one positive shore at each of the \(k\) arrivals. Orders satisfy \(1\le k\le14\), the canonical clock has \(w(m/N)=16(1-4|m/N-3/2|)_+^2\), and \(L=\lceil 7m/100\rceil+O(1)\). A bounded integer change of \(L\) may depend on \(m\).

**Result.** There is an explicit \(N\)-dimensional determinant ratio that generates every cycle count of the complete maximal-positive-gap coefficient, including the actual signed collar insertions. Setting its lower foreign strings to zero generates the no-foreign coefficient in the same scope. The zero-insertion specialization is a scalar reparameterization of characteristic-polynomial ratios of \(U\). On conjugate contours the inserted matrix pencil has a positive quadratic correction and a Hermitian linearization. These are signed identities after the controlled sewing approximation, not an estimate of the fixed-clock coefficients or a cancellation of the complete Heisenberg remainder. In particular shorter positive-gap rank, the exact complementary Boolean event, and the full form factor are not evaluated.

## 1. Roots, bare cycles and the class sum

Write \(U=\sum_v W_v\), \(W_v=\kappa_vF_v\), \(p_v=|\kappa_v|^2\), \(B=\sum_vp_vW_v\), \(\gamma=\sum_vp_v^2\), and \(\operatorname{tr}_N=N^{-1}\operatorname{Tr}\). For each \(m,L\) put \(M=m-kL>0\). One fixed rooted cyclic labeling has upper successor \(\alpha=(1\,2\,\ldots\,k)\); sum over the \(k\)-cycles \(\beta\) as lower successors and put \(\pi=\beta^{-1}\alpha\). For the root convention choose label 1 at the first lower-ordered log factor, then label in upper cyclic order. The trace-log factor \(1/k\) remains after both physical roots are restored; no second independently distinguished upper label is chosen. Hence the trace-log sign and rooting give \((-1)^k m^2/k\); \(m^2/N^2\) is absorbed into the canonical weight \(f(m/N)=(m/N)^2w(m/N)\). The remaining paired-core factor is \(N^{-k}\prod_C\operatorname{Tr}(\text{cycle }C)\), with ordinary matrix traces. This is equivalent to \(N^{c-k}\) times a product of \(c\) normalized traces, and avoids changing the normalization when introducing a larger auxiliary matrix.

Let \(x,y\) mark upper and lower duration. Set
\[
 F_0=xU(I-xU)^{-1},\qquad G_0=yU^*(I-yU^*)^{-1},\qquad H=F_0+G_0.
 \tag{1}
\]
With all collar insertions absent, selecting the positive shore at each arrival gives \(F_0\) or \(G_0\) in its sewn cycle. The sum over these binary choices gives \(\operatorname{Tr}H^\ell\) for a cycle of length \(\ell\). All-one-shore schedules have no \([x^M y^M]\) coefficient for \(M>0\). Thus the bare weighted skeleton before diagonal extraction is
\[
 Z_k(H;1)=\frac{(-1)^k}{kN^k}
           \sum_{\beta\text{ a }k\text{-cycle}}
                \operatorname{Tr}(H^{\otimes k}R_{\beta^{-1}\alpha}).
 \tag{2}
\]
For a matrix \(X\) of any auxiliary dimension and an indeterminate \(v\), define \(Z_k(X;v)\) by the same formula with each sewn trace product multiplied by \(v^{c(\pi)}\). The denominator is still \(N^k\).

Here is the exact class identity. Schur–Weyl character decomposition gives \(\operatorname{Tr}(X^{\otimes k}R_\sigma)=\sum_\lambda s_\lambda(X)\chi_\lambda(\sigma)\). The \(k\)-cycle conjugacy-class sum is central and acts on the irreducible representation \(\lambda\) by \((k-1)!\chi_\lambda(\alpha)/f^\lambda\); this scalar follows by taking its trace there. Thus (2) becomes
\[
 Z_k(X;1)=\frac{(-1)^k(k-1)!}{kN^k}
       \sum_{j=0}^{k-1}\frac{s_{(k-j,1^j)}(X)}{\binom{k-1}{j}}.
 \tag{3}
\]
The usual \(k\)-cycle character formula leaves just the hooks, with signed character \((-1)^j\) and dimension \(\binom{k-1}{j}\); see [Stanley, *Factorization of permutations into n-cycles*, §2](https://math.mit.edu/~rstan/pubs/pubfiles/47.pdf). Both occurrences of the character in the class calculation have the same sign, so it is squared in (3). Equivalently, (3) follows by the power-sum Frobenius character identity and Schur orthogonality. The class calculation itself is standard; the use here is the signed sewing resummation.

For a formal order variable \(z\) define
\[
 \mathcal R_X(t,z)=\frac{\det(I-tzX/N)}{\det(I+(1-t)zX/N)},\qquad
 \mathcal G_X(z,v)=\int_0^1\big(\mathcal R_X(t,z)^v-1\big)\,dt .
 \tag{4}
\]
The integral is coefficientwise. The hook identity
\(\det(I+wX)/\det(I-uX)=1+(u+w)\sum_{a\ge1,b\ge0}s_{(a,1^b)}(X)u^{a-1}w^b\)
has the following elementary coefficient proof. With \(h_j,e_j\) the complete and elementary symmetric functions, the coefficient of \(u^a w^b\) for \(a,b\ge1\) on the right is \(s_{(a,1^b)}+s_{(a+1,1^{b-1})}=h_a e_b\) from the hook Jacobi–Trudi formula; the two pure edges give \(h_a\) and \(e_b\). These are exactly the product coefficients on the left. Using \(u=-(1-t)z/N\), \(w=-tz/N\) and the beta integral yields
\[
 [z^k]\mathcal G_X(z,v)=Z_k(X;v)/(k-1)!.
 \tag{5}
\]
For integer \(v\ge1\) use \(X\otimes I_v\), whose \(\ell\)-th trace is \(v\operatorname{Tr}X^\ell\); the denominator in (2) remains \(N^k\), not \((Nv)^k\). Then (5) with an indeterminate \(v\) follows coefficientwise by polynomial identity. In particular
\[
 [v^c]\mathcal G_X=\frac1{c!}\int_0^1(\log\mathcal R_X)^c\,dt,\quad c\ge1,\qquad
 \log\mathcal R_X=\sum_{\ell\ge1}
 \frac{z^\ell\operatorname{Tr}X^\ell}{\ell N^\ell}
       \big((-1)^\ell(1-t)^\ell-t^\ell\big).
 \tag{6}
\]
Under \(t\mapsto1-t\) an \(\ell\)-th term changes by \((-1)^{\ell+1}\), so \([v^c z^k]\) is zero for odd \(k-c\), as also follows from the even permutation \(\pi\).

In the original normalization use (5) to recover \(Z_k\) by multiplying each coefficient by \((k-1)!\). This inverse Borel operation may be written formally as \(\int_0^\infty e^{-u}\mathcal G_X(uz,v)\,du/u\), not as an asserted integral of the untruncated determinant ratio. Truncate at \(k\le14\), substitute \(z=(xy)^L\) separately for each \(m,L\), and take \([x^m y^m v^c]\), finally summing with \(f(m/N)\). Equivalently use \([x^M y^M]Z_k(X;v)\) at each order. The formal Borel step does not introduce a phase or map average.

## 2. Exact local collar extension and a binary transfer

In a maximal-positive schedule let \(s_i=1\) when the arrival \(\beta(i)\) has positive upper gap, and \(s_i=0\) otherwise. Write \(s'=s_{\pi(i)}\). The outgoing lower gap at \(i\) is nonpositive when \(s_i=1\); the outgoing upper gap is nonpositive when \(s'=0\). The preceding and following middle connectors meet in the actual reverse chronological cycle as
\[
 \cdots E_{\pi(i)}^*D_iE_i^*D_{\pi^{-1}(i)}\cdots.
 \tag{7}
\]
An effective lower suffix string of length \(t_l\ge1\) is either the overlap of width \(t_l\) with the opposite guard unaltered or width \(t_l-1\) with its predecessor substituted. These have the same ordered weighted letters after the substitution is moved into the adjacent string, with plus and minus signs. At width zero the negative term is precisely the genuine-foreign touching equality, not a natural closure. Upper strings obey the adjoint rule. A natural closure needs both gaps zero at one target, hence does not occur in this maximal-positive class. Since an opposite positive gap has its own preceding unmatched step, a different string cannot consume the same step. The letter-string geometry is unchanged by the two alternative choices: the rightmost factors of the excess prefix and the tested predecessor are adjacent in (7). No noncommuting factor is moved across a resolvent.

Let \(P_t=W_{v_1}\cdots W_{v_t}\) for the iid ending-suffix grades of label \(i\) counted backwards, with \(P_0=I\). Effective upper and lower strings leaving the same source occur adjacent as \(P_{t_u}^*P_{t_l}\) in (7). Their average is exactly
\[
 \mathbb E(P_{t_u}^*P_{t_l})=
 \begin{cases}
  \gamma^{t_u} B^{\,t_l-t_u}&t_l\ge t_u,\\
  \gamma^{t_l}(B^*)^{\,t_u-t_l}&t_u\ge t_l .
 \end{cases}
 \tag{8}
\]
Indeed the common prefix cancels as an ordered \(P^*P\), producing \(\prod p_{v_j}\), and the residual independent suffix factors average to the displayed ordered product of \(B\)'s. Every initial prefix copies at most one ending suffix, because only one shore can overlap at an arrival in this rank. Thus (8) uses precisely the independent original paired grade law at a source; other sources are independent. Treating shared copies as independent here would replace \(\gamma^{\min(t_u,t_l)}\) incorrectly.

Define
\[
 \begin{aligned}
 F_1&=x(U-yI)(I-xU)^{-1},&G_1&=y(U^*-xI)(I-yU^*)^{-1},\\
 R_x&=(B^*/x)(I-B^*/x)^{-1},&R_y&=(B/y)(I-B/y)^{-1},\\
 R_{xy}&=\frac{\gamma/(xy)}{1-\gamma/(xy)}(I+R_x+R_y),\\
 F&=F_0+R_yF_1,&G&=G_0+G_1R_x,&
 C&=G_1(R_{xy}-R_xR_y)F_1 .
 \end{aligned}
 \tag{9}
\]
To see the exact fugacity convention, for a lower effective length \(t_l>0\) the opposite upper positive gap sums as
\[
 y^{-t_l}\!\left(\sum_{a\ge1}x^a U^a
          -xy\sum_{a'\ge0}x^{a'}U^{a'}\right)=y^{-t_l}F_1 .
\]
The second term consumes its last step and decreases the actual lower overlap width by one; it is this simultaneous change that gives \(xy\). The upper mirror gives \(x^{-t_u}G_1\) on the other side of the insertion. At length zero the opposite gap is \(F_0\) or \(G_0\) with no substitution. The double-positive-length portion of (8) sums to \(R_{xy}\); this follows by summing the common minimum geometrically and then either excess.

The local transfer on the state \(s\) with row successor \(s'\) and column \(s\) is
\[
 \mathcal T=\begin{pmatrix}G&GF+C\\ I&F\end{pmatrix}.
 \tag{10}
\]
The four entries have a direct geometric meaning. At \(00\) only the upper nonpositive string and its opposite lower propagation are assigned to source \(i\), giving \(G\); at \(11\) only the lower string and its opposite upper propagation are assigned, giving \(F\). At \(01\) (row 0, column 1) both occur, in the order
\[
   G_0F_0+G_1R_xF_0+G_0R_yF_1+G_1R_{xy}F_1=GF+C .
\]
At \(10\) neither occurs and the factor is \(I\). Every positive propagator in (7) is assigned exactly once to the opposite nonpositive source. This yields the original reversed matrix order when multiplying (10) around \(\pi\), not just an equality of scalar factors. Summing binary supports in a cycle now gives \(\operatorname{Tr}_{2N}\mathcal T^\ell\). Formulae (3)–(6) therefore apply with \(X=\mathcal T\), with normalization \(N\) unchanged.

In the signed overlap cutoff proof effective lengths at its edge can be discarded by choosing the graph cutoff one place below it, so that each retained length has both geometric alternatives. After sewing, (9) is a convenient asymptotic extension of the remaining fixed length truncation. On \(|x|=|y|=e^{-1/N}\), \(\|B\|_{\rm op}\le\sum p_v|\kappa_v|\le\sqrt{\gamma}\), and (8) is bounded by \((\sqrt\gamma)^{t_u+t_l}\). The finite cutoff tail is thus smaller than any prescribed inverse power by choosing its fixed threshold large. The free resolvents have only polynomial norm costs at these radii and there are at most 14 elementary factors. Coefficient extraction also costs at most a fixed constant from the radii at \(m\asymp N\). This extension must not be used to sum arbitrarily high \(k\)'s after allowing infinitely long negative powers. One can instead retain both length sums finite everywhere in (9)–(10), adjusting \(R_{xy}\) to the corresponding finite double sum; the same algebra below remains exact. The asymptotic error also includes the already proved signed eligibility and core replacement errors.


## 3. Reduction back to the physical dimension

For any formal scalar \(a\), a noncommutative Schur complement gives the exact identity
\[
 \det_{2N}(I+a\mathcal T)
  =\det_N\big(I+a(F+G)-a^2C\big).
 \tag{11}
\]
Indeed use the invertible constant term \(I+aF\) of the bottom-right block. Multiply the upper Schur complement on its right by \(I+aF\): the product is
\((I+aG)(I+aF)-a^2(GF+C)=I+a(F+G)-a^2C\).
There is no use of \(FG=GF\). Substituting (11) in (4) gives the promised \(N\)-dimensional determinant ratio with slots \(a=-tz/N\) and \(a=(1-t)z/N\). Equations (5)–(6) generate the elementary order and sewing-cycle count without enumerating cycle types.

For the genuine-foreign coefficient at this rank, subtract the result from setting all lower effective strings to zero: \(R_y=R_{xy}=0\) in (9), with upper strings retained. Then \(F=F_0\), \(G=G_0+G_1R_x\), and \(C=0\). There is no natural closure at maximal positive rank; consequently this subtraction is exactly the no-genuine-foreign complement in the stated scope. Setting all strings to zero gives \(F+G=H\) and \(C=0\).

For bare \(H\), the characteristic-polynomial reduction is particularly simple. Since
\[
 H=(1-xy)(I-xU)^{-1}(I-yU^*)^{-1}-I,
\]
multiplication by the resolvent denominators turns \(I+aH\) into
\[
 [1+(1-2a)xy]I-(1-a)(xU+yU^*).
\]
Choose the scalar branch \(d=d(a,xy)\), equal to 1 at \(xy=0\), satisfying
\[
 d^2-[1+(1-2a)xy]d+(1-a)^2xy=0.
\]
Then with \(\widetilde x=(1-a)x/d\) and \(\widetilde y=(1-a)y/d\),
\[
 \det_N(I+aH)=d^N
 \frac{\det(I-\widetilde x U)\det(I-\widetilde y U^*)}
      {\det(I-xU)\det(I-yU^*)}.
 \tag{12}
\]
This is a formal identity near \(x=y=0\) for the bare sector; it is not an assertion of a single Taylor expansion at that point for the inserted Laurent series. The latter is evaluated by the annulus and coefficient prescription of §2.

## 4. Conjugate-contour positivity and its limitation

Let \(y=\bar x\), \(|x|=\rho\), with \(\sqrt{\gamma}<\rho<1\). Then \(G_0=F_0^*\), \(G_1=F_1^*\), \(R_x=R_y^*\). For each eigenvalue \(u\) of \(U\), \(|x(u-\bar x)/(1-xu)|=\rho\), so \(F_1\) is \(\rho\) times a unitary. With \(Q=B/y\), \(R_y=Q(I-Q)^{-1}\), direct multiplication in (9) gives
\[
 R_{xy}-R_xR_y
  =(I-Q^*)^{-1}
       \frac{(\gamma/\rho^2)I-Q^*Q}{1-\gamma/\rho^2}
       (I-Q)^{-1}\ \succeq 0 .
 \tag{13}
\]
Indeed \(\|B\|_{\mathrm{op}}\le\sqrt{\gamma}\). Thus \(C\succeq0\), and \(S=F+G\) is Hermitian. The exact pencil in (11) is the determinant of the Hermitian linearization
\[
 \det_N(I+aS-a^2C)=
 \det_{2N}\!\left(I+a
      \begin{pmatrix} S&C^{1/2}\\ C^{1/2}&0\end{pmatrix}\right).
 \tag{14}
\]
Also \(H=P_\rho(U)-I\succeq-I\), where \(P_\rho(U)=(1-\rho^2)(I-xU)^{-1}(I-\bar x U^*)^{-1}\). At \(\rho=e^{-C_0/N}\) with a fixed sufficiently large \(C_0\), its norm is \(O(N)\), \(\|S-H\|_{\mathrm{op}}=O(\sqrt\gamma)\), and \(\|C\|_{\mathrm{op}}=O(\gamma)\).

Put \(E=S-H\). On the conjugate contour, \(\|E\|_{1,\mathrm{norm}}\ll\|B\|_2\) by the unitary bound for \(F_1\) and the resolvent bound in \(R_y\); the same estimate holds for the no-foreign operator, which need not be Hermitian. Also \(\|C\|_{1,\mathrm{norm}}\ll\gamma\). For all complex \(|z|\le z_0\) with \(z_0>0\) fixed sufficiently small, the bare inverse \((I+aH)^{-1}\) is uniformly bounded for \(a=-tz/N,(1-t)z/N\). The log determinant perturbation is therefore
\[
 O\big(|z|\|B\|_2+|z|^2\gamma/N\big)
\]
uniformly on this disk, from the ordinary trace norm of \((I+aH)^{-1}(aE-a^2C)\) and the absolutely convergent matrix logarithm. For real \(z\ge0\) the bare ratio is \(O(1)\) even for arbitrary clustered phases: its nonnegative-eigenvalue factors are at most one, and its negative eigenvalues are no smaller than \(-1\), so their full product is bounded by \(e^{O(z)}\). Thus the ratio itself changes by \(O(\|B\|_2+\gamma/N)\) on that positive ray. The logarithm estimate, unlike the bounded-ratio estimate, holds on the full small \(z\)-disk.

For a fixed cycle marker degree \(c\), (6) also bounds the difference of the coefficientwise radial generating functions of this insertion. Indeed the bare \(|\log\mathcal R_H|\) is at most \(C|z|\operatorname{tr}_N|H|\), itself bounded by a constant times \(1+\operatorname{tr}_N P_\rho(U)\). The difference of its \(c\)-th power and the full or no-foreign version is consequently bounded by a constant times \((\|B\|_2+\gamma/N)(1+\operatorname{tr}_N P_\rho(U))^{c-1}\). The angular mean of \(\operatorname{tr}_N P_\rho(U)\) is one. Cauchy in \(z\) gives the corresponding bound for each fixed \(k,c\) in the angular-averaged radial generating function, for instance \(O(\|B\|_2+\gamma/N)\) for \(c\le2\). This is only radial Abel-type control. Angular averaging on \(y=\bar x\) builds the diagonal **radial generating function**, not its individual coefficients; the inverse Borel operation in (5) takes coefficients, not a small-positive-\(z\) bound. A signed Tauberian or coefficient estimate would still be needed to obtain the canonical Heisenberg tent.

## 5. Formal common-clock charge and threshold gauge

There is a useful exact insertion formula for the bare character ratio. Put \(A=BU^*\) and \(H_\epsilon=H+\epsilon(F_0A+G_0A^*)\). By cyclic trace, \(\partial_\epsilon\operatorname{Tr}H_\epsilon^\ell|_{\epsilon=0}\) marks one positive arrival in that cycle; the other factors \(F_0,G_0\) commute. It is the common-clock counts-weighted single mark, with \(A\) at an upper-positive duration and \(A^*\) at a lower-positive duration. In (6) the \(c\)-cycle derivative is
\[
 \frac1{(c-1)!}\int_0^1(\log\mathcal R_H)^{c-1}
             \left.\partial_\epsilon\log\mathcal R_{H_\epsilon}
                    \right|_{\epsilon=0}\,dt .
\]
This formal identity packages the spectral sum. Identifying it with the original signed coefficient also requires the separate [four-cycle duration-one endpoint pairing](native_foreign_four_cycle_public_reduction.md) where applicable and the corresponding first clock difference; the definition of \(H_\epsilon\) alone does not supply these.

For the scalar radial component \(A=\gamma I\) the formal derivative is \(\gamma z\partial_z\). The first clock difference, when the endpoints are completed, corresponds to multiplying by \((xy)^{-1}-1\) in the physical diagonal extraction: lowering the exponent by one replaces the free coefficient \(J\) by its neighbor \(J+1\) at the same original clock. This is the infinitesimal form of variation \(z\mapsto z(xy)^{-1}\), or of translating the cutoff by one in the bare skeleton. It does not show that the full observable is insensitive to the charge term in isolation.

There is even a precise obstruction to making this a single support-independent finite radial cutoff shift. In the formal radial bulk with \(B=\gamma U\), compare just the length-one effective strings, leaving duration-one boundary monomials out of this comparison. For this comparison only, use \(UF_1/y=\delta F_0-U/y\) and \(G_1U^*/x=\delta G_0-U^*/x\), where \(\delta=(xy)^{-1}-1\); for paired selections insert \(U^*U=I\). Dropping the displayed duration-one monomials in this formal bulk comparison gives one \(\delta\) per affected side; a single radial selection has weight \(\gamma\), but both selections from one source have weight \(\gamma\), not \(\gamma^2\), from (8). If \(d_i\in\{0,1,2\}\) is the number of eligible nonpositive outgoing shores of source \(i\), then \(\sum_i d_i=k\). The radial bulk multiplier for these strings is
\[
 \prod_i \big(1+\gamma[(1+\delta)^{d_i}-1]\big).
 \tag{15}
\]
Its first derivative agrees with that of \((1+\gamma\delta)^k\), whereas their second-order coefficients differ by \(\gamma(1-\gamma)\) for every \(d_i=2\). The source distribution is not fixed by \(k\). For \(k=3\), \(\alpha=(123)\), \(\beta=(132)\) and only arrival 1 upper-positive give \((d_i)=(1,2,0)\); with \(\alpha=\beta\) all \(d_i=1\). These cases also give different cycle trace monomials. Thus a common scalar cutoff shift cannot implement the general same-source finite correction as an exact algebraic rule. This comparison does not imply a native sign or noncancellation of the full signed observable: it singles out a constraint on the proposed gauge in the stated formal skeleton.

The two gap resolvents also satisfy \(F_1=(1-xy)F_0-xyI\), \(G_1=(1-xy)G_0-xyI\). The \(-xyI\) pieces record the duration-one boundary in ordinary Laurent algebra; they cannot be dropped from (9). Where a lower-rank partner has been established separately, the completed term can carry the factor \(1-xy\) alone. No all-rank completion is being assumed here.

Equations (9)–(14) avoid a cycle-by-cycle census and preserve the original phases and the genuinely foreign versus natural distinction. They leave open how to combine their large signed coefficients with all other ranks and the full no-long-word remainder.
