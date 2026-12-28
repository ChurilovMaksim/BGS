if not __debug__:
    raise SystemExit("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import argparse, pathlib, json, os, sys, subprocess, time, math, hashlib, tempfile
from fractions import Fraction as F
P=pathlib.Path(__file__).resolve().parent
def mem():
    return int(next(l for l in open('/proc/meminfo') if l.startswith('MemAvailable')).split()[1])/2**20
def rss(pid):
    try:return int(next(l for l in open(f'/proc/{pid}/status') if l.startswith('VmRSS:')).split()[1])/2**20
    except (FileNotFoundError,StopIteration):return 0.0
def validate(path,i,intervals):
    a=json.load(open(path));assert a['idx']==i and a['interval']==intervals[i]
    sub=a['subcases'];assert [r['a'] for r in sub]==list(range(4)) and all(r['valid'] for r in sub)
    rho=max(F(r['rho']) for r in sub)+F(1,10**7)
    C=sum(F(r['C']) for r in sub)*F(1000001,1000000)
    assert rho<F('0.999820') and C<F('14300000'),(i,float(rho),float(C))
    return float(rho),float(C)
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--mode',choices=['hardened','original'],default='hardened')
    ap.add_argument('--start',type=int,default=0);ap.add_argument('--end',type=int,default=92)
    args=ap.parse_args()
    assert 0<=args.start<=args.end<=92
    intervals=json.load(open(P/'b1_intervals.json'))
    assert len(intervals)==93 and intervals[0][0]==1 and intervals[-1][1]==81.57406988332305 and all(intervals[i][1]==intervals[i+1][0] for i in range(92))
    prefix='hardened' if args.mode=='hardened' else 'fresh'; runner='run_hardened.py' if args.mode=='hardened' else 'run_subset.py'
    root=P/f'full_{args.mode}';root.mkdir(exist_ok=True)
    env=os.environ.copy(); env['OPENBLAS_NUM_THREADS']='1';env['OMP_NUM_THREADS']='1';env['MKL_NUM_THREADS']='1'
    env['PYTHONPATH']=str(P/'deps')+(os.pathsep+env['PYTHONPATH'] if env.get('PYTHONPATH') else '')
    assert not env.get('PYTHONOPTIMIZE')
    lock=root/'active.lock'
    # Single-worker lock; no implicit stale-lock deletion.
    lock.mkdir(exist_ok=False)
    (lock/'pid').write_text(str(os.getpid()))
    try:
        for i in range(args.start,args.end+1):
            if (root/'pause.request').exists():
                print('PAUSE requested before interval',i,'completed outputs preserved',flush=True)
                break
            dest=root/f'{prefix}_{i:03}.json'; log=root/f'{i:03}.log'
            if dest.exists():
                rho,C=validate(dest,i,intervals);print('SKIP verified',i,rho,C,flush=True);continue
            earlier=P/f'{prefix}_{i:03}.json'
            if earlier.exists():
                rho,C=validate(earlier,i,intervals)
                dest.write_bytes(earlier.read_bytes());print('ADOPT previously fresh',i,rho,C,flush=True);continue
            e1=intervals[i][1];R1=min(20,8+round(e1/4))*4*math.sqrt(2);x2=min(50,25+round(e1/2));R=(3+2*math.sqrt(2))*(R1+2*x2)*(1+1e-12)+1
            need=4.5 if R>=1200 else 2.5  # historical runner reserve in GiB
            while mem()<need:
                print('WAIT memory',i,'available GiB',round(mem(),2),'required',need,flush=True);time.sleep(60)
            # Atomic publishing only after independent validation; all failed child logs retained.
            with tempfile.TemporaryDirectory(dir=root,prefix=f'iv{i:03}_') as td:
                work=pathlib.Path(td);(work/'b1_intervals.json').write_bytes((P/'b1_intervals.json').read_bytes())
                t0=time.monotonic();peak=0.0
                print('START',i,intervals[i],'R',round(R,2),'available GiB',round(mem(),2),flush=True)
                with open(log,'a') as out:
                    ch=subprocess.Popen([sys.executable,str(P/runner),str(i)],cwd=work,env=env,stdout=out,stderr=subprocess.STDOUT)
                    try:
                        while ch.poll() is None:
                            peak=max(peak,rss(ch.pid))
                            if mem()<0.7:
                                print('STOP memory reserve',i,'available GiB',mem(),'peak RSS GiB',peak,flush=True)
                                ch.terminate()
                                try: ch.wait(timeout=30)
                                except subprocess.TimeoutExpired: ch.kill();ch.wait()
                                raise RuntimeError('memory safety stop, resume after available RAM improves')
                            time.sleep(2)
                    finally:
                        if ch.poll() is None:ch.terminate();ch.wait()
                    assert ch.returncode==0,(i,ch.returncode)
                output=work/f'{prefix}_{i:03}.json';rho,C=validate(output,i,intervals)
                digest=hashlib.sha256(output.read_bytes()).hexdigest();os.replace(output,dest)
                event=dict(i=i,mode=args.mode,rho_padded=rho,C_padded=C,sha256=digest,secs=time.monotonic()-t0,peak_rss_GiB=peak)
                with open(root/'journal.jsonl','a') as j:j.write(json.dumps(event)+'\n');j.flush();os.fsync(j.fileno())
                print('PASS',json.dumps(event),flush=True)
        complete={int(p.stem.rsplit('_',1)[1]) for p in root.glob(prefix+'_*.json')}
        if complete==set(range(93)):
            r=[validate(root/f'{prefix}_{i:03}.json',i,intervals) for i in range(93)]
            print('FULL 93/93 PASS 372 subcases',max(x[0] for x in r),max(x[1] for x in r),flush=True)
        else: print('PARTIAL',len(complete),'/93',flush=True)
    finally:
        (lock/'pid').unlink();lock.rmdir()
if __name__=='__main__':main()
