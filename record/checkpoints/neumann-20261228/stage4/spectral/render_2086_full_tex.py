#!/usr/bin/env python3
"""Frozen one-to-one paragraph renderer for both critical-clock mathematical sources."""
from pathlib import Path
import hashlib,re
P=Path(__file__).parent
files=[('critical_clock_nonisolation_and_secular_energy','d1838a1ca58e2693904211c88b4616874aa6cb37a0843bb4b425b028a07fe841'),
       ('critical_clock_operational_excess_and_exact_local_readout','17fb7a3146eaa4622ac414f239bad68a966a1a2eaec93d8c9a850022edf7355e')]
displays=[{13:r'q(z_j)=1,\qquad \sum_{\ell}\frac{|h_\ell|^2}{a_\ell}\le B.',
21:r'\left\|1-\sum_{\substack{y\in Y\\0<|y|<R}}c_y e^{2\pi iys}\right\|_{L^2(\nu)},\qquad \sum_y|c_y|\le L.',
25:r'1\le\sqrt B\, [\text{approximation error}]+\left(\sum_y |c_y|\right)\max_{\substack{0<|y|<R\\ y\text{ an observed label}}}|q(z_y)|,',
35:r'H_p=\frac{1}{N^2}\sum_j\frac{1}{p_jd_j^2},\qquad \inf_{\substack{p_j>0\\ \sum_jp_j=1}}H_p=\left[\frac1N\sum_j\frac1{d_j}\right]^2.\tag{A}',
41:r'H_{\mathrm{rec}}=\frac{2Z}{N}\int |F^\prime(t)|^2\,\frac{dt}{2\pi}=\frac{2Z}{N}\sum_{k=0}^N(k-N/2)^2 |c_k|^2.\tag{B}',
42:None,
48:r'H_{\mathrm{rec}}\ge NZ\left[1+(1-2/N)^2|\operatorname{Tr}U|^2\right]\ge 1+(1-2/N)^2|\operatorname{Tr}U|^2.\tag{C}',
56:r'\mathbb E_{\mathrm{CUE}(N)}\!\left[Z f(z_1,\ldots,z_N)\right]=\mathbb E\!\left[f(y_1,\ldots,y_{N-1},u)\right].\tag{D}',
60:r'\mathbb E_{\mathrm{CUE}(N)}H_{\mathrm{rec}}=(N^2+2)/3.\tag{E}'},
{11:r'C_{N,j,R}[a,b]=\left\langle (I-P_{N,R})v_N(y_a),\,(I-P_{N,R})v_N(y_b)\right\rangle.',
15:r'\operatorname{rank} C_\infty=(q-k)_+.\tag{1}'}]
entries=r'''z_j=exp(2πi x_j/N) :: z_j=\exp(2\pi i x_j/N)
X_N−u :: X_N-u
x∈X :: x\in X
s↦exp(2πi y s) :: s\mapsto \exp(2\pi iys)
sin(πx)/(πx) :: \sin(\pi x)/(\pi x)
k_l :: k_\ell
a_l>0 :: a_\ell>0
b_N∈R :: b_N\in\mathbb R
ν_N=Σ_l a_l δ_(k_l/N−b_N) :: \nu_N=\sum_\ell a_\ell \delta_{k_\ell/N-b_N}
M_N/N→1 :: M_N/N\longrightarrow1
u_j=(√a_l z_j^{k_l})_l :: u_j=(\sqrt{a_\ell}\,z_j^{k_\ell})_\ell
d_j=dist(u_j,span{u_k:k≠j}) :: d_j=\operatorname{dist}(u_j,\operatorname{span}\{u_k:k\ne j\})
c>0 :: c>0
d_j≥c :: d_j\ge c
B≥1 :: B\ge1
0<ε<1 :: 0<\epsilon<1
R>0 :: R>0
γ>0 :: \gamma>0
(1−ε)N :: (1-\epsilon)N
q(z)=Σ_l h_l z^{k_l} :: q(z)=\sum_\ell h_\ell z^{k_\ell}
|q(z_i)|≥γ :: |q(z_i)|\ge\gamma
M_N Σ |h_l|² :: M_N\sum_\ell |h_\ell|^2
P_N⁰ :: P_N^0
P⁰ :: P^0
E Σ_(x in X_N−u) ρ(x) H((X_N−u)−x) = N⁻¹ Σ_j H(X_N−x_j) :: \mathbb E\sum_{x\in X_N-u}\rho(x)H((X_N-u)-x)=N^{-1}\sum_j H(X_N-x_j)
||H||∞ :: \|H\|_\infty
Σρ(x) :: \sum_x\rho(x)
∫ρ=1 :: \int\rho=1
L≥1 :: L\ge1
L²(ν) :: L^2(\nu)
>1−ε/2 :: >1-\epsilon/2
1/(4√B) :: 1/(4\sqrt B)
1/(2√B) :: 1/(2\sqrt B)
|s| :: |s|
N>2R :: N>2R
≤√B :: \le\sqrt B
γ=1/(2L) :: \gamma=1/(2L)
d_j=1 :: d_j=1
0,…,N−1 :: 0,\ldots,N-1
v(z)=(1,z,…,z^(N−1))ᵀ :: v(z)=(1,z,\ldots,z^{N-1})^{\mathsf T}
T_p=Σ_j p_j v(z_j)v(z_j)* :: T_p=\sum_jp_jv(z_j)v(z_j)^*
H_p=tr(T_p⁻¹)/N :: H_p=\operatorname{tr}(T_p^{-1})/N
tr(T_p)=N :: \operatorname{tr}(T_p)=N
P(z)=∏(z−z_j) :: P(z)=\prod_j(z-z_j)
L_j=P/[(z−z_j)P′(z_j)] :: L_j=P/[(z-z_j)P'(z_j)]
(N−1) :: (N-1)
u_j=v(z_j)/√N :: u_j=v(z_j)/\sqrt N
d_j=1/(√N ||L_j||₂) :: d_j=1/(\sqrt N\,\|L_j\|_2)
√p_j v(z_j) :: \sqrt{p_j}\,v(z_j)
o(N) :: o(N)
√N||L_j||₂ :: \sqrt N\,\|L_j\|_2
avg d_j⁻¹≥K·fraction(d_j<1/K) :: \operatorname{avg}_j d_j^{-1}\ge K\,\operatorname{fraction}_j(d_j<1/K)
d_j⁻¹ :: d_j^{-1}
p_j=|P′(z_j)|⁻²/Z :: p_j=|P'(z_j)|^{-2}/Z
Z=Σ |P′(z_j)|⁻² :: Z=\sum_j |P'(z_j)|^{-2}
F(t)=phase·exp(−iNt/2)P(exp(it)) :: F(t)=\operatorname{phase}\cdot\exp(-iNt/2)P(\exp(it))
∏_j 2 sin((t−t_j)/2) :: \prod_j2\sin((t-t_j)/2)
dt/(2π) :: dt/(2\pi)
H_rec = (Z/N) Σ_j∫ |P(z)/(z−z_j)|² dt/(2π) :: H_{\mathrm{rec}}=(Z/N)\sum_j\int |P(z)/(z-z_j)|^2\,dt/(2\pi)
Σ |P(z)/(z−z_j)|²=F′²−F F″ :: \sum_j |P(z)/(z-z_j)|^2=(F')^2-F F''
(log|F|)″=−Σ[4 sin²((t−t_j)/2)]⁻¹ :: (\log|F|)''=-\sum_j[4\sin^2((t-t_j)/2)]^{-1}
2∫F′² :: 2\int (F')^2
F,F′ :: F,F'
H_rec→∞ :: H_{\mathrm{rec}}\longrightarrow\infty
Σ z_j^(N−1)/P′(z_j)=1 :: \sum_j z_j^{N-1}/P'(z_j)=1
NZ≥1 :: NZ\ge1
N≥3 :: N\ge3
0,N,1,N−1 :: 0,N,1,N-1
N=2 :: N=2
1,1,|Tr U|,|Tr U| :: 1,1,|\operatorname{Tr}U|,|\operatorname{Tr}U|
N=41ⁿ :: N=41^n
τ=10⁻⁸⁰ :: \tau=10^{-80}
v=πτ/125 :: v=\pi\tau/125
liminf |Tr U_N|≥B−|A|≥1+6100v :: \liminf |\operatorname{Tr}U_N|\ge B-|A|\ge1+6100v
b(x)=(4+x)^(−1/2) :: b(x)=(4+x)^{-1/2}
B=b(−48612v)+b(−49788v) :: B=b(-48612v)+b(-49788v)
A=b(39212v)−b(39188v) :: A=b(39212v)-b(39188v)
B−|A|≥1+[(48612+49788)10/161−24·10/159]v>1+6100v :: B-|A|\ge 1+[(48612+49788)10/161-24\cdot10/159]v>1+6100v
1+(1+6100v)² :: 1+(1+6100v)^2
H_rec :: H_{\mathrm{rec}}
O(1/N) :: O(1/N)
|Δ|²/N! :: |\Delta|^2/N!
CUE(N−1) :: \mathrm{CUE}(N-1)
CUE(N) :: \mathrm{CUE}(N)
Σ_i |P′(z_i)|⁻² :: \sum_i |P'(z_i)|^{-2}
|Δ|² :: |\Delta|^2
N−1 :: N-1
E Z=1 :: \mathbb E Z=1
E|c_k|²=1 :: \mathbb E|c_k|^2=1
(z−u) :: (z-u)
N≥2 :: N\ge2
E H_rec^s :: \mathbb E H_{\mathrm{rec}}^{s}
0≤s<3/2 :: 0\le s<3/2
s≥3/2 :: s\ge3/2
s≤1 :: s\le1
1<s<3/2 :: 1<s<3/2
Z^s≤N^(s−1)Σ |P′|^(−2s) :: Z^s\le N^{s-1}\sum_j|P'(z_j)|^{-2s}
|u−y_i|^(−2(s−1)) :: |u-y_i|^{-2(s-1)}
2(s−1)<1 :: 2(s-1)<1
N−2 :: N-2
H_rec=1 :: H_{\mathrm{rec}}=1
V_N=0 :: V_N=0
Z ≫_N ε_N⁻² :: Z\gg_N\epsilon_N^{-2}
ε_N>0 :: \epsilon_N>0
ε_N :: \epsilon_N
0,…,M_N−1 :: 0,\ldots,M_N-1
v_N(x)=(exp(2πi l x/N)/√M_N)_(0≤l<M_N) :: v_N(x)=(\exp(2\pi i\ell x/N)/\sqrt{M_N})_{0\le\ell<M_N}
e_x(s)=exp(2πi x s) :: e_x(s)=\exp(2\pi i xs)
H=L²([0,1],ds) :: H=L^2([0,1],ds)
M_N Σ|h_l|² :: M_N\sum_\ell |h_\ell|^2
k+1 :: k+1
[0,1] :: [0,1]
[−π,π] :: [-\pi,\pi]
q≥1 :: q\ge1
T={root and next q−1 labels} :: T=\{\text{root and next }q-1\text{ labels}\}
y₁=0,y₂,…,y_q :: y_1=0,y_2,\ldots,y_q
(−R,R) :: (-R,R)
P_(N,R) :: P_{N,R}
N→∞ :: N\to\infty
R→∞ :: R\to\infty
C∞ :: C_\infty
q≤k :: q\le k
q>k :: q>k
q−k :: q-k
C_R→C∞ :: C_R\to C_\infty
≤1 :: \le1
R_N=o(N) :: R_N=o(N)
2R_N<N :: 2R_N<N
k≥1 :: k\ge1
1−ε :: 1-\epsilon
k−1 :: k-1
S₀ :: S_0
a∈S₀ :: a\in S_0
<1/(2√B) :: <1/(2\sqrt B)
<1/(2L) :: <1/(2L)
q=k+1 :: q=k+1
C∞[1,1] :: C_\infty[1,1]
P⁰(C∞[1,1]>2c)>1−ε/2 :: P^0(C_\infty[1,1]>2c)>1-\epsilon/2
C_(N,j,R_N)[1,1]>c :: C_{N,j,R_N}[1,1]>c
≤1/c :: \le1/c
(−R_N,R_N) :: (-R_N,R_N)
(q−1)_+ :: (q-1)_+
k=0 :: k=0
k=1 :: k=1
Sine_β :: \mathrm{Sine}_\beta
Sineβ :: \mathrm{Sine}_\beta
k=floor(sqrt(2/β)) :: k=\lfloor\sqrt{2/\beta}\rfloor
1+floor(sqrt(2/β)) :: 1+\lfloor\sqrt{2/\beta}\rfloor
Sine₂ :: \mathrm{Sine}_2
√N :: \sqrt N
ℓ² :: \ell^2
ℓ¹ :: \ell^1
L² :: L^2
ν_N :: \nu_N
ν :: \nu
ρ :: \rho
γ :: \gamma
ε :: \epsilon
β :: \beta
√B :: \sqrt B
[0,N) :: [0,N)
R,L :: R,L'''
T=dict(line.split(' :: ',1) for line in entries.splitlines())
# Keep typography of all paragraphs, without silently eliding formulas or scope.
literal={'critical_clock_nonisolation_and_secular_energy.md':r'\texttt{critical\_clock\_nonisolation\_and\_secular\_energy.md}',
         'https://arxiv.org/pdf/1912.13454v1':r'\url{https://arxiv.org/pdf/1912.13454v1}',
         'https://arxiv.org/pdf/2611.12602v1':r'\url{https://arxiv.org/pdf/2611.12602v1}'}
def inlines(s):
    stash=[]
    def hold(t):
        stash.append(t);return '\x01'+str(len(stash)-1)+'\x02'
    atoms={**{k:'$'+v+'$' for k,v in T.items()},**literal}
    atom_re=re.compile('|'.join(re.escape(v) for v in sorted(atoms,key=len,reverse=True)))
    s=atom_re.sub(lambda m:hold(atoms[m.group()]),s)
    # Ordinary remaining named subscript tokens, purely typographic.
    s=re.sub(r'(?<![A-Za-z])([A-Za-z])_([A-Za-z0-9]+)',lambda m:hold('$'+m[1]+'_{'+m[2]+'}$'),s)
    s=s.replace('**','\x03')
    s=re.sub(r'\x03(.*?)\x03',lambda m:hold(r'\textbf{'+m[1]+'}'),s)
    s=re.sub(r'\*([^*]+)\*',lambda m:hold(r'\emph{'+m[1]+'}'),s)
    s=s.replace('–','--').replace('—','---').replace('’',"'").replace('§',r'\S{}').replace('−',r'\ensuremath{-}').replace('≤',r'\ensuremath{\le}').replace('≥',r'\ensuremath{\ge}')
    for i in reversed(range(len(stash))):s=s.replace('\x01'+str(i)+'\x02',stash[i])
    return s.replace('–','--').replace('—','---')
for seq,(name,digest) in enumerate(files):
    p=P/(name+'.md');raw=p.read_bytes();assert hashlib.sha256(raw).hexdigest()==digest
    out=['% Complete, one-to-one mathematical rendering of '+name+'.md','% Original SHA-256: '+digest, r'\begingroup', r'\setlength{\emergencystretch}{2em}']
    for lineno,line in enumerate(raw.decode().splitlines(),1):
        if lineno in displays[seq]:
            eq=displays[seq][lineno]
            if eq:out.extend([r'\[',eq,r'\]'])
            continue
        if not line.strip():out.append('');continue
        if line.startswith('#'):
            title=line.lstrip('#').strip()
            level=len(line)-len(line.lstrip('#'))
            cmd={1:'subsection*',2:'subsubsection*',3:'paragraph'}[level]
            out.append('\\'+cmd+'{'+inlines(title)+'}')
        else:out.append(inlines(line))
    out.append(r'\par\endgroup')
    rendered='\n'.join(out)+'\n'
    assert not re.search(r'[\x00-\x08]',rendered)
    dst=P/(name+'_full.tex');dst.write_text(rendered);print(dst.name,hashlib.sha256(dst.read_bytes()).hexdigest())
