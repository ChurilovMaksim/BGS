# Entire-phase-residue spin echo and finite literal returns

**Registry anchor:** `BGS-TRACE-820`.

We pass from the eight flat two-spatial-port rows in [the native multiport prefix calculation](physical_native_41_multiport_prefix_returns.md) to their entire nonzero phase residues. Thus every earlier prefix boundary inside those selected components is allowed to be crossed. All within-level insertions and all support cardinalities are retained. The result below is a finite signed trace bound for these selected original words, not for the complete rare trace or form factor.

Fix \(p=41\), \(\tau=10^{-80}\), \(N=p^n\) with \(n\ge2\) even, \(N_0=N/p\), \(H=N/p^2\), and \(T=5p^{n-1}=5pH\). The bare normalization is \(M_N|_{E_r}=\mu_N e_T(r)I\), \(\gamma_N=\mu_N^T\). At the clock \(m=kT\) put \(q=kp\), \(J=m/5=qH\). The eight selected components are
\[
 (r;\text{ports})=(7;2,7),(7;5,6),(8;1,5),(8;4,7),
 (9;0,6),(9;2,3),(39;1,5),(39;4,7),
\]
where \(r\) is read modulo \(p\). Within each port pair exactly one cross rail and its adjoint are incident. The first four have modulus \(|c|=\sqrt{40400}/4000\), the last four \(\sqrt{10100}/4000\).

**Finite literal conclusion.** Write \(\beta=N\tau|c|\). For every even exponent \(2\le n\le32\), \(1\le k\le16\), and each of the two literal amplitudes, the phase-unwound normalized full-residue return \(Z\) on a selected component satisfies
\[
 \left|Z-\left(1-\frac{q^2H\beta^2}{2}\right)\right|
 <\frac{q^2H\beta^2}{60000}.
\]
In particular its real part is positive and strictly below its bare value. The normalized union of all eight has bare state mass \(80/p^2\); at \(n=32,k=13\) its complex deficit from this mass has the disk of Section 5, with center approximately \(4.263541937610658607834\cdot10^{-8}\) and rigorously bounded radius \(<3.2040\cdot10^{-13}\). This explains an actual selected contribution after crossing all earlier prefixes. It is not a new whole-band bound: the separate earlier [canonical finite estimate at \(n=32\)](physical_native_41_cayley_spectral_barriers.md) concerns the full observable and is not an input here.

## 1. Exact Zak cells and five-step sewing

Write \(e_s(x)=\exp(2\pi i x/s)\), \(\lambda=3+2\sqrt2\) with \(\sqrt2\equiv17\bmod p\), \(\Lambda=\lambda^5\), and \(\eta=p^{-1}\log\Lambda\). In the Zak basis
\[
 |y,\ell\rangle=p^{-1/2}\sum_{t\bmod p}e_p(-\ell t)|y+N_0t\rangle,
 \qquad y\bmod N_0,\ \ell\bmod p,
\]
the equality \(\lambda^{T/p}=1+\kappa N_0\bmod N\), \(\kappa=\eta\bmod p\), makes the bare phase residue \(r=\kappa(y\bmod p)\ell\bmod p\) exact. A raw Weyl mark \(W(u,v)|x\rangle=e_N(v(x+u/2))|x+u\rangle\) sends this Zak vector to
\[
 e_N(v(y+u/2))e_p((\ell-v)j)|y',\ell-v\rangle,
 \quad y'=y+u\bmod N_0,\quad j=(y+u-y')/N_0.
\]
Thus on a cell \(x_0=y\bmod p\), the literal legal cross mark from residue \(r\) to \(r'\) is given by
\[
 v x_0(x_0+u)+(r'-r)x_0/\kappa-ru/\kappa=0\bmod p .
\]
This is the same stationary graph used in the multiport census, now an exact incidence condition for the entire rank-\(H\) cells. Since \(r\ne0\), both \(x_0\) and \(\ell\) are units. Bare dilation carries \(x_0\) through its five-element cycle, taking \(\ell\) to \(\lambda^{-1}\ell\). Each chosen pair of cycles has one active cell in each spatial port, with the single raw Weyl unitary \(W\) connecting them. Exhaustive incidence in the primitive mod-\(p\) graph gives no other edge touching them in this residue; this does not assert reducing subspaces in the full unitary.

Identify the second active cell with the first via \(W\) and remove the bare scalar \(M_0=M_N/\mu_N\). Set \(F_1=M_0^5\) on the first active cell and \(F_2=W^*M_0^5W\) from the second. The compressed kick is identity outside those cells; its spin block after a constant phase gauge is \(e^{i\beta X}\), \(X=\left(\begin{smallmatrix}0&I\\I&0\end{smallmatrix}\right)\). Eliminate the free directed arms, each of length five; their interior determinant is one. The secular determinant of the phase-stripped return is then
\[
 \det(I_{2H}-z^5 V(\beta)),\qquad V(\beta)=e^{i\beta X} B,\quad B=\operatorname{diag}(F_1,F_2).
\]
In particular the trace at \(5\mid m\) is five times the trace of \(V(\beta)^{m/5}\); the full component has dimension \(10H\). The eigenvalues of each \(F_i\) are the same simple set \(e_{pH}(r_i)\), with \(r_i\equiv r\bmod p\) in \(0\le r_i<pH\); \(F_i^H=e_p(r)I\) and \(B^J=I\). Here each \(F_i\) is a possibly phased full affine cycle: on the fiber \(j=(y-x_0)/p\bmod H\) its permutation is \(j\mapsto\Lambda j+(\Lambda-1)x_0/p\) for \(F_1\) and uses \(x_0+u\) for \(F_2\). Both translations are units, giving full cycles by the geometric-sum valuation. Their compositions differ by translation \((\Lambda-1)^2u/p\), of valuation one, so even the permutations fail to commute when \(n\ge4\).

Expansion of each original exponential with a bare resolution after every generator insertion identifies the trace of this compressed-generator unitary with exactly the original confined paths. Finite-dimensional absolute convergence permits regrouping. These are not paths obtained by compressing the exponential of the full generator. At \(m=kT\) the normalized phase-unwound trace on this component is therefore \(Z(\beta)=\operatorname{Tr}(V(\beta)^J)/(2H)\).

## 2. Exact Hadamard transition and quadratic coefficient

A normalized port eigenket at one of the \(r_i\) has mass \(1/5\) in each of its five Zak cells because bare dilation permutes them unitarily. Restrict to the active cell and multiply by \(\sqrt5\); this gives a normalized eigenket of \(F_1\) or, after the rail identification, \(F_2\). Between any two such full port eigenkets there is exactly one legal simple stationary root for the forward raw Weyl rail, by the primitive incidence census. At even \(n=2h\), the simple root lifted mod \(p^h\) gives a single top-digit sum of modulus \(p^h/T\). Only the active-cell pair contributes to that full Weyl element by the exact incidence in Section 1. Its modulus is therefore \(1/5\) times the fiber overlap modulus. Consequently the two fiber eigenbases are **exactly mutually unbiased**:
\[
 |\langle\phi_{1,i},\phi_{2,j}\rangle|=5\sqrt N/T=H^{-1/2}
 \quad\text{for all }i,j .
\]

Let \(E_j=F_1^jF_2^{-j}\), \(X_j=B^j X B^{-j}\). Both are \(H\)-periodic. The coherent matrix
\[
 \sum_{j<H}E_j=H\sum_i P_{1,i}P_{2,i}
\]
has each singular value equal to \(\sqrt H\), because the matching one-dimensional overlaps have modulus \(H^{-1/2}\). In particular \((\sum_{j<H}X_j)^2=H I_{2H}\), so the entire static fourth trace is \(H^2\) when normalized by \(2H\). The physical ordering gives
\(Z(\beta)=\operatorname{tr}_{2H}\prod_{j<J}e^{i\beta X_j}\).
Conjugation by the spin grading shows \(Z\) is even. For \(j\not\equiv l\bmod H\), \(\operatorname{tr}_{2H}(X_j X_l)=0\): the relative Weyl translation has valuation \(1+v_p(j-l)<n-1\), so it fails cell closure. Equal residues give identity. This proves
\[
 [\beta^2]Z=-J/2-H\binom q2=-q^2H/2 .
\]

## 3. Signed chronological fourth coefficient

Write \(a_j=\Lambda^j\bmod pH\) and \(t_j=(\Lambda^j-1)/p\bmod H\), so the \(t_j\) enumerate \(\mathbb Z/H\mathbb Z\) and \(\Lambda\) has order \(H\) mod \(pH\). To see the closure condition directly, put \(G_j=M_0^{5j} W M_0^{-5j}\); then \(E_j=G_j^*W\). In either alternating spin block of a fourth word the \(G_j\) labels have opposite signs at alternate positions. The trace of a raw Weyl restricted to the active Zak cell vanishes unless both coordinates are divisible by \(N_0=pH\): return of \(y\) requires this for the translation, and summing the modulation character over \(y=x_0+pj,\ j\bmod H\), requires it for the modulation. As \(u,v\) are units, closure is precisely
\[
 a_1+a_3=a_2+a_4,\qquad
 a_1^{-1}+a_3^{-1}=a_2^{-1}+a_4^{-1}\pmod{pH}.
\]
The common sum is \(2\bmod p\), a unit, so products agree modulo \(pH\), equivalently \(t_1t_3=t_2t_4\bmod H/p\) along with equal sums of \(t\) modulo \(H\). Hence the clock sums agree, \(j_1+j_3=j_2+j_4\bmod H\).

For four distinct residues the unordered partition into plus and minus pairs is unique, as two different ones would force twice a difference of distinct residues to vanish modulo odd \(H\). The chronological geometric cyclic order cannot alternate these two signs: after rooting plus at zero and the other plus at \(d\), an alternating geometric order gives \(0<b<d<e<H\), contradicting \(b+e-d=0\bmod H\). The two spin-alternating cyclic orderings therefore each have two cyclic descents. In a cyclic ordering with \(d_c\) descents, cutting a descent removes one strict rise from the consecutive turn constraints, cutting an ascent removes none. The number of chronological \(q\)-turn lifts across all four cuts is
\(d_c\binom{q+4-d_c}{4}+(4-d_c)\binom{q+3-d_c}{4}\).
For \(d_c=2\) it is \(q^2(q^2-1)/6\), whereas its static word occurs once for each of the four cuts. Cyclic trace invariance therefore converts the entire signed chronological four-distinct subtotal to \(D_0=q^2(q^2-1)/24\) times its signed static subtotal.

For repeated residues, static paired mass is \(H+4\binom H2\), each trace being one. The chronological paired mass is \(H\binom q4+\binom H2 q^2(q-1)(q-2)/6\): from two repeated residues subtract the forbidden orders ABAB and BABA, counted by \(\binom{q+2}4,\binom{q+1}4\), from \(\binom q2^2\). For a three-distinct repeated closure the repeated date must be on the same parity; the other two labels are \(t\pm b\), where \(b^2=0\bmod H/p\). Since \(H\) is a square, the nonzero \(b\)'s are precisely the \(\sqrt H-1\) nonzero multiples of \(\sqrt H\). So the number of ordered static exceptions is at most \(2H(\sqrt H-1)\) (choice of parity, repeated label and first free difference); at most \(q^4\) chronological lifts occur per tuple. Other repeated unequal pairings fail the linear closure. Since the entire static fourth trace is exactly \(H^2\), the static distinct subtotal differs from \(-H^2+H\) by at most \(2H(\sqrt H-1)\).

Inserting the scalar expansion \(e^{i\beta X_j}=\cos\beta+i\sin\beta\,X_j\), the degree-four contributions from zero marked dates and from the quadratic sum are \(J(3J-2)/24\) and \((3J-4)H\binom q2/6\). Combining these with the two paired contributions and \(D_0(-H^2+H)\) simplifies their center to
\[
 B_0=\frac{q^2H((q^2+2)H-2)}{24},\qquad
 |[\beta^4]Z-B_0|\le 2H(\sqrt H-1)(q^4+D_0).
\]
This uses the actual chronological signed fourth order, not the fourth coefficient of the exponential of the coherent sum. At \(H=1\) its defect is zero, consistently with the single spin rotation.

## 4. A uniform complex remainder near zero angle

Put \(L=1+\log H\), \(R=(64\sqrt H\,L)^{-1}\). For \(|\beta|\le R\) set \(t=\tan(\beta/2)\), so \(|t|\le|\beta|\). Work in the separate bare eigenbases, where \(X\) is spin-off-diagonal with every entry in either off-diagonal block of modulus \(H^{-1/2}\). Near bare phase \(\theta_i\) put \(z=e^{i(\theta_i+\delta)}\), where \(e^{i\theta_i}\) is the corresponding bare eigenvalue. The Cayley identity obtained by multiplying \(zI-V\) on the left by \(I-itX\), on the right by \((zI+B)^{-1}\), is \(i(D(\delta)-tX)\) with diagonal entries \(\tan((\theta_i-\theta_r+\delta)/2)\). On \(|\delta|\le1/(2H)\) there are no poles: \(H\) is odd, and the nearest opposite bare angle is at distance at least \(\pi/H\).

Delete both central spin indices and denote the remaining diagonal by \(D_{\mathrm{out}}\). In one spin its reciprocal absolute sum is \(Q_{\mathrm{out}}\le4HL\): the nonzero circular difference \(n\) has sine absolute value \(\ge|n|/H\) by the chord bound (and the complex sine modulus identity), and cosine absolute value \(\le2\). The empty \(H=1\) exterior has sum zero. The weighted exterior matrix \(|D_{\rm out}|^{-1/2}X_{\rm out}|D_{\rm out}|^{-1/2}\) has norm at most \(Q_{\rm out}/\sqrt H\) by applying the Frobenius bound to an off-diagonal spin block. The diagonal phase of \(D_{\rm out}\) is unitary, so its weighted resolvent has norm at most \(16/15\). The two weighted central-to-exterior columns have disjoint spin supports and each squared norm \(Q_{\rm out}/H\). The central Schur complement differs from \(\tan(\delta/2)I_2-tX_{ii}\) by norm at most \((16/15)|t|^2Q_{\rm out}/H\le|\beta|/(15\sqrt H)\). Also \(\|X_{ii}\|=H^{-1/2}\). On \(|\delta|=4|\beta|/\sqrt H\), \(|\tan(\delta/2)|\ge|\delta|/3\), strictly dominating both corrections. The elementary tangent bounds used here follow from the sine and cosine series on \(|w|\le1/4\). By homotopy and the argument principle each of the \(H\) disjoint angle disks contains exactly two eigenangles, counting multiplicity. No global root labels are needed.

Their angle displacements satisfy \(\sum\delta=0\) exactly: \(\det V=\det B\) and the continuously summed local logarithms on the separated clusters give zero at \(\beta=0\). Since each bare eigenvalue raised to \(J\) is one, summing \(e^{iJ\delta}-1-iJ\delta\) gives
\[
 |Z(\beta)-1|\le8q^2H|\beta|^2 \exp(4q\sqrt H|\beta|).
\]
Cauchy's estimate at radius \(R\) now bounds each even coefficient of \(Z-1\), and summing the tail gives for \(|\beta|<R\)
\[
 \left|Z-1-\sum_{a=1}^{d}[\beta^{2a}]Z\,\beta^{2a}\right|
 \le 8q^2H|\beta|^2 e^{q/(16L)}
   \frac{(|\beta|/R)^{2d}}{1-(|\beta|/R)^2},\qquad d=1,2 .
\]
This is a full analytic remainder, not a perturbation series with an uncontrolled tail.

## 5. Exact literal finite disk calculation

For the squared raw coefficient numerator \(g\in\{40400,10100\}\) put \(\beta^2=N^2 g/(4000^2\,10^{160})\), \(x^2=H\beta^2\), \(L_-=1+3(n-2), L_+=1+4(n-2)\). Since \(3<\log41<4\), \(L_-\le L\le L_+\). Write \(r_2=4096L_+^2 x^2\), \(y=q/(16L_-)\), and let \(E=1/(1-y)\) for \(y<1\), \(E=3^{\lceil y\rceil}\) otherwise. Then \(e^{q/(16L)}\le E\) and \((|\beta|/R)^2\le r_2\). With \(Q_0=q^2H/2\), every eligible component lies in the exact disk centered at \(1-Q_0\beta^2+B_0\beta^4\) of radius
\[
 \mathcal R=2H(\sqrt H-1)(q^4+D_0)\beta^4
              +8q^2 x^2 E\,\frac{r_2^2}{1-r_2}.
\]
The rational replay checks \(r_2<1\), \(0<Q_0\beta^2<1/2\), and \(|B_0|\beta^4+\mathcal R<Q_0\beta^2/30000\) in all 512 choices \(2\le n\le32\) even, \(k=1,\ldots,16\), \(g\) as above. Within each absolute coefficient group four components contribute, each with normalized physical state weight \(10H/N=10/p^2\). At \(n=32,k=13\) subtracting the combined trace from its \(80/p^2\) bare mass yields the exact disk of center and radius
\[
 \frac{40}{p^2}\sum_{g}\big(Q_0\beta_g^2-B_0\beta_g^4\big),
 \qquad \frac{40}{p^2}\sum_g\mathcal R_g .
\]
The center is approximately \(4.263541937610658607834\cdot10^{-8}\), the radius approximately \(3.203927838057107650063\cdot10^{-13}\), and the certified radius is strictly below \(3.2040\cdot10^{-13}\). The real deficit is in \([4.2635,4.2637]\cdot10^{-8}\). These are rational bounds evaluated at the unchanged fixed \(\tau\). They do not extend by extrapolation to \(n=34\), where these estimates do not certify the trace. In particular no shrinking-angle assumption is made along the entire fixed-\(\tau\) infinite tower.

## 6. A separate exact swap threshold

For odd \(k\) and even \(n\ge4\), \(Z(\beta)\) is divisible by \((\cos\beta)^{p^2}\) as a finite polynomial in \(\cos\beta,\sin\beta\), so all derivatives of orders below \(p^2=1681\) vanish at each swap angle \(\beta_0\equiv\pi/2\bmod\pi\). Indeed for a spin path let \(s_j=\pm1\) be the input spin. The two relative return Weyl coordinates are primitive after division by \(p\) (their labels before division are \(((\Lambda-1)u,(\Lambda^{-1}-1)v)\)). Thus normalized trace closure needs \(S(\Lambda^{\pm1})=0\bmod H\), \(S(z)=\sum_{j<J}s_j z^j\): the common terms cancel by the geometric-sum valuation. At a stay \(s_{j+1}=s_j\), otherwise \(s_{j+1}=-s_j\). With \(s_J=s_0\) and \(z^J=1\bmod H\),
\[
 2\sum_{\rm stay}s_j z^j=(1+z^{-1})S(z)\pmod H.
\]
Adding the two stay sums and using \(\Lambda^j+\Lambda^{-j}\equiv2\bmod p^2\) forces the signed stay count divisible by \(p^2\). It is odd since \(J\) is odd and a closed spin path has evenly many swaps, so its absolute value is at least \(p^2\). Each surviving word has at least that many stay factors \(\cos\beta\). The derivative bound \(|Z^{(r)}|\le J^r\) at real angles follows from the multinomial Leibniz rule and unit-norm derivatives of each factor; thus \(|Z(\beta_0+\delta)|\le \min(1,(J|\delta|)^{p^2}/(p^2)!)\).

The threshold is sharp for individual word support. Take \(p^2-2\) principal-unit labels 1, plus the two inverse roots of \(Y^2-(2-p^2)Y+1\), which exist because \(p^2-4\) is a square unit at \(p=41\). Both sums, of labels and inverses, vanish. The logarithms of the two nontrivial labels in the order-\(H/p\) orbit of \(\Lambda\bmod H\) are nonzero and of opposite parity, summing to \(H/p\). Place the \(p^2-2\) stays labeled 1 at consecutive multiples of \(H/p\) from zero; put the other pair, in increasing offset order, in the final occupied turn if its first offset is odd and in the next turn if it is even. Every circular gap is odd. The resulting closed itinerary stays always in the same spin, satisfies both Weyl closures and gives a nonzero individual fiber trace. The signed aggregate at this order is not asserted nonzero. This microscopic-angle statement does not assert that the literal angle returns to a swap window.

## Verified receipts

Each Python replay below was run normally and with \(-OO\), both exit zero with identical stdout. These are arithmetic and finite sewing checks, not numerical evidence for an asymptotic full trace.

| Replay | Exact checks | Source SHA-256 | stdout SHA-256 |
| --- | --- | --- | --- |
| [Zak cells](../../computations/verification/replay_native_41_flat_full_residue_zak.py) | 4440 Zak/fiber identities, 888 echo closures | a9e2aab579d3da6137a8815150b214d39f7118aa3cf3742d2295351772bdc426 | d9c34198e9000afbdb9b898095811fb8237375abe36f9f7c04f005e042c3d01f |
| [Hadamard overlap](../../computations/verification/replay_native_41_flat_full_residue_hadamard.py) | 160 exact squared overlaps in finite-field fixtures on the native cells | d5670edbc8a22bf9d9630294e4ff732bc0162a3be8c46345dd39327b27a707ae | f1b998f92cea846aacdac28902fd99feec41c26d00891c48934f50fcea375ae6 |
| [Signed quartic](../../computations/verification/replay_native_41_full_residue_spin_quartic.py) | 120 chronology, 11576 distinct closures, 99 normalization guards | 80bebd9627c94e538226027366aaf78df26cc244c629e500a4be54597fe779b0 | 80ea1d28c687d1d0f27d8bf35feaff91eb2ba9add436342e7381985da767ea09 |
| [Literal disks](../../computations/verification/replay_native_41_full_residue_literal_n32.py) | 512 rational disks and the strict aggregate guard | 701e59c83ae9e6ffee2d668d0130b64589c9d156f3bcc1a08bd889ac8b17e24f | 798b3791d967cac6cb0e815222a2b0e6e71507fc653bdde97eaa0a322f1c9b17 |
| [Swap order](../../computations/verification/replay_native_41_full_residue_near_swap_order.py) | ten exact principal-log lifts and support-sharp word tests | 6488f91929932e1ea118e818b693ec5e4400d21006e8e2e9326901d4f8ee2507 | b25d7b4ff24933762833da02566ee4fb4bafe0b033f03d6f47b6954fe31ca2d1 |
