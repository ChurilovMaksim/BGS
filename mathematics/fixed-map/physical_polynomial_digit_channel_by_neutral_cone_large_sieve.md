# The true Heisenberg channel mixes a polynomial-dimensional physical digit register

Use the original fixed physical $U_N$, $N=41^n$, the base-41 position split $x=d+Ky$ and actual reduced channel $\Phi_m$ of the preceding *literal digit subsystem* theorem (fa8f118d). This is an additional conclusion for the actual register in its native coordinate axes; it does not assert invariance under arbitrary moving input/output metaplectic encodings. Let $K=41^j\mid N$. For some fixed $\delta>0$ the following holds uniformly for **all** $K\le N^\delta$, including polynomially growing quantum registers, and any translated clock band of length $D\asymp N$. Write $\|\cdot\|_2$ for the Hilbert--Schmidt norm (normalizing it by ambient dimension gives identical induced norms). For every empirical clock law bounded by $C/D$ there,
\[
 \sup_{X\ne0}\ \frac{\mathbb E_m\|(\Phi_m-\mathcal D_K)X\|_2^2}{\|X\|_2^2}
       \le \frac C{\log N}.                                                   \tag{1}
\]
The same bound holds with an arbitrary untouched reference tensored on both channels and with general joint operators $X$. Smooth normalized averages as in fa8f118d (in particular the original canonical squared tent) satisfy
\[
  \|\mathbb E_m\Phi_m-\mathcal D_K\|_{2\to2}\le C/\log N.                     \tag{2}
\]
For the genuine *single-clock* register channels the sharper diamond estimates are
\[
 \left(\mathbb E_m\|\Phi_m-\mathcal D_K\|_\diamond^2\right)^{1/2}
       \le C K^{3/2}/\sqrt{\log N},\qquad
 \|\mathbb E_m\Phi_m-\mathcal D_K\|_\diamond\le C K/\log N                    \tag{3}
\]
with smooth weights only in the second assertion. Thus the actual channel tends to depolarizing completely at typical individual clocks for $K^3=o(\log N)$, and its actual smooth mean completely depolarizes for $K=o(\log N)$. It is the Hilbert--Schmidt input/output conclusions (1)–(2), not the growing diamond conclusions, that reach polynomial register dimension. In (1) the input can be chosen adversarially with knowledge of the entire clock band but not in response to each clock before taking the stated supremum.

## Physical splitting and a dimension-free arc estimate

Write $\mathcal Q=\operatorname{Ad} U_N$ and $E(J)$ for its spectral projection on the angular arc $J$. Embed the traceless digit algebra by $X\mapsto X\otimes I_{N/K}$ into normalized physical HS space, with image projection $P$. As in fa8f118d the image lies in a sparse Weyl coordinate list: in the $(k,c)$ convention for the conic estimate (position character $k$, spatial shift $c$), it is the union of
\[
 S_0=\{(0,c):0<|c|<K\},\qquad
 S_1=\{(lN/K,c):1\le l<K,\ |c|<K\}
\]
with labels centered modulo $N$. The scalar is absent. This is obtained from the exact no-carry matrix units of that physical algebra; neither a different ensemble of Weyl perturbations nor classical coarse graining is being substituted.

Fix the sufficiently small exponent $\kappa_*>0$ in TRACE1509 with its mixed logarithmic high-Weyl power $\gamma>0$. Choose $\delta<\min(1/100,\gamma/8,(1-\kappa_*)/2)$. Every $S_1$ label has centered $|k|\ge N/K\ge N^{1-\delta}$; its entire list has at most $2K^2=o(N^{\gamma/2})$ elements. The arbitrary sparse high-subspace arc estimate of TRACE1509 gives
\[
 \|P_{S_1}E(J)P_{S_1}\|\le C/\log N,\qquad |J|\le c_1/\log N,
\]
uniformly over all such arcs. Equivalently, on the full $S_1$ block the nonzero-lag Schur row bound is $2K^2 C N^{-\gamma}$ through $c\log N$, by the mixed high row estimate, so positive Fejér gives the same conclusion.

The entire remaining *line*, rather than a ball of radius $K$, is crucial. On each $s=(0,c)\in S_0$, the stable and unstable coordinates $u=k+c/\sqrt2$ and $v=k-c/\sqrt2$ have equal absolute value. Therefore the polynomially conditioned conic weight $b$ in b102752b is **identically one on the whole line**. Use that result's signed estimate
$\|b P' \mathcal Q P'' b^{-1}\|\le1/4$ for arbitrary two submasks of $0<M\le N/100$. To justify the insertion of these masks, choose $R=N^{1/50}$ and increasing balls of radii $8^jR$ through $H=\lfloor c\log N\rfloor$, shrinking $c>0$ to keep even the last ball in $M\le N/100$. The actual one-edge truncation error and telescoping estimate (21969cae (3), b102752b before (2)) are superpolynomial for this *fixed* initial exponent; no limit order involving a moving exponent is invoked. Both ends are projected down to $S_0$ and all intermediate diagonal $b$ factors cancel. The unweighted telescoping error is added **outside** the conic expression. This proves
\[
 \|P_{S_0}\mathcal Q^{h}P_{S_0}\|\le 4^{-|h|}+O_A(N^{-A}),
              \qquad 1\le |h|\le H.                                         \tag{4}
\]
The endpoint factor $(1+R)^{48}$ for general returning endpoints is absent on this exact line, and negative lags follow by adjunction. Fejér's positive arc majorant at any center now gives $\|P_{S_0}E(J)P_{S_0}\|\le C/\log N$: its angular kernel $|H^{-1}\sum_{h=0}^{H-1}e^{ih\theta}|^2$ is bounded below on $|\theta|\le c/H$, has coefficient mass per lag at most $1/H$, and the nonzero-lag norms in (4) have bounded sum. Finally,
\[
 \sup_{|J|\le c_1/\log N}\|P E(J)P\|
     \le \sup_J\big(\|E(J)P_{S_0}E(J)\|+\|E(J)P_{S_1}E(J)\|\big)
     \le C/\log N=:\omega_N.                                                \tag{5}
\]
Here reciprocal orthogonal projection sandwiches have the same norm; no off-block entry counting or phase positivity is needed.

## Operator-valued time averaging without a rank cost

We give the finite large-sieve argument, since entrywise Cauchy alone would forfeit the polynomial-dimensional assertion. For any orthogonal projection $P$ with $\sup_{|J|\le 1/D}\|P E(J)P\|\le\omega$, and any unitary $\mathcal Q$ with spectral resolution $E$, one has
\[
 \left\|\frac1D\sum_{m=M}^{M+D-1}\mathcal Q^{-m}P\mathcal Q^m\right\|
             \le C\omega .                                                  \tag{6}
\]
A common clock translation is unitary conjugation, so begin at zero. In dual synthesis form it suffices to show
$\|\sum_{m=0}^{D-1}\mathcal Q^{-m}v_m\|^2\le C D\omega\sum_m\|v_m\|^2$ for $v_m\in\operatorname{ran}P$. Put $F(t)=\sum_m e^{-imt}v_m$. In finite dimension its left hand side is $\sum_\lambda\|E_\lambda F(\theta_\lambda)\|^2$. For normalized Haar measure on the angle circle take the de la Vallée-Poussin kernel $k=2F_{2D}-F_D$, where $F_d(t)=d^{-1}|\sum_{j=0}^{d-1}e^{ijt}|^2$. Its Fourier coefficients are precisely one for $|h|\le D$; hence $k*F=F$, $\int|k|\le3$, and $|k(t)|\le CD/(1+D^2\operatorname{dist}(t,2\pi\mathbb Z)^2)$. Vector Cauchy--Schwarz gives
\[
 \|E_\lambda F(\theta_\lambda)\|^2
  \le 3\int |k(\theta_\lambda-t)|\|E_\lambda F(t)\|^2\,dt/(2\pi).
\]
For each $t$, insert $P$ on both sides of $\sum_\lambda |k(\theta_\lambda-t)|E_\lambda$. Partition into $1/D$ arcs by distance from $t$; positivity gives operator norm at most $CD\omega\sum_{j\ge0}(1+j^2)^{-1}$. Ordinary Parseval on the vector polynomial finishes (6), without assuming operator measures commute or losing $\operatorname{rank}P$. Dominating empirical weights by $C/D$ preserves the positive statement. Embedded traceless inputs and the reduced HS projection have precisely the normalized physical norms here; the scalar blocks cancel. Equations (5),(6) prove (1). With an arbitrary reference expand $X$ in reference HS matrix units, apply (1) to each physical block and sum the squares. This does not upgrade the assertion to arbitrary unobserved higher-digit environment states.

For (2), any pair of unit physical HS vectors $x,y$ in $\operatorname{ran}P$ has complex spectral measure $\langle x,E(\cdot)y\rangle$ of total variation at most $\omega_N$ on every $1/D$ arc by partition Cauchy--Schwarz and (5). Integrating the smooth clock kernel $O((1+D^2\operatorname{dist}(\theta,2\pi\mathbb Z)^2)^{-1})$ as in fa8f118d gives the bound uniformly over the unit vectors; take their supremum. For the individual-clock part of (3) sum (1) over a normalized HS basis of $K^2-1$ traceless inputs and apply the finite inequality $\|\Delta\|_\diamond\le\sqrt K\,\|\Delta\|_{\mathrm{superop,F}}$ proved there. For the mean use $\|\Delta\|_\diamond\le K\|\Delta\|_{2\to2}$: a rank-one trace-norm unit input $|x\rangle\langle y|$ with an arbitrary ancilla has left and right Schmidt supports of dimension $\le K$ in that ancilla. After acting only on the register its output has rank at most $K^2$, hence trace norm at most $K$ times its HS norm. The HS operator bound is unchanged by tensoring identity. Singular value decomposition handles general inputs.

**What remains unresolved.** A single-clock polynomial register's complete diamond convergence is not inferred by interchanging supremum and averaging. Even (2) is a coarse physical channel in the stated normalized-HS norm, not the full physical unitary at $K=N$. In particular the unweighted global scalar $V_N$, its signed off-diagonal residual and weak Sine-2 remain unevaluated.
