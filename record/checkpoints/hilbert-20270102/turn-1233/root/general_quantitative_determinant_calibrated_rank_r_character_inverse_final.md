# A uniform Heisenberg-band inverse at any fixed determinant-calibrated missing rank

The higher-rank law classification d21ac37d proves that observing the full retained matrix and the original determinant phase restores all central modes when \(r\le(N+1)/2\). We now obtain a dimension-uniform quantitative bound on that inverse throughout **each entire balanced linear bandwidth** \(k(\lambda)\le AN\). For any fixed \(A<\infty\), there are constants \(c_A,C_A>0\) such that at \(r\le c_A N\),
\[
 \frac{\dim V_\lambda^{SU(r)}}{\dim V_\lambda}
                  \ge e^{-C_A r}.
\tag{1}
\]
The bound does not require simplicity of the source, existence of a single zero weight, or high-dimensional branching asymptotics. Consequently with full matrix determinant-calibrated observation, inverse reference \(L^2\) costs at most \(e^{C_A r}\) in squared norm uniformly on this band. An uncalibrated version holds under an explicit plateau of zero components, in particular on \(k\le(1/2-\delta)N\) for each fixed \(\delta>0\). This is a quantitative **law/mean** inference, not a pathwise spectral reconstruction and not an eigenvalue-only triangular condition-number bound.

## 1. Deleting a central plateau gives a fixed-subspace embedding

Take any integer highest weight \(\lambda_1\ge\cdots\ge\lambda_N\), any integer \(c\) with plateau size \(z_c=\#\{i:\lambda_i=c\}\), and \(r\le z_c\). Shift by the determinant character to \(\mu=\lambda-c\mathbf 1\). This has positive partition \(\alpha\), negative dual partition \(\beta\), and \(z_c\) zero entries. Delete \(r\) zeros to obtain a length \(M=N-r\) signature \(\tilde\mu\). Let \(W\) be the retained coordinate subspace containing all indices of the nonzero entries and the other zeros; put the missing \(r\)-space \(E\) in the chosen zero plateau. The exact compact-group invariants are unchanged if another fixed \(r\)-space is used, by conjugation.

The irreducible \(V_\mu\) is the highest-weight Cartan summand of
\(S_\alpha\mathbb C^N\otimes\overline{S_\beta\mathbb C^N}\).
Its product highest-weight vector is supported entirely on tensor factors in \(W\): its positive factor uses the first \(\ell(\alpha)\) coordinate directions and its contragredient factor the last \(\ell(\beta)\), none removed. Hence \(U(E)\) fixes this vector. The orbit under the commuting subgroup \(U(W)\) spans an irreducible of highest weight \(\tilde\mu\): the product vector has this weight for the retained ordered coordinate torus and is killed by all its positive-root generators. In a unitary representation its cyclic highest-weight submodule is a copy of that irreducible (decompose into irreducibles, where any nonzero projection of this highest vector has the same highest weight; the generated cyclic diagonal copy is irreducible). The entire submodule is fixed by \(U(E)\). Therefore
\[
  \dim V_\mu^{U(r)}\ge d_M(\tilde\mu).
\]
Since \(V_\lambda=V_\mu\otimes\det^c\), the same submodule is fixed by \(SU(E)\); when \(c=0\) it is fixed by all \(U(E)\). Dimensions of the full irreps are unchanged by this determinant twist. We have the exact lower bound
\[
   \frac{\dim V_\lambda^{SU(r)}}{d_N(\lambda)}
       \ \ge\ \frac{d_M(\tilde\mu)}{d_N(\mu)} .
\tag{2}
\]
This construction is not a claim that the full invariant space equals the displayed submodule. It uses the actual subgroup, not merely its diagonal torus.

## 2. A dimension-ratio bound by removing middle zeros

Let \(L_c=\sum_i|\lambda_i-c|\). In the Weyl dimension formula at length \(n\),
\[
 d_n(\mu)=\prod_{i<j}\left(1+\frac{\mu_i-\mu_j}{j-i}\right),
\]
delete a zero in the middle of the present zero plateau of length \(z'\). Factors for pairs on one side of the removed zero are unchanged. For any pair spanning the removed index, its denominator is reduced by one; its nonnegative numerator is unchanged, so its contribution only increases relative to the old factor. The only possible drop comes from factors with the removed zero itself as an endpoint. Its distance to each nonzero positive or negative component is at least \(z'/2\) (choose either central zero at the rounded midpoint). Their logarithmic sum is at most \(2L_c/z'\) by \(\log(1+t)\le t\). Thus the dimension ratio at this one step is at least \(\exp(-2L_c/z')\).

For \(r\le z_c/2\), repeat the deletion of a middle zero. Throughout \(z'\ge z_c/2\) and \(L_c\) is exactly unchanged. Multiply to get
\[
     \frac{d_M(\tilde\mu)}{d_N(\mu)}
                      \ge \exp(-4rL_c/z_c).
\tag{3}
\]
This bound is valid for any integer signature and any chosen plateau with the stated length. It is not a uniform pointwise optimal constant.

Now suppose the central sum is zero and \(k=\sum_{\lambda_i>0}\lambda_i\le AN\). Then \(\sum_i|\lambda_i|=2k\le2AN\). At least half the coordinates have integer magnitude at most \(4(A+1)\); among their finitely many integer values some \(c\) has plateau size \(z_c\ge c_A' N\) with \(|c|\le4(A+1)\). Also \(L_c\le2AN+4(A+1)N\). Choose \(c_A=c_A'/2\); (2)–(3) immediately yield (1). At \(A=0\) the trivial balanced representation has invariant fraction one. For **uncalibrated** observation the same proof with \(c=0\) applies whenever the zero plateau has length \(z_0\ge2r\). In particular \(k\le(1/2-\delta)N\) implies at most \(2k\) nonzero entries, \(z_0\ge2\delta N\), and \(L_0=2k\); hence \(q_{U(r)}\ge e^{-C_\delta r}\) for \(r\le\delta N\). It would be false to remove the plateau or equivalent visibility condition at larger uncalibrated balanced degrees, as shown by the exact invisible signatures in d21ac37d.

## 3. Exact observable inverse with an explicit reference cost

Use the full observed compression matrix \(D\) and determinant \(p\). For Haar reference and fixed observation coordinates, let \(T_G f(D,p)=\mathbb E[f(U)\mid D,p]\) on central functions, where \(G=SU(r)\) on the hidden space. The exact fibre result proves this is subgroup-averaged completion for every actual row. Its adjoint is genuine independent Haar-frame observation expectation on central functions. The same compact character argument as for the rank-one inverse gives orthogonality
\[
     \langle T_G\chi_\lambda,T_G\chi_\nu\rangle_{\rm open\,CUE}
                  =\delta_{\lambda\nu}\,q_{\lambda,G},\qquad
          q_{\lambda,G}=\dim V_\lambda^G/d_N(\lambda).
\]
Indeed conditionally average one factor given the observed data, then Haar-average the independent frame on the other to get the exact multiplier (1) of d21ac37d. For any finite balanced character sum supported in \(k\le AN\), define \(\hat f=\sum_\lambda c_\lambda T_G\chi_\lambda/q_{\lambda,G}\). Its conditional observation expectation is \(f(U)\) for every fixed \(U\), by exact subgroup projection. Its Haar-reference variance is at most \(e^{C_A r}\operatorname{Var}_{\rm CUE}f\) after removing the unchanged constant mode, by (1).

For the actual canonical form factor \(V_N\), every character lies in balanced degree at most \(7N/4\) by its mixed-tensor trace-square expansion, and its CUE variance is \(O(1/N)\) by the earlier exact cumulant proof. Thus the determinant-calibrated full-matrix estimator of this unchanged statistic has reference variance \(\le C e^{C' r}/N\), in particular tends to zero for \(r=o(\log N)\). For fixed \(r\) this gives a genuine \(O_r(1/N)\) bound. This is separate from the positive all-completion certificate that works for far larger \(r\) without demanding unbiasedness; neither a bound on this inverse's variance for a singular native input nor success of its native expectation is asserted. For higher-rank **eigenvalue-only** observations the exact law identifiability of e50f4f26 holds through a triangular Schur scheme; the present full-matrix reference norm bound does not automatically transfer to that scheme. No BGS limit conclusion is claimed.


## 4. Exponential rank cost is genuinely necessary in general

For \(N\ge3\) take the balanced signature \(\lambda=(N-1,-1,\ldots,-1)\), of degree \(k=N-1\). Its representation is \(\operatorname{Sym}^N(\mathbb C^N)\otimes\det^{-1}\). For \(r\ge2\) the symmetric-power splitting across the hidden and retained coordinate spaces is exactly
\[
 \operatorname{Sym}^N(E\oplus W)=
    \bigoplus_{j=0}^N \operatorname{Sym}^{j}(E)
                      \otimes\operatorname{Sym}^{N-j}(W).
\]
Since \(\operatorname{Sym}^{j}\mathbb C^r\) is a nontrivial irreducible of \(SU(r)\) when \(j>0\), only \(j=0\) contributes. The determinant twist is trivial on \(SU(r)\), so
\[
 q_{\lambda,SU(r)}
  =\frac{\binom{2N-r-1}{N}}{\binom{2N-1}{N}}
  =\prod_{j=0}^{r-1}\frac{N-1-j}{2N-1-j}
  <2^{-r}.
\]
It is \(\exp[-\Theta(r)]\) for \(r\le cN\) and fixed \(c<1\). Thus the exponential-in-rank qualitative squared inverse cost from (1) is unavoidable even on the band \(k<N\), for the class of **all** central character tests. By Haar character orthogonality the minimum reference squared norm of any unbiased estimator of this single character is exactly \(1/q_{\lambda,SU(r)}\), since its component along \(T_G\chi_\lambda\) is compulsory. This is a true lower bound for full matrix + determinant observation, not an asserted lower bound of this size for the specific canonical statistic or for a positive pathwise completion score.
