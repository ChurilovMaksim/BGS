# Whole winding-tuple separation: double-exponential, not triple-exponential, microscopic clocks at literal coupling

The microscopic ensemble, independence of the common spectral origin, actual projective returns $V_{\theta,m}$, tower $N=41^n$, unchanged physical coupling $\tau=10^{-80}$, and distinction from the individually pinned BGS law are exactly those of native_explicit_triple_log_compatible_sine2_via_stabilizer_rounding_corrected (SHA256 69a199ce68fd5e5166476c9127b67e112aefc1477d930c22be3c50afc4bde092, called proof A), and native_explicit_shrinking_rectangles_with_same_clock_collapsed_pin (SHA256 5176d703e6dfcba0c02912bff1a32b9bfd03d219b0f9f5dcfd172c71b78dd728, proof B). This note *improves* their clock exponent tower, not their statistical ensemble. In particular it uses neither a classification of finite unitary designs nor an arithmetic height assumption on the actual native matrices.

Write $\kappa=1+10^{-62}$ and $\mathrm E_2(u)=\exp(\exp u)$. An explicit sufficient joint criterion for the full statements of proof B, for arbitrary $0<w_N\le1$, is
$$
 \frac{\log\log\!\left(m_N/[1+\log(2+m_N)+\log(1/w_N)]\right)}
             {N^{\,5+4\kappa}\log(2N)}\longrightarrow+\infty .
                                                                         \tag{1}
$$
This includes arbitrary moving rectangles of side lengths at least $w_N$, all fixed factorial orders, and concentration of the weak common-origin law for a density-one set of individual compatible base points *in the rectangle*. In particular at every
$$
              m_N\ge\left\lceil [1+\log(1/w_N)]\,\mathrm E_2(N^{10})\right\rceil
                                                                         \tag{2}
$$
these conclusions hold; taking $w_N=1$ gives the unconditional full compatible ensemble. Here $5+4\kappa=9+4\cdot10^{-62}<10$. Conversely at any unconditional clock with $\log\log m_N/[N^{5+4\kappa}\log(2N)]\to\infty$ the result holds for *all* $w_N\ge\exp(-m_N^{1-\varepsilon})$ at fixed $0<\varepsilon<1$. For any prescribed side bound one can choose a clock between (2)'s stride and $N^{3N}$ times that stride such that the true zero-twist return's local law tends to empty in probability at that very clock. No individual twist is recovered by the local conditioning, nor are (1)–(2) results at Heisenberg times, for the zero-twist one-step map or for every odd dimension. The prior TRACE537/567 computable thresholds had no asymptotic size control.

The key new point compared to proof A is to test the **entire finite polynomial-cardinality winding set simultaneously**, instead of asking for a threshold for every approximate stabilizer vector in every possible unitary. A high-dimensional determinant enters as one polynomial; its exponentially many fibre coordinates are **not quantified variables**.

## 1. A universal tuple separation bound without high-dimensional quantified vectors

Let $U=(U_1,\ldots,U_k)$ be *any* tuple in $U(N)^k$, $N\ge2$, and use the full balanced tensor representation $\rho(g)=g^{\otimes s}\otimes\bar g^{\otimes s}$ for $s\ge1$. Its complex dimension is $D=N^{2s}$. Let $W=(\operatorname{Fix}\rho(U(N)))^\perp$ in its usual Hilbert metric, and write $\mathcal B\subset U(N)^k$ for the closed set of tuples with a nonzero common fixed vector in $W$. If $W=0$ the complementary assertion is void. Otherwise the following holds for an absolute constant $C$:
$$
 \begin{split}
 \operatorname{dist}_{\rm F,tuple}(U,\mathcal B)>1/N
 \ \Longrightarrow\quad
 \inf_{\substack{x\in W\\\|x\|=1}}
   \frac1k\sum_{j=1}^k\|(\rho(U_j)-I)x\|^2
       \ \ge\ \exp[-\exp(H)],\\
 H=C(1+kN^2)^2\big[(s+1)\log(2N)+\log(2+k)\big].
                                                                         \tag{3}
 \end{split}
$$
The unnormalized tuple Frobenius distance is $(\sum_j\|U_j-V_j\|_{\rm F}^2)^{1/2}$ minimized over $V\in\mathcal B$. We need only the elementary direction that tuple distance $\le1/N$ forces *each* component's operator distance to the associated component to be $\le1/N$.

**Integral polynomial encoding.** Realify the standard full tensor space, of dimension $2D$. Its complex group-invariant tensors are spanned by the usual balanced permutation pairings, including linear dependencies if $s>N$, by Schur–Weyl. Entries are zero or one in this raw basis: the positive word and the specified permutation determine the negative word. The real orthogonality constraints defining $W_\mathbb R$ therefore have entries $0,1$ (separate real and imaginary parts), and we can discard all dependent rows *before* selecting a nonzero maximal minor. Cramer's rule gives an integral column basis $J$ spanning $W_\mathbb R$ over $\mathbb R$, with bitsizes at most $C D\log(2D)$ by Hadamard, regardless of the possibly enormous $s!$ count of redundant original constraints. Here an integral column basis means independent integer columns spanning the real vector space, not necessarily a saturated lattice basis. Write $d=\dim_\mathbb R W_\mathbb R\le2D$, $G=J^T J>0$, and $R_j=\rho(g_j)_\mathbb R-I$, a real $2D$-square integer-polynomial matrix of degree $\le2s$. For $g=(g_1,\ldots,g_k)$ and real scalar $u$ put
$$
 P(g,u)=\det\!\left[\sum_{j=1}^k J^T R_j^T R_j J-k u G\right].           \tag{4}
$$
On unitary input tuples its real roots are precisely the nonnegative eigenvalues of the self-adjoint *average* energy restricted to $W$, with the realification multiplicities. This follows by the positive generalized eigenproblem in the genuine induced metric $G$, not a condition-number comparison to Euclidean integer coordinates. Thus $P(g,0)=0$ exactly on $\mathcal B$. A real fixed vector in that set indeed supplies a nonzero complex fixed tensor in the complement. The leading coefficient as a polynomial of $u$ is $(-k)^d\det G\ne0$.

For completeness bound the **expanded integer input**, not just the number of arithmetic operations. Each entry of $\rho(g_j)_\mathbb R$ has coefficient $\ell^1$ norm at most $2^{2s}$ by taking real or imaginary parts of a product of $2s$ complex entries (possibly repeated). The polynomial coefficient norm is submultiplicative. A $J^T R_j^T R_j J$ entry is a sum of at most $(2D)^3$ such pairs of entries times two integers of bits $\le C D\log(2D)$. Summing $k$ terms and adjoining $k u G$ raises the logarithm of the norm by at most $C(1+\log(2+k)+\log(2D))$. The determinant expansion has at most $d!$ terms. Its total degree is at most $(4s+1)d$, and the bitsize of every integer coefficient is bounded by
$$
 b=C D\{D\log(2D)+s+\log(2+k)+\log(2D)\}.
$$
The unitary constraints for the group entries and the squared tuple distance have degree two, polynomial count $O(1+kN^2)$ and bitsize $O(\log(2N))$. In particular $\log(2+b)$ and $\log(2+(4s+1)d+kN^2)$ are $O((s+1)\log(2N)+\log(2+k))$; this use of $\log D$, not $D$, is essential.

**Quantified separation.** With one free real parameter $t>0$ express
$$
 \forall g\in U(N)^k\quad\exists h\in U(N)^k\quad\forall u\in\mathbb R:
 \quad\big[P(h,0)=0,\ N^2\textstyle\sum_j\|g_j-h_j\|_{\rm F}^2\le1\big]
 \quad\lor\quad\big[u<0\ \lor\ u\ge t\ \lor\ P(g,u)\ne0\big].          \tag{5}
$$
Brackets with a comma mean conjunction. The first disjunct is independent of $u$; when the second always holds, any dummy $h$ works. Group restrictions may be expressed by the usual quadratic predicate/implication within these blocks; the dummy domain is nonempty. The statement is true at all sufficiently small $t>0$ for fixed $N,k,s$: otherwise extract a convergent sequence $g_i$ of tuples having no zero tuple within $1/N$ and roots $0\le u_i\to0$. Its limit $g_*$ satisfies $P(g_*,0)=0$ and is within that distance of the sequence eventually, a contradiction. This argument also handles the strict/weak inequality on the boundary of the forbidden neighborhood.

Invoke precisely the integer degree/height quantifier-elimination theorem of Basu–Pollack–Roy cited in proof A, [S. Basu survey §2.5.2, Theorem 2.27, printed p.16](https://www.math.purdue.edu/~sbasu/raag_survey2011_final-sep4-2014.pdf); [Basu–Pollack–Roy, Algorithms in Real Algebraic Geometry, Ch.14](https://doi.org/10.1007/3-540-33099-2). Its three quantified group sizes are now $2kN^2,2kN^2,1$, with **one** free parameter. In particular, if $B_0$ is an upper bound on the bitsize of every univariate output sign polynomial, the cited theorem permits
$$
 \log(2+B_0)\le C\log(2+b)+
 C(1+kN^2)^2\log(2+(4s+1)d+kN^2)\ \le H.
$$
This only uses a classical theorem, not a new algorithm for polynomial systems. Strip zero polynomials and zero roots. The remaining nonzero integer constant terms have magnitude at least one, so no remaining polynomial has a positive root below $1/(1+2^{B_0})$, by summing the geometric absolute tail. Truth on the near-zero interval consequently includes $t=2^{-B_0-2}$. If the tuple avoids the first disjunct, its true least energy eigenvalue cannot be in $[0,t)$. This proves (3), enlarging the one absolute constant if needed. The bound also holds for any subrepresentation's own Haar complement inside this full balanced tensor. No compactness claim uniform in the degree is used before the effective quantitative step.

## 2. Application to the actual physical windings and all chronological returns

The all-base, two-frame native proper-projective-subgroup winding theorem e579cbc09b7673b8fb7da47f94256e2f5019c47aea06177edaacd7b4935382fd has the *actual* uniform support $l\in l_*+[-R,R]^2\cap\mathbb Z^2$, $R=\lfloor B_0' N^\kappa\rfloor$. Thus its exact cardinality $k=(2R+1)^2\le C_\tau N^{2\kappa}$ is polynomial in $N$, with no deletion or Carathéodory replacement. Take $g_l=J_o^*W_l J_i$ in any of its actual endpoint frames. If within tuple Frobenius distance $1/N$ of a bad tuple, let $x\ne0$ be a tensor fixed by every member of that bad tuple in the true outside-Haar subspace. Its stabilizer $H_x$ is a closed common subgroup, contains the scalar centre, and is projectively proper, since otherwise $x$ would be Haar invariant. Then every $g_l$ has operator distance $\le1/N$ to the same $H_x$, contradicting the native lower bound $c(\log N)^{-P_0}>1/N^2$ for the mean squared distances, eventually independently of $s$. Compactness attains a distance if it equals $1/N$. This is an exact simultaneous zero-locus argument, not the invalid assertion that an arbitrary nearly fixed $x$ is close to being fixed by **its own** stabilizer.

Apply (3). For any common target $y$ and unit $x$ in the complement, take an index $j_0$ whose squared defect relative to $y$ is at most its average. The mean squared self-defect of $g_{j_0}^{-1}g_l$ is at most four times the original common-target energy; these translated matrices are covered by the same two-frame native theorem. Hence the broad energy hypothesis in the chronological argument of proof A §2 now holds with
$$
 \gamma_{N,s}^{-1}\le\mathrm E_2(C_\tau N^{4+4\kappa}(s+1)\log(2N)).
                                                                         \tag{6}
$$
The constants do not depend on $s$ or on the base, and the proof applies to *all* vectors of the full tensor complement including arbitrarily high ranks. This is not a degree-independent spectral gap, nor a positive fraction uniform in $N$.

The operator comparison in proof A §2 uses all powers on the actual weaker Hölder space, including the chronological predecessor and both physical leaf directions, with $Q=1+s$. Its true complementary contraction block satisfies $M_0\le C Q^4(1+\log(2+R)+\log Q+\log(2/\gamma_{N,s}))^2/\gamma_{N,s}$. Thus it too is bounded by the right side of (6), enlarging its constant. For every fixed factorial order $r$ and fixed Fourier bandwidth $A'$, the origin-balanced trace powers required by TRACE530 have $s\le C_{r,A'}N$. Consequently all these blocks have
$$
 \log\log(2+M_0)\le C_{r,A',\tau} N^{5+4\kappa}\log(2N).                \tag{7}
$$
The same blocks apply to the exterior/symmetric Newton character compression of proof A §3 by restriction. These restricted spaces have dimension $\le\exp(C_{r,A'}N)$, independent of the possibly larger full-tensor ambient degree used to *prove the gap*. There is no need to re-encode their individual metrics for (6).

In proofs A and B the only subsequent clock requirement was $M_0\le [m_N/D_N]^{1/2}$ eventually for each test family, with $D_N=1+\log(2+m_N)+\log(1/w_N)$, together with $m_N/D_N$ outgrowing the low polynomial/exponential prefactors. Condition (1) and (7) now give both. The marked finite-cylinder trace, parity/seam-safe rectangle sandwich, and conditional normalization in proof B §§1–2 transfer unchanged. In particular they give true compatible return statistics rather than statistics of independently sampled winding matrices. For (2) put $E=\mathrm E_2(N^{10})$, $D=1+\log(1/w_N)$. At all $m\ge\lceil DE\rceil$ the ratio $m/(D+\log(2+m))\ge cE/(1+\log E)$ by monotonicity and $\log D\le D$. Its double logarithm is $N^{10}+o(1)$ and (1) follows. The cases $w_N\ge e^{-m_N^{1-\varepsilon}}$ and the actual exceptional zero-twist sequence follow from $(m_N/D_N)\ge c m_N^\varepsilon$ and the same $N$-phase simultaneous pigeonhole argument of proof B §3. They do not compare a chosen zero-twist monodromy in norm to every nearby return.
