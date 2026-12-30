# Exact graded Fredholm determinants and paired finite automata for the original simplified corrected weights

Use the actual exact graded trace theorem for TRACE-765 explicit simplified weights $\beta_{m,x}(N)$, with the original fixed native map and unchanged correcting fibre. For a finite sector index $e=(k,\nu)$ write $\epsilon_e=(-1)^{k+\nu}$, $E_e=E_{k,\nu}$, and $e_0=(0,0)$. Every sector is nuclear; its nontrivial sectors satisfy $\|E_e\|_*\le .18$, $\|\mathcal M_a E_e\|_*\le .25$ and nuclear norm $O(N)$. The exact graded identity holds for every finite chronological word of original base marks (their finite Fourier realizations), without a discarded orbit determinant factor. The following consequences concern exact analytic functions and paired finite automata; they do not assert that the unexplained entire physical pair sum has random-matrix statistics.

## 1. Exact unmarked simplified-orbit determinant

Set $P_N(m)=\sum_{F^m x=x}\beta_{m,x}(N)$ for every integer $m\ge1$. The graded theorem gives $P_N(m)=\sum_e\epsilon_e\operatorname{Tr}E_e^m$ exactly. Define near $z=0$
$$
    \mathcal D_N(z)
       =\exp\left(-\sum_{m\ge1}\frac{z^m}{m}P_N(m)\right).
$$
All series here converge near zero, since there are finitely many bounded nuclear sectors with trace powers bounded geometrically. The usual nuclear Fredholm determinant expansion therefore gives the exact equality of germs and meromorphic continuation
$$
      \mathcal D_N(z)=\prod_e\det(I-zE_e)^{\epsilon_e}.          \tag{1}
$$
This is the simplified corrected orbit determinant, not an asserted determinant of the implicit W6 weights. A quotient sign in (1) means an inverse Fredholm determinant; no infinite-dimensional exterior power of the packet space is meant. All exterior degrees were the finite-dimensional original vertical tangent powers.

Let $E_{\rm out}$ be the original rank-$N$ outer annular band of $E_{e_0}$ and $E_{\rm in}$ its complementary part, with the original Riesz splitting of TRACE-765. The band is identified with a finite matrix $V_N=U_N+O(N^{-2})$ by the uniformly conditioned identification, and the original inner powers obey $\|E_{\rm in}^j\|\le C .5^j$ for $j\ge0$, with nuclear norm $O(N)$ for a single step. Splitting the original Fredholm determinant into the two invariant sectors yields
$$
   \mathcal D_N(z)=\det(I-zV_N)\,\mathcal H_N(z),\qquad
   \mathcal H_N(z)=\det(I-zE_{\rm in})
                     \prod_{e\ne e_0}\det(I-zE_e)^{\epsilon_e}.          \tag{2}
$$
The factor $\mathcal H_N$ is holomorphic and zero-free on the entire disk $|z|<2$: the spectral radius of the inner sector is at most $.5$ and that of each other sector at most $.18$. With its branch of logarithm normalized to vanish at zero, for every fixed $r<2$ and every fixed derivative order $j\ge0$,
$$
     \sup_{|z|\le r}|(\log\mathcal H_N)^{(j)}(z)|\le C_{r,j}N .         \tag{3}
$$
Indeed $|\operatorname{Tr}E_{\rm in}^m|\le CN .5^{m-1}$ by one nuclear factor and the bounded powers, and every other sector similarly contributes at most $CN .18^{m-1}$. The finite sum of their logarithmic determinant power series and its termwise fixed derivatives converge absolutely and uniformly on $|z|\le r$, with the displayed bound. In particular
$$
   P_N(m)=\operatorname{Tr}V_N^m+O(N .5^{m-1})                  \tag{4}
$$
for **every** $m\ge1$. The determinant in (2) has exactly $N$ zeros in $|z|<2$ for all large $N$, counted with multiplicity: every eigenvalue of $V_N$ lies at distance at most $\|V_N-U_N\|$ from the spectrum of the normal unitary $U_N$ by the resolvent and Neumann criterion, so its modulus is $1+O(N^{-2})$. Their multiplicities are the algebraic multiplicities of the actual finite outer band. There is no asserted individual pairing of these zeros with the original quantum eigenvalues at sub-spacing precision.

For clarity, (2) does not identify $\mathcal D_N$ with $\det(I-zU_N)$. On a fixed compact subdisk $|z|\le r<1$ the finite determinant quotient does have log difference $O_r(N^{-1})$: factor $I-zV_N=(I-zU_N)[I-z(I-zU_N)^{-1}(V_N-U_N)]$ and use the resolvent bound and the finite logarithmic series. At radius $1-a/N$ the same elementary estimate is only $O_a(1)$ in the log, not $o(1)$. The zero-free factor (3) and the conditioned band approximation therefore do not by themselves resolve the canonical Planck-scale directional discrepancy.

## 2. Exact repeated chronological block determinant

Fix a block of length $s\ge1$ of original scalar marks or unmarked steps. Let $W_e$ be the corresponding chronological sector word, with the true original base multiplier at every step. Write $M_{x,s}^{(\ell)}$ for the product of those marked values repeated $\ell$ times around the actual clock $m=\ell s$. The base map and correction at that clock are unchanged. Define the simplified repeated-pattern orbit sum
$$
        P_{N,W}(\ell)=\sum_{F^{\ell s}x=x}
                         \beta_{\ell s,x}(N)M_{x,s}^{(\ell)}.
$$
The exact graded trace of $W_e^\ell$ gives a corresponding exact determinant identity
$$
     \exp\left(-\sum_{\ell\ge1}\frac{z^\ell}{\ell}
                                     P_{N,W}(\ell)\right)
                =\prod_e\det(I-zW_e)^{\epsilon_e}.              \tag{5}
$$
This holds for every fixed $N,s$, and every finite repeat even if the block contains different moving apertures and unmarked gaps. There is no assertion that a nonperiodic arbitrary calendar admits a single repeat determinant. The nontrivial sector word satisfies $\|W_e\|_*\le .25^s$ and nuclear norm at most $CN .25^{s-1}$. Thus the product of all nontrivial determinants in (5) is holomorphic and zero-free on $|z|<4^s$. For $|z|\le r_s$ with $r_s .25^s\le\eta<1$, its normalized log has bound
$$
 \left|\log\prod_{e\ne e_0}\det(I-zW_e)^{\epsilon_e}\right|
                         \le C_\eta N|z| .25^{s-1}.
$$
This follows by one nuclear factor in every $W_e^\ell$ and its contracting remaining steps, so the bound is uniform over the chosen block and over $s$. It is a useful exact marked analytic identity; the ordinary sector determinant still needs the actual marked dynamical estimates.

## 3. Exact paired chronological automata

For a fixed $N$ take any finite state set $\mathcal S$ (it may grow with the intended finite calendar). Let $\chi_a$ denote the original truncated aperture functions; include label $0$ for the constant unmarked multiplier one, and use markers $\mathcal M_a$ on the forward left of the corresponding step as before. Let a matrix of scalar functions $A(x,y)=(A_{ij}(x,y))$ on the pair of physical tori be specified by finite linear combinations
$$
        A_{ij}(x,y)=\sum_{a,b}c_{ij;ab}\chi_a(x)\chi_b(y),
                   \qquad i,j\in\mathcal S.
$$
Here the labels may include additional fixed finite linear combinations, such as a failure multiplier expressed as identity minus a sum of matched labels. Complex coefficients and arbitrary finite state logic are allowed. The convention is that $j$ is the source automaton state and $i$ is the target state. For each pair of sectors define the operator on $\mathbb C^{\mathcal S}\otimes\mathcal H_e\otimes\overline{\mathcal H_f}$ by its block entries
$$
 (\mathbb T_{e,f})_{ij}
      =\sum_{a,b}c_{ij;ab}\,
          (\mathcal M_a E_e)\otimes
                  (\overline{\mathcal M_b}\,\overline{E_f}) .
                                                               \tag{6}
$$
The original real apertures have real Fourier truncations, so the conjugate multiplier represents the same scalar value on the second physical orbit. More generally the coefficient convention can be chosen to incorporate any needed conjugates in $A$. All blocks are nuclear because the tensor product of nuclear operators is nuclear with product norm and the state set and sums are finite. The proof uses the standard Hilbert tensor of the actual packet spaces, not a surrogate average of the two maps.

The trace of $\mathbb T_{e,f}^m$ expands over all closed state paths and all their label choices. At each path the exact graph trace factorizes into the two corresponding chronological marked traces. Apply the graded identity separately to the two factors, with alternating signs $\epsilon_e\epsilon_f$ and conjugation on the second. Summing the finite state trace then gives the exact identity
$$
 \begin{split}
 \sum_{e,f}\epsilon_e\epsilon_f\operatorname{Tr}\mathbb T_{e,f}^m
   =\sum_{\substack{F^m x=x\\F^m y=y}}
       \beta_{m,x}(N)\overline{\beta_{m,y}(N)}
       \operatorname{tr}_{\mathcal S}
       \big(A(F^{m-1}x,F^{m-1}y)\cdots A(x,y)\big).
 \end{split}                                                     \tag{7}
$$
The forward multiplication is initially at output date $j+1$; cyclically relabel each rooted orbit by $F$ to obtain exactly the displayed chronological order. The state-matrix trace is the ordinary unnormalized trace. It counts closed state paths, including the actual multiplicity of the chosen state realization. It does not silently convert a nonperiodic state path language or an automaton with multiple accepting states into a single desired probability. If additional endpoint projectors or insertions are needed for a particular automaton, they are finite state matrices and the same finite trace expansion gives their specified path weights; a time-dependent sequence may likewise be treated as an ordered product rather than a power.

In particular, defining $P_{N,A}^{\rm pair}(m)$ to be the right side of (7), the exact paired Fredholm determinant of this specified automaton is
$$
       \exp\left(-\sum_{m\ge1}\frac{z^m}{m}
                            P_{N,A}^{\rm pair}(m)\right)
          =\prod_{e,f}\det(I-z\mathbb T_{e,f})^{\epsilon_e\epsilon_f}
                                                               \tag{8}
$$
near zero, hence as a meromorphic identity. There is no per-orbit determinant simplification in (7) or (8); the original simplified weights are exact by the two independent finite graded sums. This is especially relevant to pair automata, since multiplying the old one-copy absolute determinant error by the other exponential unsigned orbit sum would not in general be justified.

Here is a simple useful uniformity statement for the nontrivial sectors. For this estimate first expand every additional linear-combination label into the elementary original aperture multipliers and the identity; the following budgets refer to the resulting coefficients (or one must include the actual larger step norms). If the absolute transition budgets
$$
     R=\max_i\sum_{j,a,b}|c_{ij;ab}|,\qquad
     C=\max_j\sum_{i,a,b}|c_{ij;ab}|
$$
are bounded independently of $N$, the block Schur inequality bounds the norm of (6) by $\sqrt{RC}$ times the largest norm of a single labeled pair step. In a sector with $e\ne e_0$ or $f\ne e_0$, the nontrivial one-side step has norm at most $.25$ and the ordinary one-side step has norm at most $1+.001$ in its adapted space for large $N$, by the original mark estimates. Thus
$$
                     \|\mathbb T_{e,f}\|\le .26\sqrt{RC}
                         \quad((e,f)\ne(e_0,e_0)).
$$
The same inequality applies when both are nontrivial, with an even smaller factor. The nuclear norm is at most $C' N^2\sum_{i,j,a,b}|c_{ij;ab}|$ by the elementary product trace ideal estimate. Consequently whenever $.26\sqrt{RC}<1$, all these nontrivial paired determinants are zero-free at least on $|z|<1/(.26\sqrt{RC})$, with weighted log bounds obtained from their powers as in (3). These sufficient budgets are not alleged necessary; in more useful synchronized automata one can use the stronger one-side row/column norm bounds instead of summing scalar transition budgets. For an unrestricted growing-state automaton, (7) and (8) remain exact but the stated analytic norm bounds require the explicit budget or a separate operator estimate.

The result supplies an exact finite determinant calculus for actual simplified corrected trace and pair-automaton words. It can eliminate a genuine exponentially large absolute-error obstruction in later orbit combinatorics. It supplies no bound on a full ordinary-sector high-entropy automaton merely from finite state realizability and no claim about Sine-two or the unresolved canonical signed complement.
