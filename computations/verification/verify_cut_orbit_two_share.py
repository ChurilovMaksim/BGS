"""Finite controls for random-cut amplification and the disjoint-share test.

Python/Numpy with a fixed seed. Small matrix laws only; not an asymptotic
test of native 41^n holonomy, first-design rates or BGS universality.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if not __debug__:
    raise RuntimeError("verification requires assertions enabled")
import itertools
import json
import math
import numpy as np


def main():
    rng = np.random.default_rng(41310401)

    def comm(a, b):
        return a @ b - b @ a

    def hs2(a):
        return float(np.vdot(a, a).real / a.shape[0])

    def unit(n):
        q, r = np.linalg.qr(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)))
        return q * (np.diag(r) / abs(np.diag(r)))[None, :]

    def proj(n, rank):
        q = unit(n)[:, :rank]
        return q @ q.conj().T

    def ortho(n, rank):
        return np.diag([1.] * rank + [0.] * (n - rank)).astype(complex)

    def lift(x, side, n):
        out = np.eye(1)
        for k in range(3):
            out = np.kron(out, x if k == side else np.eye(n))
        return out

    exact_counts = []
    for n in range(1, 16):
        z = sum(all(a.count(x) != 1 for x in set(a))
                for a in itertools.product(range(n), repeat=4))
        assert z == 3*n*n - 2*n
        exact_counts.append(z)
    total = maxerr = bias = absolute = mean_bound_ratio = 0.
    for d in [2, 3, 5, 7]:
        for rank in [1, max(1, d//2)]:
            raws = [proj(d, rank) for h in range(3)]
            probs = rng.uniform(.3, 1, size=3)
            probs /= sum(probs)
            av = sum(v*p for v,p in zip(probs,raws))
            k, l = unit(d), unit(d)
            bags = [k.conj().T @ (v-av) @ k for v in raws]
            tins = [l.conj().T @ (v-av) @ l for v in raws]
            cross = [[comm(a,b) for b in tins] for a in bags]
            diag = sum(probs[h]*hs2(cross[h][h]) for h in range(3))
            bias2 = hs2(sum(probs[h]*cross[h][h] for h in range(3)))
            off = sum(probs[h]*probs[z]*hs2(cross[h][z]) for h,z
                      in itertools.product(range(3),repeat=2))
            rev = sum(probs[h]*probs[z]*np.vdot(cross[h][z],cross[z][h]).real/d
                      for h,z in itertools.product(range(3),repeat=2))
            bias = max(bias, bias2)
            for n in range(1, 6):
                exact = diag*n+n*(n-1)*(bias2+off+rev)
                direct=0
                means=0
                for ix in itertools.product(range(3),repeat=n):
                    w=math.prod(probs[i] for i in ix)
                    direct += w*hs2(comm(sum(bags[i] for i in ix),sum(tins[i] for i in ix)))
                    means += w*hs2(sum(raws[i] for i in ix))
                    total += 1
                pred=n*rank/d+n*(n-1)*hs2(av)
                maxerr=max(maxerr,abs(direct-exact),abs(means-pred))
                absolute=max(absolute,direct)
                bound=3*n*n*max(diag,off)
                if bound>1e-14:
                    mean_bound_ratio=max(mean_bound_ratio,direct/bound)
                assert abs(direct-exact)<2e-11 and abs(means-pred)<2e-10
                assert direct <= bound+1e-10
    assert bias > 1e-4
    roundings=0; lip_ratio=0.; minq=1
    for d in [5,7,11,17,29,41]:
        for rank in range(1,d//2+1):
            p=rank/d; n=int(d//(2*rank))
            for _ in range(6):
                s=sum(proj(d,rank) for i in range(n))
                a,v=np.linalg.eigh(s)
                assert n*p>=.25 and n*p<=.5+1e-14 and hs2(s)<=16
                t=.09; w=.012
                cut=((a>=t).astype(float))
                f=np.clip((a-(t-w))/(2*w),0.,1.)
                q=(v*cut)@v.conj().T; sm=(v*f)@v.conj().T
                u=unit(d); su=u@s@u.conj().T
                fu=u@sm@u.conj().T
                v1=hs2(comm(sm,fu))
                v2=hs2(comm(s,su))/(2*w)**4
                if v2>1e-15:
                    lip_ratio=max(lip_ratio,v1/v2)
                assert v1<=v2+1e-8
                assert np.mean(cut)>=1/1024 and np.mean(cut)<=.5+1e-12
                minq=min(minq,np.mean(cut));roundings+=1
    checks=0; worst=0.; root_ratio=0.
    for d in [2,3,4,5]:
        ident=np.eye(d**3)
        for k in range(45):
            # Half nearly-copy tests, half generic states, nonprojective decoders.
            state=rng.normal(size=d**3)+1j*rng.normal(size=d**3)
            state/=np.linalg.norm(state)
            r=max(1,d//2)
            P=ortho(d,r)
            if k%2:
                copy=sum(np.eye(d**3)[:,i*(d*d+d+1)] for i in range(d))/np.sqrt(d)
                state=.99*copy+.01*state
                state/=np.linalg.norm(state)
                E=.97*P+.02*np.eye(d); F=.95*P+.04*np.eye(d)
            else:
                E=.87*proj(d,r)+.06*np.eye(d); F=.74*proj(d,r)+.19*np.eye(d)
            pa=lift(P,0,d); eb=lift(E,1,d); fc=lift(F,2,d)
            v=lambda x: float(np.vdot(state,x@state).real)
            err1=v(pa+eb-2*pa@eb); err2=v(pa+fc-2*pa@fc)
            g,b,c=unit(d),unit(d),unit(d)
            prod=np.kron(np.kron(g,b),c)
            eps=np.linalg.norm(prod@state-state)
            pg=g@P@g.conj().T
            lhs=np.linalg.norm(lift(comm(P,pg),0,d)@state)
            rhs=2*(math.sqrt(max(0,err1))+math.sqrt(max(0,err2))+eps)
            assert lhs <= rhs+2e-12
            M=state.reshape(d,-1); Mg=(prod@state).reshape(d,-1)
            def root(M):
                q,v=np.linalg.eigh(M@M.conj().T)
                return (v*np.sqrt(np.maximum(0,q)))@v.conj().T
            rd=np.linalg.norm(root(Mg)-root(M)); limit=np.sqrt(2)*eps
            assert rd<=limit+1e-12
            root_ratio=max(root_ratio,rd/limit); worst=max(worst,lhs/rhs); checks+=1
    # Countermodels to two tempting strengthenings.
    counter=0
    for d in [3,5,7,11]:
        P=ortho(d,d//2); A=proj(d,1)
        shift=np.roll(np.eye(d),1,axis=0); phase=np.diag(np.exp(2j*np.pi*np.arange(d)/d))
        images=[]
        for i,j in itertools.product(range(d),repeat=2):
            h=np.linalg.matrix_power(phase,i)@np.linalg.matrix_power(shift,j)
            images.append(h@A@h.conj().T)
            assert hs2(comm(P,h@P@h.conj().T))<1e-20
            if d<=5:
                # The equal-index four-leg GHZ vector is invariant for all
                # clock-shifts with two physical and two conjugate factors.
                ghz=sum(np.eye(d**4)[:,t*(d**3+d**2+d+1)] for t in range(d))/np.sqrt(d)
                out=np.einsum('ir,js,kt,lu,rstu->ijkl',h,h.conj(),h,h.conj(),
                              ghz.reshape((d,)*4),optimize=True)
                assert np.linalg.norm(out.reshape(-1)-ghz)<1e-12
            counter+=1
        assert np.linalg.norm(sum(images)/(d*d)-np.eye(d)/d)<1e-12
    for den in [3,33,333,3333]:
        p=1/den
        joint=(p+p**3)/2
        e=2*p*(1-p)  # two disagreements for half-independent triple law
        assert joint>=p/2 and abs(e-2*(p-p*p))<1e-14
    return dict(seed=41310401, singleton_counts=exact_counts, exact_draw_words=int(total),
                exact_second_moment_max_abs_error=maxerr, surviving_diagonal_bias=bias,
                largest_centered_moment=absolute, centered_upper_ratio=mean_bound_ratio,
                balanced_threshold_fixtures=roundings, smallest_balanced_weight=float(minq),
                divided_difference_ratio=lip_ratio, decoder_and_flatness_checks=checks,
                decoder_upper_ratio=worst, sqrt_marginal_ratio=root_ratio,
                clock_shift_countermodel_labels=counter, partial_copy_mixture_tests=4,
                scope="Finite matrix identities and limiting-inference countermodels only.")


if __name__ == "__main__":
    print(json.dumps(main(),indent=2,sort_keys=True))
