# A fixed-alphabet all-orders bootstrap from the second quantum design and one small genuine phase

## 1. Same explicit alphabet for every fixed degree

For the **same three actual native observations** \(D,E,E'=Z^{-1}EZ\) and *every specified odd* \(K\mid N,\ K\ge9\), fix any nonnegative \(p,q\) with \(p+q>0\). Let \(R_{p,q}(V)=V^{\otimes p}\otimes\bar V^{\otimes q}\). For every choice of affine residues and the permitted low offsets, its three-projector average has norm at most \(1-c_{p,q}\) for all sufficiently large odd \(N\), independently of \(K\). In equal degree take the exact Haar-permutation complement: on the permutation span itself the norm is the fraction of zero residues, hence the whole-space bound holds when any one is nonzero. In unequal fixed degree take the whole space.

In particular **one and the same fixed alphabet \(K=41\)** on \(N=41^n\) supplies all fixed tensor orders; it need not grow even arbitrarily slowly. One adjacent low-offset bit is still required. The theorem does not assert a positive lower bound on \(c_{p,q}\) independent of degree or directly allow \(p+q\) to grow with \(N\). TRACE2056 used four observations and an unspecified cutoff that could depend on degree. Here the base is the genuine robust symmetric-square gap at the stated explicit alphabets; the new passage to arbitrary degrees is given below. It does not assume joint Haar semiclassical limits in order to prove them.

## 2. Lower balanced gaps determine the small marginals, except for actual one-pair invariants

We record a fixed-\(k\) lemma. Let \(x_N\) be full unit vectors nearly invariant up to their appropriate scalar under each power of the three collective observers, uniformly over powers. Take a reduced density \(\rho_N\) on any prescribed \(k\) of their physical legs, with arbitrary outgoing and incoming signs. Write \(J_{ab}\) for insertion of the normalized one-pair identity \(N^{-1/2}\operatorname{vec}(I)\) on opposite-sign legs \(a,b\). Assume for now that
\[
  \langle x_N,J_{ab}J_{ab}^* x_N\rangle=o(1)
      \quad\text{for every opposite pair in the full state}.          \tag{1}
\]
If the three-observer **zero-affine** gap is already known in degree \((k,k)\), then for every bounded smooth one-body physical tensor test \(a_1\otimes\cdots\otimes a_k\) the reduced state has asymptotic expectation \(\prod_i\int a_i\). This holds uniformly on smooth-compact families of tests, including the fixed-time symbol families below. It asserts a factorization of fixed macroscopic tests, not that \(\rho_N\) is the independent maximally mixed matrix in trace norm. For example, antisymmetric states must not be discarded.

First, the trace-norm defect of \(\rho_N\) under all its true collective powers tends to zero by partial trace; affine phases disappear on the rank-one density. In HS space the vector \(\sqrt{\rho_N}\) therefore has squared displacement \(o(1)\) by the trace-norm square-root inequality proved in the first-adjoint theorem. Its adjoint representation on this mixed-sign \(k\)-leg space permutes tensor factors to exactly \(R_{k,k}\). The asserted lower balanced zero-residue gap forces
\(\|\sqrt{\rho_N}-\mathcal H_k(\sqrt{\rho_N})\|_{\rm HS}=o(1)\), where \(\mathcal H_k\) denotes the ordinary Haar conjugation twirl of this \(k\)-leg mixed-sign representation. The invariant orthogonal projector on HS is exactly that twirl, including all actual permutations in vectorization. Its image \(X=\mathcal H_k(\sqrt{\rho_N})\) has \(\|X\|_{\rm HS}\le1\) and is positive. Thus \(\|\rho_N-X^2\|_1\le2\|\sqrt{\rho_N}-X\|_{\rm HS}=o(1)\). Because \(X^2\) is fixed and the twirl is trace-norm contractive,
\[
                     \|\rho_N-\mathcal H_k(\rho_N)\|_1=o(1).         \tag{2}
\]
Only the same subgroup powers acting on the fixed set of physical legs are used.

Here is an explicit proof of which smooth observables survive (2). Let \(A_i\) be uniformly operator-bounded one-body matrices for the moment, taking transpose on every incoming leg so that after applying the partial transpose \(\Gamma\) back we have the desired product test. The mixed-sign Haar twirl of \((\otimes_i A_i)^\Gamma\) is the partial transpose of the all-positive-sign Haar twirl of \(\otimes_i A_i\), directly from \((W A W^*)^T=\bar W A^T W^T\). By finite Schur--Weyl duality for \(N\ge k\), the latter has the form \(\sum_{\pi\in S_k} b_\pi P_\pi\) in actual place permutations. For fixed \(k\) and \(|\pi|=k-\#\mathrm{cycles}(\pi)\),
\[
 b_\pi=O_k(N^{-|\pi|}),\qquad
 b_{\rm id}=\prod_i N^{-1}\operatorname{Tr} A_i+O_k(N^{-2}).        \tag{3}
\]
To see this directly, the normalized Gram matrix is \(G_{\pi\sigma}=N^{-|\pi^{-1}\sigma|}\). The normalized RHS \(N^{-k}\operatorname{Tr}(P_\sigma^*\otimes_i A_i)=O_k(N^{-|\sigma|})\) by multiplying the \(A_i\)'s inside each cycle; at \(\sigma=\mathrm{id}\) it is exactly the product of normalized traces. Invert \(G=I+E\) by its convergent fixed-\(k\) Neumann series. A path of \(j\) nontrivial permutation differences costs at most \(N^{-\max(j,|\pi^{-1}\sigma|)}\), since transposition length satisfies the triangle inequality, and there are at most \((k!)^j\) such paths. Splitting at the fixed distance gives inverse entries \(O_k(N^{-|\pi^{-1}\sigma|})\); at the identity diagonal the first correction starts at \(j=2\). This proves (3), uniformly for bounded input norms; no asymptotic joint eigenvector independence is an input.

For precision about partial transpose, let \(l\) be the number of arrows of \(\pi\) from positive positions to negative positions. It is also the number of negative-to-positive arrows. On taking partial transpose the \(k\) output-input index identifications in the matrix entries of \(P_\pi\) become through strings on equal signs, \(l\) opposite-sign identifications on the output, and \(l\) opposite-sign identifications on the input. Each same-side identification sums \(\sum_{i=1}^N e_i\otimes\bar e_i\) or its dual. Consequently
\[
       P_\pi^\Gamma=N^l J_{\rm out} U_{\rm through} J_{\rm in}^* ,
\]
where the two \(J\)'s insert \(l\) disjoint **normalized** identities and the remaining map is a unitary rearrangement of the through legs. This is simply the matrix-coefficient formula for a place permutation, including its normalization factors. Also \(l\le|\pi|\): one transposition relative to the identity changes the count of positive-to-negative arrows by at most one. For \(l>0\), the expectation of \(N^{-l}P_\pi^\Gamma\) against \(\rho_N\) is \(o(1)\) by Cauchy--Schwarz, since it is a contraction right-supported on \(J_{\rm in}J_{\rm in}^*\), itself below one of the opposite-pair input projections in (1). For \(l=0,\pi\ne\mathrm{id}\) the norm stays one and its coefficient in (3) tends to zero. Together (2)–(3) prove that the expectation of the original product test differs from the product of its normalized single-leg traces by \(o(1)\). For smooth physical symbols those traces tend to their area integrals, uniformly on smooth-compact families, by finite ordinary Weyl trace and summable tails. Fixed-product Husimi/ordinary comparison (incoming transpose on the physical test) gives the promised physical marginal factorization. The same proof applies to complex and centered symbols. Partial transpose was used only on the exact in-fibre *Haar-twirled observable*, not as a trace-norm contraction on an entangled state.

## 3. An actual small commutator whose variance is definitely not zero

Use the genuine six-letter commutator of the first-adjoint theorem at \(\ell=(1,0)\), choosing \(s,t\) separately on the actual \(K\)-grid so that both difference factors have modulus at least \(\sqrt3\). This is available at *every* allowed \(K\), including nine. Its bounded real symbol is \(e(f_N(z))\) in turns, with \(\|f_N\|_\infty<3000\tau\), uniform smooth bounds, and
\[
               |\widehat f_N(1,0)|\ge .01\tau .
\]
Indeed the absolute first-jet multiplier is at least \((3/200)\cdot3\), and the actual normalized \(C^0\) error from the first-adjoint theorem is at most \(10^{13}\tau\); no trace statistic supplies this variance. The index \(N\) permits the grid choices to vary. Put \(u_N=e(f_N)\), \(m_N=\int_M u_N\,d\mathrm{area}\). Then with \(\delta=40000\tau\),
\[
 |u_N-m_N|\le\delta,\qquad 1-|m_N|\ge 10^{-5}\tau^2 .               \tag{4}
\]
The sup inequality follows from the real-phase diameter and \(2\pi\)-Lipschitz exponential. For the other, apply \(1-\cos(2\pi v)\ge8v^2\) for \(|v|\le1/2\) to the double integral for \(1-|m_N|^2\), giving at least \(16\operatorname{Var}(f_N)\), with variance bounded below by the square of the nonzero Fourier coefficient. Conjugate \(u_N,m_N\) on incoming legs.

Any near-projective full vector as above obeys
\[
             \int \prod_{i\le p}u_N(x_i)\prod_{j\le q}
                     \overline{u_N(y_j)}\,d\nu_N=1+o(1)             \tag{5}
\]
by exact cancellation of all affine phases in the same actual commutator, fixed-symbol Weyl product comparison and uniformly compact families of physical ordinary-Husimi tests. The tensor degree in each application is fixed. Unlike at degree two, the real signed phase sum need *not* have magnitude \(<1/2\) for all fixed orders at literal coupling. We do not unwrap it for the induction below.

## 4. Induction at a fixed alphabet, including arbitrarily high fixed orders

Induct on \(r=\max(p,q)\), simultaneously over all pairs of this maximum. The first-adjoint and stable symmetric-square theorems establish \(r=1,2\). For \(r\ge3\), suppose a constant-gap claim fails. Take a unit countersequence with vanishing three-projector loss, in the permutation complement when degrees are equal. Each power of each actual generator acts up to its own designated scalar phase with defect \(o(1)\) uniformly over powers. After extraction all the finitely many exact opposite-pair weights converge.

If one has a positive limit, insert that normalized identity by \(J_{ab}\). The true \(J_{ab}^*\) intertwines every collective action with that on the \(p-1,q-1\) remaining legs, and hence its affine projectors. The norm of \(J_{ab}^*x_N\) is bounded away from zero. After normalization it retains vanishing loss and, in the balanced case, orthogonality to every lower matching since insertion of a lower permutation gives an original full permutation. This contradicts the induction hypothesis of maximum \(r-1\). This branch also handles possible cancellations on individual exact contractions without any asymptotic independence of their Gram vectors.

Otherwise (1) holds; it is vacuous if one shore is empty. Put \(n=p+q\le2r\). Expand every factor of (5) as its scalar mean \(m_N\) (or its conjugate) plus a centered variable of sup norm at most \(\delta\). Terms with \(1\le j<r\) centered factors have expectation \(o(1)\): by §2 their \(j\)-leg marginal factorizes because the induction hypothesis contains the **balanced** gap \((j,j)\), while every centered area mean is exactly zero. The number of terms is finite for this fixed degree. All remaining terms, regardless of any higher-order dependence or singular joining, have combined absolute value at most
\[
        \sum_{j=r}^n {n\choose j}\delta^j
                       \le 2^n\delta^r\le(4\delta)^r .                \tag{6}
\]
Consequently the limsup modulus of (5) is at most
\[
       1-10^{-5}\tau^2+(160000\tau)^r
              \le 1-10^{-5}\tau^2+(160000\tau)^3<1
\]
at the actual \(\tau=10^{-80}\). This contradicts (5). The mean-product modulus was bounded by \(|m_N|^n\le |m_N|\). The tail's exponential in the *number* of legs is the reason no degree-dependent time tuning or unwrapping assumption is needed. This finishes the induction. It excludes sequences with variable \(K\ge9\) and \(N\to\infty\), proving a uniform positive deficit for every *fixed* degree. On the exact Haar span itself each group acts trivially, giving the stated affine qualifications.

## 5. All-order true marked consequences, and what is not covered

Apply the actual two-date comparison of the first-adjoint theorem §5 now in each \(R_{p,q}\). High marks are independent **uniform** \(u_j\bmod K\); the first mark of every two-date block has an independent **fair** adjacent bit \(\epsilon_j\in\{0,1\}\); the second may also have an independent fair bit. All actual low starting offsets and factorized unit-modulus bit weights and high characters from the native Fourier closure procedure are allowed. The two first-bit branches give \(D,E\) and \(D,E'\). Jensen plus the genuine branch projection losses give a constant contraction on the appropriate invariant complement, hence \(C_{p,q}\exp(-c'_{p,q}d)\) at \(d\) dates. On the Haar span the unweighted collective physical action is exactly trivial. Thus these are actual fixed-order unitary designs in representation-operator norm with the same explicit alphabet, not an ensemble whose residual alphabet must be chosen by degree.

For full native Weyl-gauge closure at any target \(y\), retain independent fair adjacent bits at **every** date, exactly as in TRACE2046 §3. Its probability bound \(|N^2\Pr(a_d=y)-1|\le C N^2e^{-c_1d/\log(2N)}\) gives a relative lower bound \(1/2\) at \(d=\lceil C_*(\log(2N))^2\rceil\) with a sufficiently large fixed \(C_*\). Fourier expansion and the above two-date contraction bound the conditional complement operator by \(C_{p,q}N^2e^{-c'_{p,q}d}\), faster than every power of \(1/N\) at this clock **for each fixed degree**. The relative closure-probability error itself need not decay superpolynomially at this clock. Taking a trace costs at most \(N^{p+q}\). The genuinely marked trace therefore has all mixed moments tending to \(\mathbf 1_{p=q}p!\) and converges in law to a standard circular complex Gaussian, even at *one specified residual alphabet* \(K=41\) along the full tower or any allowed fixed \(K\) along its odd multiples. Tightness and moment determinacy follow from the bounded higher even moments and the complex Gaussian moment sequence. At zero closure the ordinary scalar gauge of TRACE1967 cancels after removal only in balanced moments, so for the unmarked translated-kick product this proves the corresponding radial moment law, not its global complex phase law.

No independence of physical native eigenphases, no result at one individual choice of marks, no deterministic single common-origin Sine-two theorem, and no evaluation of the unrestricted \(-4/3\) remainder follows. The new general mechanism is that a *small nonconstant actual phase of second-order variance*, together with a degree-two base and finite Haar contraction analysis, forces all fixed-degree gaps without dense continuous classical grid times. Finite tests/Lean kernels cover group-independent contraction combinatorics, variance margins and induction algebra only; they do not formalize all the microlocal or Schur--Weyl inputs.
