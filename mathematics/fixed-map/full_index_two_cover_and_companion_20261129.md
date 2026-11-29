# Full spectrum of the index-two integral Weyl cover

The [integral transfer theorem](integral_intertwiner_sector_transfer_20261129.md) gives one sector for \(K=\left(\begin{smallmatrix}0&2\\1&0\end{smallmatrix}\right)\). The complementary sector can also be identified, including its relative scalar. For an odd base dimension, the full dimension-\(2N\) spectrum of the transformed kick \(g_K(q,p)=g(2p,q)\) at coupling \(-\tau/2\) consists of the reflected source spectrum for \(g\) and the antipodally shifted reflected source spectrum for \(g_\pi(q,p)=g(q,p+1/2)\), both with the same common scalar. For even base dimension, the second sector instead has an affine Weyl twist. These statements apply for every real \(\tau\) and real absolutely Fourier-summable \(g\). [Main sector theorem](https://github.com/ChurilovMaksim/BGS/blob/f30db8dd51086b4466ca6e9311146fdc3152e19b/mathematics/fixed-map/integral_intertwiner_sector_transfer_20261129.md)

## Exact block calculation, with the relative scalar

Let \(M=M_{2N}\) and \(W=W_{2N}\) have the exact ordinary midpoint covariance of the maintained cat \(S\), and put \(e(z)=e^{2\pi iz}\). The involution \(W(0,N)\) multiplies position samples by \((-1)^j\). Kick labels are \(K(l,k)=(2k,l)\), which preserve both parity spaces. Also \(S(0,N)=(4N,3N)\) and \(W(4N,3N)=W(0,N)\) by the even lift sign, so \(M\) preserves them. The two spaces have dimension \(N\).

Identify the \(\epsilon\)-parity space with \(\mathbb C^N\) by \(J_\epsilon f(2x+\epsilon)=f(x)\), with \(\epsilon=0,1\), and write \(M_\epsilon=J_\epsilon^* M J_\epsilon\). Direct substitution into the midpoint Weyl matrix gives
\[
 J_\epsilon^* W(2k,l)J_\epsilon=e(\epsilon l/(2N))W_N(k,l).
\]
In particular \(M_0\) implements the covariance of the swapped label map \(v\mapsto(k,l)\). With \(F_N\) the Fourier matrix \(N^{-1/2}e(-jk/N)\), one has \(W_N(k,l)=F_N^*\overline{W_N(-l,-k)}F_N\). Thus \(M_0=\rho F_N^*\overline{M_N}F_N\) for one scalar \(\rho\), by Weyl irreducibility.

The intersector equality \(M W(1,0)=W(3,2) M\) determines the relative scale. Indeed \(J_1^*W(1,0)J_0=W_N(1,0)\) and \(J_1^*W(3,2)J_0=e(1/(2N))W_N(2,2)\). The covariance of \(M_0\) sends \(W_N(-1,0)\) to \(W_N(-3,-4)\). Multiplying the two Weyl labels with their phase gives
\[
 M_1=e(-1/(2N))W_N(-1,-2)M_0 .
\]
It follows that, after Fourier conjugation of each block, the two blocks of the full \(U_{2N}(-\tau/2;g_K)\) are precisely
\[
 \rho\,\overline{U_N(\tau;g)},\qquad
 \rho e(-1/(2N))\,
 \overline{\exp\!\left(i\tau N A_N(g(q,p+1/(2N)))\right)W_N(2,1) M_N}.
\]
Complex conjugation conjugates Fourier coefficients after the change \(v\mapsto-v\); reality of the translated symbol supplies the equality. The full eigenvalue multiset is the union, with both blocks using the same \(\rho\).

For odd \(N\), put \(b=(N-1)/2\) and \(x=(0,b)\). Then \((I-S)x=(2-2N,1-N)\), whose ordinary lift has the same Weyl operator as \((2,1)\). The Weyl cocycle gives \(W_N(x)M_N W_N(x)^*=e(2b^2/N)W_N(2,1)M_N\). Conjugating by \(W_N(x)^*\) inside the reflected second block translates the kick in \(p\) by \(b/N\), adding to \(1/(2N)\) to give \(1/2\). The remaining relative scalar is \(e((4b^2-1)/(2N))=-1\). Therefore
\[
 \operatorname{Spec}U_{2N}(-\tau/2;g_K)
 =\rho\left(\overline{\operatorname{Spec}U_N(\tau;g)}\ \uplus\
          -\overline{\operatorname{Spec}U_N(\tau;g_\pi)}\right)
 \quad (N\ {\rm odd}).
\]
Equivalently the full \(j\)-th trace is \(\rho^j\bigl(\overline{\operatorname{Tr}U_N(\tau;g)^j}+(-1)^j\overline{\operatorname{Tr}U_N(\tau;g_\pi)^j}\bigr)\). In particular a symbol invariant under the half-translation gives exact antipodal pairing and zero odd traces in the full cover at every odd base size. For the actual literal symbol the second term uses the translated symbol. Independent dense periodic chirp checks across \(2\le N\le36\) confirmed the all-parity relative factor and the odd simplification to entrywise error below \(2.2\cdot10^{-14}\).

For even \(N\), the Weyl translation needed to absorb the affine twist would require \((I-S)x\equiv(2,1)\bmod N\), which is impossible since \(S\equiv I\bmod2\). This gives an exact obstruction to replacing the companion by a source block through a Weyl translation. It does not rule out unrelated unitary equivalences in exceptional cases.

## Bare trace table in the even companion

For \(N=2^s n\), \(n\) odd and \(s\ge1\), set \(M'=W_N(2,1)M_N\). In its \(j\)-th power the translation label is \((I-S^j)(0,-1/2)\); this follows from \((2,1)=(I-S)(0,-1/2)\) and a telescoping sum. The label is integral at all times. For a fixed residue \(w=(a,b)\) with \((S^j-I)w=Nz\), the ordinary lift sign acquires an extra factor \((-1)^{z_1}\). In fact the conjugation phase due to that translation is \(e(\omega((0,-1/2),(S^j-I)w)/N)=(-1)^{z_1}\). Thus the sign in the Weyl adjoint trace is \((-1)^{a z_2+(b+1)z_1}\).

For odd \(j\), put \(q=\gcd(n,u_j)\). The trace square is \(4q^2\) for \(s=1\) and zero for \(s\ge2\). For even \(j\), write \(v=\nu_2(j)\) and \(q=\gcd(n,v_j)\); here \(v_j\) is the coefficient of \(\sqrt2\) in \((1+\sqrt2)^j\). The trace square is \(q^2\) times
\[
 \begin{cases}
 2^{2s},&s\le v,\\
 2^{2s-1},&s=v+2,\\
 0,&s=v+1\text{ or }s\ge v+3 .
 \end{cases}
\]
To derive the signs, for odd \(j\) use \(S^j-I=2u_jP^j\) and the fixed parametrization \(w=(N/\gcd(N,2u_j))(a,b)\). Then the extra factor is \((-1)^a\), canceling the original alternating sign exactly at \(s=1\). For even \(j\), use \(S^j-I=2v_jP^jK\) and fixed representatives \((Na/\gcd(N,2v_j),Nb/\gcd(N,4v_j))\). The extra sign is \((-1)^b\) precisely for \(s\ge v+2\), since \(z_1\equiv(4v_j/\gcd(N,4v_j))b\bmod2\). This cancels the bare alternating sign at \(s=v+2\) and creates one at \(s\ge v+3\). Direct signed enumeration verified 3,072 \((N,j)\) cases for even \(N\le96\), \(j\le64\).

A scalar power is detected by trace modulus \(N\). The companion projective period is \(\operatorname{ord}_n S\) when \(s=1\), and \(\operatorname{lcm}(2^s,\operatorname{ord}_n S)\) when \(s\ge2\). The criterion at \(s=1\) follows from both parity rows and the odd/even Pell identities for \(S^j-I\). In particular the two sectors of the larger transformed model at \(2N=4u_r\), \(r\) odd, have different bare projective periods \(2r\) and \(r\). [Ordinary bare signed comparison](even_pell_return_void_certificate_20261129.md)


## Full-spectrum finite result for this transformed kick

Take the literal \(g\), \(\tau=10^{-80}\), odd base \(N=u_{205}\), and the **full**
cover \(L=2N\) with \(g_K(q,p)=g(2p,q)\) and coupling \(-\tau/2\).
The unit unfolded window has void probability **greater than \(0.62\)**.
Finite Haar CUE has void probability at most \(e^{-1}\), and the sharper
[uniform finite benchmark](even_pell_r205_grouped_return_20261129.md) is
less than \(0.182\). This is not the result for the *untransformed* kick at
the same numerical size, nor a fixed-coupling asymptotic result.

For the two source kicks \(g,g_\pi\), take their \(r=205\) returns \(V_j\),
with the common bare scalar removed. Apply the balanced signed commutator
tree in the [earlier grouped proof](even_pell_r205_grouped_return_20261129.md),
now for \(205\) steps and the **odd** midpoint reduction:
\[
 W_N(a+Nx,b+Ny)=(-1)^{ay+bx+Nxy}W_N(a,b).
\]
The source half-turn changes each Fourier coefficient by \((-1)^l\).
With the same \(Q=10^{10}\) sine approximation and centering of lags modulo
\(205\), the exact integer replay gives for **each** of the two symbols
\[
 \|B\|_2^2=1353653540/4000^2 < (46/5)^2.
\]
The sum of the three upward integer commutator norms is
\(2321931656303425189\) at scale \(Q\cdot4000^2\), hence less than
\(14.513\). The discarded lags cost less than \(1\), since
\(\binom{205}{2}\,2000(583/100)^{92}/N<1\), and the sign-preserving Taylor
rounding costs less than \(0.001\). Thus the sum of full commutator norms
is below \(16\). With \(t=N\tau<1473/100000\),
\[
 \|V_j-I\|_2\le |t|\|B\|_2+\tfrac12t^2\cdot16 < 0.1373.
\]
The [exact replay](../../computations/verification/odd_r205_full_cover_replay.cjs)
runs once with no argument and once with \(\texttt{half-turn}\), and
checks each norm independently. The [Lean arithmetic](../../formalization/Bgs/IndexTwoCompanionArithmetic.lean)
checks the outer rational step, not the operator estimate.

After removing one common scalar from the full \(2r\)-return, its two
blocks are the reflections of \(V_0^2,V_1^2\); the relative minus sign
is raised to an even power. Therefore the return's normalized
Hilbert–Schmidt distance to identity is less than \(2(0.1373)\).
Equivalently the average of \(1-\cos(2\pi h_j)\) over the folded
phases is less than \((2(0.1373))^2/2\).

Take folded radius \(a=3/25\). Phases at folded distance at least \(a\)
form a fraction at most \((2(0.1373))^2/[2(1-\cos(6\pi/25))]\).
The other phases lie in \(410\) equally spaced arcs of total relative
length \(2a\). A unit unfolded window meets their union with probability
at most \(2a+410/L\), and meets a bad phase with probability at most
the bad fraction. The cosine inequality
\(1-\cos(6\pi/25)>0.27\) follows from
\(x^2/2-x^4/24\) and \(157/50<\pi<22/7\); the polynomial is increasing
through this interval. Since \(410/L<10^{-4}\), the void probability
is greater than
\[
 1-\frac6{25}-10^{-4}-\frac{(2(0.1373))^2}{2(0.27)}>0.62.
\]

## The literal transformed cover loses antipodal pairing at every odd base size except seven

Fix the literal symbol and any nonzero algebraic real \(\tau\). For odd \(N\ge3\), the full transformed spectrum at \(L=2N,\ g_K,\ -\tau/2\) is antipodally paired exactly at \(N=7\). Indeed its first trace is the common phase times the conjugate of
\[
 D_N(\tau)=\operatorname{Tr}U_N(\tau;g)-\operatorname{Tr}U_N(\tau;g_\pi).
\]
At \(\tau=0\), \(D_N=0\). Differentiate the finite product at zero. For any ordinary Weyl insert at odd size, completing the square in the pinned modular bare kernel gives
\[
 \operatorname{Tr}(W_N(l,k)M_N)
 =(-1)^{lk}e_N(k^2/2-l^2/4)\operatorname{Tr}M_N,
\]
where the fractions in \(e_N(x)=e(x/N)\) are modular. In detail, with \(y=j+l/2\) in that quadratic sum the exponent is \(-y^2/2-l^2/4+ky\); translating \(y\) by \(k\) gives the displayed factor. The bare trace has modulus one because \(S-I\) is invertible modulo odd \(N\). A common phase on the bare cat has no effect on the test.

In the derivative only the two rows \(l=\pm1\) appear, each with twice its original coefficient. Their ordinary coefficients are \((-1)^k(-3-4il)R_k/4000\) with \(R_0=4,\ R_{\pm1}=2,\ R_{\pm6}=R_{\pm8}=-1,\ R_{\pm7}=-2\). The two midpoint signs cancel and imaginary amplitudes cancel between the two rows. Setting \(x=e_N(2^{-1})\), a primitive root of odd order \(N\), yields
\[
 \frac{D_N'(0)}{iN\operatorname{Tr}M_N\,e_N(-4^{-1})}
   =-\frac{12}{4000}\bigl(4+4x-2x^{36}-4x^{49}-2x^{64}\bigr).
\]
If the polynomial in brackets vanishes at a primitive root, it vanishes at \(e(1/N)\) by cyclotomic conjugacy. Write that root as \(x=e^{i\theta}\). The equation becomes \(1+x=x^{49}(1+x\cos(14\theta))\). Squaring moduli gives \((1-c)(1+c+2\cos\theta)=0\), \(c=\cos(14\theta)\). For odd \(N\ge5\), \(\cos\theta>0\), so only \(c=1\) is possible. Thus \(N\) divides 14 and \(N=7\). At \(N=3\) the polynomial reduces to \(2-2x\ne0\). Consequently \(D_N'(0)\ne0\) at every odd \(N\ge3\) except seven.

Each finite matrix \(A_N\) and \(M_N\) has algebraic entries. Expanding the two self-adjoint kick generators into their spectral projections therefore expresses \(D_N(\tau)\) as a finite sum of exponential terms with algebraic coefficients and algebraic frequencies. Its nonzero derivative makes the sum nontrivial. The Lindemann–Weierstrass theorem applied to the distinct algebraic exponents at any nonzero algebraic \(\tau\) proves \(D_N(\tau)\ne0\). An antipodal spectrum would have zero first trace, so it is excluded. At \(N=7\), the hopping symbol vanishes on every midpoint used by \(l=\pm1\), since \((j\pm1/2)/7+1/2\) is an integer multiple of \(1/7\). Hence \(A_N(g_\pi)=A_N(g)\) and the full pairing is exact for every coupling.

There is a quantitative large-\(N\) version. Translation of \(p\) by \(1/2\) swaps the two protected stationary points above each of \(q=0\) and \(1/2\) in the pinned one-step trace theorem. Their bare actions and kick values in that theorem remain assigned to their locations. Both values in the \(q=1/2\) pair carry the same phase \(3/4\), so their combined term is unchanged. The \(q=0\) terms have bare actions \(0,1/2\), so their odd-\(N\) difference changes sign. The same proof therefore gives \(|D_N(\tau)|\to 2|a_{00}-a_{01}|>0\) for a fixed nonzero \(|\tau|\le10^{-12}\). By the triangle inequality for the first trace, the liminf of \(L\) times the mean chordal matching distance from any antipodal spectrum is at least this constant. This is a fixed-time comparison for the transformed symbol. [Literal symbols and bare matrix](https://github.com/ChurilovMaksim/BGS/blob/f30db8dd51086b4466ca6e9311146fdc3152e19b/mathematics/fixed-map/fixed_map_path_model.md) [Stationary-action table](https://github.com/ChurilovMaksim/BGS/blob/f30db8dd51086b4466ca6e9311146fdc3152e19b/mathematics/fixed-map/finite_grid_one_step_trace.md#4-discrete-stationary-phase-with-all-aliases) [Lindemann–Weierstrass proof](https://arxiv.org/abs/2306.14352)

