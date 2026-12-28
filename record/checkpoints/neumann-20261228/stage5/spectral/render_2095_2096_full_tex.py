#!/usr/bin/env python3
"""One-to-one portable TeX transcriptions of both frozen originals. No summary substitution."""
import re,hashlib
from pathlib import Path
P=Path(__file__).parent
files=[('nyquist_inverse_cost_crowding_and_clock_stability','e33f9a5987847c406382b85c26fedc48864afe543e8a0220aee5709dcc735f13'),('native_polynomial_slope_space_time_poisson','9e15258aa5b347de3886a029e3683f276003ff4d452335e8b6875257135d5b03')]
display={7:r'\frac1N\sum_b n_b\max\left\{1,\frac{(n_b-1)!}{\pi^{n_b-1}}\right\}\le\sqrt H, \tag{1}',15:r'\frac1N\sum_j(1-s_j)_+^2\le\frac{\pi^2 E}{2},\qquad \frac1N\sum_j|s_j-1|\le \sqrt2\,\pi\sqrt E. \tag{2}',19:r'd_j^{-1}-1\ge\frac{\sqrt3/\pi-1/4}{s_j}=:\frac{\alpha}{s_j},\qquad\alpha>0.',23:r'\frac1N\sum_{n_b\ge10}n_b^2\le\frac{4E}{\alpha},\qquad M_2:=\frac1N\sum_b n_b^2\le9+\frac{4E}{\alpha}.\tag{3}',29:r'V_N=N^{-2}\sum_m w(m/N)\left|\sum_j\exp(2\pi i m x_j/N)\right|^2.'}
entries=r'''H=tr(T_p⁻¹)/N :: H=\operatorname{tr}(T_p^{-1})/N
H_opt=(N⁻¹Σ_j d_j⁻¹)² :: H_{\mathrm{opt}}=\bigl(N^{-1}\sum_jd_j^{-1}\bigr)^2
E=√H−1≥0 :: E=\sqrt H-1\ge0
d_j⁻¹≤√H :: d_j^{-1}\le\sqrt H
2π/N :: 2\pi/N
n=1 :: n=1
d_j≤1 :: d_j\le1
n≥2 :: n\ge2
n−1 :: n-1
h(t)=N⁻¹ᐟ²(exp(i(k−(N−1)/2)t))_(k=0,…,N−1) :: h(t)=N^{-1/2}\bigl(\exp(i(k-(N-1)/2)t)\bigr)_{k=0,\ldots,N-1}
≤n−2 :: \le n-2
(n−1) :: (n-1)
sup ||h^(n−1)||₂/(n−1)! :: \sup\|h^{(n-1)}\|_2/(n-1)!
|k−(N−1)/2|≤(N−1)/2 :: |k-(N-1)/2|\le(N-1)/2
((N−1)/2)^(n−1) :: ((N-1)/2)^{n-1}
d_j≤min(1, π^(n−1)/(n−1)!) :: d_j\le\min(1,\pi^{n-1}/(n-1)!)
n→∞ :: n\to\infty
s_j=x_(j+1)−x_j :: s_j=x_{j+1}-x_j
d_j≤(1−|k_N(s_j)|²)^(1/2) :: d_j\le(1-|k_N(s_j)|^2)^{1/2}
k_N(s)=N⁻¹ Σ_(t=0)^(N−1) exp(2πi t s/N) :: k_N(s)=N^{-1}\sum_{t=0}^{N-1}\exp(2\pi its/N)
0<s≤1 :: 0<s\le1
sin(πs)/(πs)≥2(1−s)/π :: \sin(\pi s)/(\pi s)\ge2(1-s)/\pi
sin(πs)≥2 min(s,1−s) :: \sin(\pi s)\ge 2\min(s,1-s)
d_j⁻¹−1≥|k_N|²/2 :: d_j^{-1}-1\ge|k_N|^2/2
Σs_j=N :: \sum s_j=N
1−|k_N(s)|² = N⁻² Σ_(k,l)(1−cos(2π(k−l)s/N)) ≤ (π²/3)s² :: 1-|k_N(s)|^2=N^{-2}\sum_{k,l}(1-\cos(2\pi(k-l)s/N))\le(\pi^2/3)s^2
1−cos t≤t²/2 :: 1-\cos t\le t^2/2
s≤1/4 :: s\le1/4
n≥10 :: n\ge10
n−5 :: n-5
≤1/4 :: \le1/4
≥(n−5)²≥n²/4 :: \ge(n-5)^2\ge n^2/4
E→0 :: E\to0
s_j/N :: s_j/N
w(t)=16(1−4|t−3/2|)_+² :: w(t)=16(1-4|t-3/2|)_+^2
0<E≤1 :: 0<E\le1
V_N≤C_w E^(1/6) :: V_N\le C_w E^{1/6}
Σ_(k∈Z)w(k) :: \sum_{k\in\mathbb Z}w(k)
|g(x)|≤C/(1+x²) :: |g(x)|\le C/(1+x^2)
g(x)=∫w(t)exp(2πitx)dt :: g(x)=\int w(t)\exp(2\pi itx)\,dt
N⁻¹w(m/N) :: N^{-1}w(m/N)
x_(j+N)=x_j+N :: x_{j+N}=x_j+N
V_N=N⁻¹Σ_j Σ_(q∈Z) g(x_(j+q)−x_j) :: V_N=N^{-1}\sum_j\sum_{q\in\mathbb Z} g(x_{j+q}-x_j)
Σ_q g(q)=Σ_k w(k) :: \sum_qg(q)=\sum_kw(k)
R≥2 :: R\ge2
L=20(R+1) :: L=20(R+1)
|q|≤L :: |q|\le L
≤|q| N⁻¹ Σ |s_j−1| :: \le|q|N^{-1}\sum|s_j-1|
q>N :: q>N
O_w(L² √E) :: O_w(L^2\sqrt E)
|q|>L :: |q|>L
O_w(1/L) :: O_w(1/L)
>R :: >R
O_w(M₂/R) :: O_w(M_2/R)
|g|≤C/(1+h²) :: |g|\le C/(1+h^2)
|h|≥R−1 :: |h|\ge R-1
M₂ :: M_2
O(1/R) :: O(1/R)
q>L :: q>L
≤R :: \le R
a+R :: a+R
S_a=Σ_(h=0)^R n_(a+h) ≥q+1>L :: S_a=\sum_{h=0}^R n_{a+h}\ge q+1>L
≤9(R+1) :: \le9(R+1)
S_a≤2Σ_(h=0)^R n_high,(a+h) :: S_a\le2\sum_{h=0}^R n_{\mathrm{high},a+h}
n_high,b=n_b 1_(n_b≥10) :: n_{\mathrm{high},b}=n_b\mathbf1_{\{n_b\ge10\}}
n_a S_a :: n_a S_a
O((R+1)√(M₂ E)) :: O((R+1)\sqrt{M_2E})
R>N :: R>N
|V_N−Σ_k w(k)|≤C_w(R²√E+1/R) :: |V_N-\sum_kw(k)|\le C_w(R^2\sqrt E+1/R)
R=max(2,ceil(E^(−1/6))) :: R=\max(2,\lceil E^{-1/6}\rceil)
E=0 :: E=0
U_N=e^(iNτA_N)M_N :: U_N=e^{iN\tau A_N}M_N
τ=10^(−80) :: \tau=10^{-80}
N→∞ :: N\to\infty
m/N→s :: m/N\to s
(0,∞) :: (0,\infty)
D=N²−1 :: D=N^2-1
σ>0 :: \sigma>0
N^σ :: N^\sigma
u_j(w) :: u_j(w)
Λ_N :: \Lambda_N
Λ :: \Lambda
× M :: \times M
H_N :: \mathcal H_N
exp(−∫(1−e^(−h))dΛ_N) :: \exp(-\int(1-e^{-h})\,d\Lambda_N)
o(1) :: o(1)
w/N :: w/N
dt dx :: dt\,dx
[0,s]× :: [0,s]\times
N²−1 :: N^2-1
T_(v,w)=|⟨E_v,Ad(U_N)E_w⟩|² :: T_{v,w}=|\langle E_v,\operatorname{Ad}(U_N)E_w\rangle|^2
η>0 :: \eta>0
C N^(−η)||f||_(C^s) :: CN^{-\eta}\|f\|_{C^s}
C N^(−η)||a||_(C^s) :: CN^{-\eta}\|a\|_{C^s}
a∘(F×F) :: a\circ(F\times F)
s,η>0 :: s,\eta>0
O_h(N^(−2)(1+|n|)^3) :: O_h(N^{-2}(1+|n|)^3)
|sin x−x|≤C|x|³ :: |\sin x-x|\le C|x|^3
C^s :: C^s
O(N^(−η)||a||_(C^s)) :: O(N^{-\eta}\|a\|_{C^s})
≥cN :: \ge cN
0<σ<min(1/2,η/(2s_0)) :: 0<\sigma<\min(1/2,\eta/(2s_0))
m_0≠0 :: m_0\ne0
f(d')=exp(2πi m_0 k·d') :: f(d')=\exp(2\pi i m_0k\cdot d')
|k|≤N^σ :: |k|\le N^\sigma
F=Φ_τ L :: F=\Phi_\tau L
d'=Ld :: d'=Ld
B=(Φ_τ−id)/τ :: B=(\Phi_\tau-\mathrm{id})/\tau
k·d'+τ |k| H_(u,d')(y) :: k\cdot d'+\tau|k|H_{u,d'}(y)
u=k/|k| :: u=k/|k|
d'≠0 :: d'\ne0
(1,0),(0,1),(1,1) :: (1,0),(0,1),(1,1)
|u·J h|≥1/8 :: |u\cdot Jh|\ge1/8
u·B :: u\cdot B
|g_h|≥1/400 :: |g_h|\ge1/400
≤10^6τ :: \le 10^6\tau
exp(2πi h·d')−1 :: \exp(2\pi i h\cdot d')-1
|k|→∞ :: |k|\to\infty
u→u_* :: u\to u_*
Ld→d_*'≠0 :: Ld\to d_*'\ne0
C² :: C^2
H_* :: H_*
ε>0 :: \epsilon>0
|∇H_*|≤δ :: |\nabla H_*|\le\delta
|∇H_*|≥2δ :: |\nabla H_*|\ge2\delta
<ε :: <\epsilon
|∇H|≥δ/2 :: |\nabla H|\ge\delta/2
∇H/|∇H|² :: \nabla H/|\nabla H|^2
O_(δ,ε)(1/(|m_0|τ|k|)) :: O_{\delta,\epsilon}(1/(|m_0|\tau|k|))
ε↓0 :: \epsilon\downarrow0
|k| :: |k|
sqrt(N) :: \sqrt N
w_0+t(k_2,−k_1) :: w_0+t(k_2,-k_1)
N/gcd(N,k_i) :: N/\gcd(N,k_i)
≥sqrt(N) :: \ge\sqrt N
O(1/N) :: O(1/N)
O(ε+N^(−1/2)) :: O(\epsilon+N^{-1/2})
dist(d_new,0)≥Lip(F^(−1))^(−1)dist(d,0) :: \operatorname{dist}(d_{\mathrm{new}},0)\ge\operatorname{Lip}(F^{-1})^{-1}\operatorname{dist}(d,0)
O(log N) :: O(\log N)
ε→0 :: \epsilon\to0
h≥1 :: h\ge1
b² :: b^2
θ<1 :: \theta<1
N−1 :: N-1
h<b_N=floor(sqrt N) :: h<b_N=\lfloor\sqrt N\rfloor
h≤H :: h\le H
O_b(b_N/N+θ^H/(1−θ)) :: O_b(b_N/N+\theta^H/(1-\theta))
H→∞ :: H\to\infty
C log N :: C\log N
O((m/b_N+1)D θ^(C log N))+o(1) :: O((m/b_N+1)D\theta^{C\log N})+o(1)
O_b((m/b_N+1)log(N)/N)=o(1) :: O_b((m/b_N+1)\log(N)/N)=o(1)
∫(1−e^(−h))dΛ_N :: \int(1-e^{-h})\,d\Lambda_N
O_b(b_N/N) :: O_b(b_N/N)
|det(k,l)|≤N^(2σ) :: |\det(k,l)|\le N^{2\sigma}
O_b(N^(2σ−1))=o(1) :: O_b(N^{2\sigma-1})=o(1)
p≠0 :: p\ne0
det(k,p) :: \det(k,p)
|det(k,p)|<N :: |\det(k,p)|< N
|p| :: |p|
min|k|→∞ :: \min|k|\to\infty
≤1 :: \le1
ε :: \epsilon
τ :: \tau
Sine₂ :: \mathrm{Sine}_2'''
T=dict(x.split(' :: ',1) for x in entries.splitlines())
# Correct function applications after sum-index macros; bounded TeX control-word names require a separator.
for k,v in list(T.items()):T[k]=v.replace(r'\sum_qg',r'\sum_q g').replace(r'\sum_kw',r'\sum_k w')
def fragment(line):
 store=[]
 def put(s):
  store.append(s);return '\x01'+str(len(store)-1)+'\x02'
 line=re.sub(r'[a-z_]+\.md',lambda m:put(r'\texttt{'+m[0].replace('_',r'\_\allowbreak{}')+'}'),line)
 line=re.sub(r'\b[0-9a-f]{64}\b',lambda m:put(r'\texttt{'+r'\allowbreak{}'.join(m[0][j:j+8] for j in range(0,64,8))+'}'),line)
 exp=re.compile('|'.join(re.escape(x) for x in sorted(T,key=len,reverse=True)))
 line=exp.sub(lambda m:put('$'+T[m[0]]+'$'),line)
 line=re.sub(r'(?<![A-Za-z])([A-Za-z])_([A-Za-z0-9]+)',lambda m:put('$'+m[1]+'_{'+m[2]+'}$'),line)
 line=re.sub(r'\*\*(.*?)\*\*',lambda m:put(r'\textbf{'+m[1]+'}'),line)
 line=re.sub(r'\*([^*]+)\*',lambda m:put(r'\emph{'+m[1]+'}'),line)
 line=line.replace('§',r'\S{}').replace('–','--').replace('—','---').replace('’',"'").replace('−',r'\ensuremath{-}').replace('≤',r'\ensuremath{\le}').replace('≥',r'\ensuremath{\ge}')
 remaining=re.findall(r'[\u0080-\uffff\^_]',line); 
 if remaining: raise ValueError((remaining,line))
 for i in reversed(range(len(store))):line=line.replace('\x01'+str(i)+'\x02',store[i])
 return line
for i,(stem,sha) in enumerate(files):
 raw=(P/(stem+'.md')).read_bytes()
 if hashlib.sha256(raw).hexdigest()!=sha:raise ValueError('raw input hash mismatch')
 z=['% Full one-to-one rendering of '+stem+'.md, source SHA256 '+sha,r'\begingroup',r'\setlength{\emergencystretch}{3em}'];inside=False
 for no,line in enumerate(raw.decode().splitlines(),1):
  if i==0 and no in display:z+=['\\[',display[no],'\\]'];continue
  if line==r'\[':inside=True
  if inside:
   z.append(line);inside=line!=r'\]';continue
  if line.startswith('#'):
   n=len(line)-len(line.lstrip('#')); head=['','subsection*','subsubsection*'][n]
   z.append('\\'+head+'{'+fragment(line[n:].strip())+'}');continue
  txt=fragment(line)
  if (i,no) in {(0,13),(0,33),(1,3)}: txt=r'{\raggedright '+txt+r'\par}'
  z.append(txt)
 z.append(r'\par\endgroup');out=P/(stem+'_full.tex');out.write_text('\n'.join(z)+'\n');print(out.name,hashlib.sha256(out.read_bytes()).hexdigest())
