# Mixed tape signs with only one exact native character: literal second-jet separation of the two Hamiltonian shores

**Candidate sequel to TRACE-2052 and TRACE-2053, awaiting independent audit/registry allocation.** Keep the same actual \(U_N=e^{iN\tau A_N}M_N\), \(\tau=10^{-80}\), zero characteristic, odd \(N\). Work in the physical torus convention \(F=\Phi_\tau L\), \(L=\begin{pmatrix}3&-4\\-2&3\end{pmatrix}\), of FM-001/TRACE-1177. We use both physical coordinate axes \(e=e_1,e_2\); the latter is particularly important because the vertical-mode leading phases do not separate the two signed groups at first order. A reversed Egorov convention is handled by conjugating the pair of generators for the inverse map by \(F^{-1}\). An arbitrary reordered kick/bare map with the axis held fixed instead of transformed by the coordinate change is not needed here.

Fix tape multiplicities \(k_+,k_-\), \(k=k_++k_-\ge1\), and the signed translation character spaces and sign-preserving invariant matching span \(\mathcal I_N^\pm\) of TRACE-2052. Restrict its simultaneous signed translations to the single physical axis \(t e\); write \(P^{\pm,e}_{j,N}\), \(j\in\mathbb Z/N\), for the corresponding scalar total-character projections. We prove that for every fixed \(k_+,k_-\) there are \(\theta<1,N_0\) such that
\[
  \sup_{j,j'\bmod N}\left\|P^{\pm,e}_{j',N}Q_N P^{\pm,e}_{j,N}
                        |_{(\mathcal I_N^\pm)^\perp}\right\|\le\theta
          \quad(N\ge N_0,\ N\text{ odd}),\qquad
          Q_N=(\operatorname{Ad}U_N)^{\otimes k}.                     \tag{1}
\]
This allows coherent superposition of the entire unprescribed transverse signed total coordinate. It is not a gap on a union over multiple prescribed scalar characters. No conclusion for broad signed masks, unmonitored histories or the native Heisenberg signed complement is supplied.

## 1. Signed translations after a common classical straightening

The classical subgroup now consists of the paired generators
\[
       (T_{te},T_{-te}),\qquad
       (F^{-1}T_{te}F,F^{-1}T_{-te}F).
\]
Its smooth closure has field pairs \((e,-e)\), \((Y,-Y)\), where \(Y=(F^{-1})_*e\), \(S=L^{-1}\), \(v=Se\) and \(\int Y=v\), as in TRACE-2053 §1. Smooth signed translation averaging acts independently in the two components at parameters \(t,-t\), and gives \((\bar Y,-\bar Y)\) with \(\bar Y=(a(x_\perp),b)\) in parallel/perpendicular coordinates, \(b=v_\perp=2\) or \(4\). The same symplectic shear \(H(x)=x+u(x_\perp)e\), \(u'=(v_\parallel-a)/b\), mean zero \(u\), conjugates both entries, yielding field pairs \((e,-e)\), \((v,-v)\), \((Y',-Y')\) with \(Y'=H_*Y\). The two constant vectors \(e,v\) are independent. Hence after this common shear the closure contains all signed translations \((T_t,T_{-t})\), \(t\in\mathbb T^2\). The shear is used only classically, never as an implemented quantum gate.

For any nonzero coefficient of \(Y'\) at label \(m\), write it as \(\alpha_m Jm\), \(J(q,p)=(p,-q)\), and \(s_m=\bar\alpha_m/\alpha_m\). Signed Fourier averaging as in TRACE-2052 gives the complex Lie field pair
\[
                  (V_m,s_m V_{-m}),\quad
                  V_m=Jm\,e(m\cdot x),\quad |s_m|=1.                \tag{2}
\]
The minus field and reality yield the plus conjugate coefficient at the negative label, so no additional negative sign occurs in \(s_m\). Taking negative modes replaces \(s_m\) by \(\bar s_m=s_m^{-1}\). The common bracket coefficient at labels \(m,n\) and \(-m,-n\) is \(-2\pi i\det(m,n)\). Thus whenever \(\det(m,n)\ne0\) the Lie algebra contains the joint mode at \(m+n\) with ratio \(s_ms_n\). Distinct ratios for the same nonzero label separate the two shores there by complex linear combination. Bracketing the separated mode with joint modes and their negatives, and then taking real and imaginary parts, extends isolation to other nonparallel labels. We now show actual ratio separation for both axes.

## 2. Horizontal axis: first-jet phase triangle

The actual ordinary-half \(g\) from TRACE-2052 (2) has \(r_{\pm1}=1/2\), \(r_{\pm6}=r_{\pm8}=-1/4\), \(r_{\pm7}=-1/2\), \(r_0=1\). Choose \(e=e_1\) and the wavevectors
\[
             k_b=(1,0),\quad k_c=(6,1),\quad k_d=(7,1)=k_b+k_c.
\]
Their \(k_i\cdot e\) are nonzero and \(\det(k_b,k_c)=1\). Under \(m_i=L^T k_i\) their labels are \((3,-4),(16,-21),(19,-25)\); all along-\(e_1\) frequencies are nonzero. The Fourier coefficients of \(g\) are \(g_{k_b}=1/20-i/200\), \(g_{k_c}=-g_{(0,1)}/4\), \(g_{k_d}=g_{(0,1)}/2\), and \(g_{(0,1)}=(-3-4i)/1000\). In the first-jet formula of TRACE-2053, using the symplectic identity \(S Jk=J L^T k\), the coefficient relative to \(Jm_i\) is
\[
             -2\pi\tau(k_i\cdot e)g_{k_i}+O(10^{28}\tau^2).
\]
The error includes the shear; its explicitly displayed transverse function has no coefficient at \(m_i\). All leading coefficient magnitudes exceed \(2\pi\tau/1000\). In particular all \(\alpha_{m_i}\) are nonzero. Their leading ratios at \(m_c,m_d\) agree (the Fourier coefficients are real multiples of the same vertical anchor), while the ratio at \(m_b\) is \((99+20i)/101\). As in TRACE-2052, the relative error is less than \(10^{-48}\) and
\[
                   |s_{m_b}s_{m_c}-s_{m_d}|>1/10.
\]
The two joint brackets and the direct mode separate \((V_{m_d},0),(0,V_{-m_d})\). Bracketing with opposite modes of \(m_b,m_c\) isolates these two unimodular generators on both shores. Their integer combinations and nonparallel brackets generate all modes independently, as in TRACE-2052 §1.

## 3. Vertical axis: first-jet phase locking is broken by the second jet

Now \(e=e_2\). The first-jet coefficients of \(D X e_2\) occur only at vertical frequencies \(k_2=\pm1\), since the native symbol has no higher vertical frequencies and the horizontal part differentiates to zero in \(e_2\). Their transformed labels \(m=L^T k\) have along-\(e_2\) component \(-4k_1+3k_2\ne0\) for integral \(k_1\). Consequently the signed-translation average of this entire first jet is exactly zero. From TRACE-2053 (3), \(\|\bar Y-v\|_\infty\le 2\cdot10^{11}\tau^2\); the periodic mean-zero primitive for the shear gives \(\|u\|_{C^1}\le10^{12}\tau^2\). In contrast to the generic case, here the shear starts at order \(\tau^2\). The bound \(\|Y-v\|_{C^1}\le10^{13}\tau\) of TRACE-2053 and the exact expression \(H_*Y(z)=DH(H^{-1}z)Y(H^{-1}z)\) give
\[
                 Y'=Y+u'(x_\perp)b e_2+O(10^{27}\tau^3)             \tag{3}
\]
uniformly. The two errors are bounded by \(\|DY\|_\infty\|u\|_\infty\) and \(\|u'\|_\infty\|Y-v\|_\infty\). The displayed correction remains purely transverse so vanishes in every frequency with nonzero along-\(e_2\) component.

We give an explicit Taylor bound rather than presume that a second-order formal expansion proves anything at the fixed literal parameter. In physical coordinates \(X=-J\nabla g/(2\pi)\), \(Y_\tau=(\Phi_{-\tau})_*e_2\). For the derivation bracket \([X,Z]=DZ\,X-DX\,Z\), differentiation of the pushforward gives
\[
  \partial_s^j(\Phi_{-s})_*e_2=(\Phi_{-s})_*(\operatorname{ad}_X^j e_2),
  \qquad
  Y_\tau=e_2+\tau[X,e_2]+\tfrac{\tau^2}{2}[X,[X,e_2]]+O(10^{16}\tau^3).
                                                                         \tag{4}
\]
Indeed \(\|X\|\le30,\|DX\|\le10^4,\|D^2X\|\le10^7\). The fixed Fourier support \(|k|\le10\) and \(\sum_k|g_k|\le1+4/10+4/100+4/100<2\) give \(\|D^3X\|\le2(2\pi)^3 10^4<10^8\), since the coefficient of \(X\) has norm \(|k||g_k|\). Put \(Z=[X,e_2]=-DX e_2\). Then \(\|Z\|\le10^4,\|DZ\|\le10^7,\|D^2Z\|\le10^8\). The bracket \([X,Z]\) has norm at most \(4\cdot10^8\), derivative norm at most \(30\cdot10^8+3\cdot10^{11}\), and \([X,[X,Z]]\) norm smaller than \(10^{14}\). For \(|s|\le\tau\), the pushforward norm of this last field is at most \(e^{10^4|s|}\) times its norm; Taylor with integral remainder therefore implies (4) with ample margin. After the fixed matrix \(S\) and the shear error (3), use the global conservative \(10^{28}\tau^3\) remainder at each of our nontransverse frequencies.

Write \(k=(n,1)\), \(m_n=L^T(n,1)\). The coefficient of \(X\) relative to \(Jk\) is \(-i g_k\), and that of \([X,e_2]\) is \(-2\pi k_2 g_k\). Using \([V_a,V_b]=-2\pi i\det(a,b)V_{a+b}\), the coefficient of the double bracket at \(k\) is
\[
      4\pi^2\sum_{a+b=k} b_2\det(a,b)g_a g_b .
\]
When \(k_2=1\) and the only available vertical indices are \(0,\pm1\), the term with \(b_2=0\) vanishes, and all nonzero terms have \(a=(h,0), b=(n-h,1)\), \(\det(a,b)=h\). As \(S Jk=Jm_n\), (3)--(4) prove for \(n=0,1,6\) (all transformed labels nontransverse)
\[
 \begin{split}
 \alpha_{m_n}&=-2\pi\tau g_{(n,1)}
              +2\pi^2\tau^2\sum_h h\,g_{(h,0)}g_{(n-h,1)}+E_n,\\
 |E_n|&\le10^{28}\tau^3 .
 \end{split}                                                         \tag{5}
\]
This is an ordinary-half physical Fourier calculation. It is insensitive to an additive scalar constant of \(g\), since \(h=0\) has weight zero.

Define \(C_n=\sum_h h\,g_{(h,0)}g_{(n-h,1)}/g_{(n,1)}\). Here \(|g_{(n,1)}|\ge1/800\) for \(n=0,1,6\). The exact values are
\[
       C_0=i/400,\qquad C_1=-1/20+i/400,\qquad C_6=7+21i/400 .        \tag{6}
\]
For explicit independent reproduction: the horizontal coefficients are those of \(\cos14\pi q+r(q)/10+r(q)\sin(2\pi q)/100\), so
\[
       g_{(h,0)}=\tfrac12{\bf1}_{|h|=7}+r_h/10
                       +(r_{h-1}-r_{h+1})/(200i).
\]
The vertical ones are \(g_{(n,1)}=(-1)^n r_n(-3-4i)/1000\). Substituting the nine specified \(r_n\) (all others zero) yields (6) by finite rational arithmetic; an independent finite replay computes these sums. In particular all three leading phases equal \(s_*=\overline{g_{(0,1)}}/g_{(0,1)}\), since their \(g\)'s differ only by nonzero real factors. However their second-order corrections do not lock.

Divide (5) by \(-2\pi\tau g_{(n,1)}\) to obtain \(1-\pi\tau C_n+O(10^{32}\tau^2)\); this is nonzero at the literal \(\tau\). Since \(|C_n|<8\), the identity \((1+\bar z)/(1+z)=1+\bar z-z-(\bar z-z)z/(1+z)\) bounds the phase ratio, with \(|z|\le 26\tau+10^{32}\tau^2<1/2\), by
\[
  s_{m_n}=s_*\big(1+2\pi i\tau\,\Im C_n\big)+R_n,
                          \qquad |R_n|\le10^{35}\tau^2 .              \tag{7}
\]
In particular \(|s_{m_1}-s_{m_0}|\le2\cdot10^{35}\tau^2\), whereas
\[
      |s_{m_6}-s_{m_0}|
      \ge 2\pi\tau(20/400)-2\cdot10^{35}\tau^2 >\tau/4 .             \tag{8}
\]

The joint fields (2) at \(m_0,m_1\) exist, and their determinant has modulus one. The bracket of \(m_1\) and \(-m_0\) produces the joint field at \(h'=m_1-m_0=L^T(1,0)\) with ratio \(t=s_{m_1}/s_{m_0}\). Repeatedly bracket this \(h'\) field with the \(m_n=L^T(n,1)\) field starting at \(n=0\): every relevant determinant is one in magnitude. After six additions this gives the joint mode at \(m_6\) with ratio \(s_{m_0}t^6\). Because the ratios have unit modulus,
\[
       |s_{m_0}t^6-s_{m_0}|
         \le6|t-1|\le12\cdot10^{35}\tau^2 <\tau/100 .
\]
Combining with (8) exhibits two strictly different actual ratios at **the same** label \(m_6\). The difference is at least \(\tau/5\). This is a genuine literal nonperturbative nonzero anchor certified by the second jet and its remainder, not a phase chosen generically. Linear combination isolates the two shores at \(m_6\) as in §1. Repeated bracketing each isolated field with the joint \(-h'\) field reaches the isolated modes \(m_1,m_0\), since \(\det(m_n,-h')\ne0\) at every step. Reversing the second-shore labels gives the same path there. Complex conjugation gives both negatives of these two isolated unimodular generators, and nonparallel brackets then give all Hamiltonian modes independently.

For either axis, the smooth closure after the common shear therefore contains the independent Hamiltonian groups acting on the two shores. Conjugate back by \((H,H)\), which preserves this product Hamiltonian class. Together with the linear-coordinate convention and, if needed, inverse-map conjugacy, this is the signed one-axis analogue of TRACE-2052 (7).

## 4. Macro invariant law and actual quantum scalar gap

The fixed-degree positive Husimi/Egorov, compactness and two-character argument of TRACE-2052 §2 applies with the scalar exact translations of TRACE-2053. A near-lossless sequence of exact signed scalar-character inputs and outputs gives a probability invariant under the two respective signed one-axis action groups, hence the independent Hamiltonian groups just proved. Its scalar signed total in the unmonitored coordinate's conjugate linear direction is fixed by the exact input character. Restricting to the finitely many within-shore equality strata, the independent product-Haar classification of TRACE-2052 §2 holds without change. A nonzero within-shore block charge gives Haar on the primitive scalar circle, so cannot occur on a fixed scalar level. Consequently the measure is supported on sign-preserving balanced matching loci, not cross-shore pairings.

Choose a same-shore outgoing/incoming pair having positive macro collision mass. Reduction to it retains approximate trace-norm invariance under every fixed one-axis native word, with the sign parameter merely reparametrized by \(t\mapsto-t\) when the selected shore is negative. Its reduced Weyl density is in general **not diagonal** in the unconstrained transverse labels. The non-diagonal compact-limit trace-class argument and the all-state positive angular chord Egorov used in TRACE-2053 §3 exclude positive collision mass except in the exact identity label: those arguments require only one-pair invariance under the same two ordinary one-axis groups, not full character diagonalization. Their hypotheses are exactly met by the reduced density here. Positive mass therefore yields a same-shore exact scalar pair of uniformly positive norm. Insert/remove that identity tensor, which intertwines the actual step and both signed scalar-character projections, preserving the degree-lowered sign-preserving matching orthogonality. Induction on the total degree as in TRACE-2052 §3 proves (1).

In particular every sequence of individual exact signed scalar monitor projections, with the same fixed sign pattern and one native step between successive dates, contracts the sign-preserving invariant complement by \(\theta^h\) after \(h\) such steps. This allows unprescribed coherent transverse signed coordinates even in mixed proper-period difference calendars. No bound on a sum over multiple scalar values is inferred, and no explicit magnitude of \(-\log\theta\) is established. The missing broad physical mass and sign-sensitive deterministic Heisenberg-time limit remain open.

**Validation boundary.** TRACE-2052 and TRACE-2053 supply the reviewed paired and one-axis analytic arguments, including all-state chord transport. The genuinely new part is signed one-axis independent Hamiltonian generation at the literal parameter, notably the second-jet ratio mismatch (5)--(8) and the signed group straightening. Finite rational Fourier, lattice and remainder-budget checks validate those algebraic constants, not the full analytic theorem.
