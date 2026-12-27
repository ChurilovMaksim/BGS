#!/usr/bin/env python3
"""Portable, sequential, pinned-source TRACE223 replay and TRACE225 validation."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import argparse,os,sys,json,hashlib,shutil,subprocess,time,sysconfig,re
from pathlib import Path
HERE=Path(__file__).resolve().parent
CLASSES=['1:3','2:1','0:1','1:2','1:5','0:3','1:0','0:2']
TOP={2:{1:4,2:0,0:6},-2:{1:0,2:4,0:2}}
SOURCES={
 'certG_build_sector.py':'computations/verification/lineJ/code/certG_build_sector.py',
 'gstates_sector.py':'computations/verification/lineJ/code/gstates_sector.py',
 'rig_dom3b.py':'computations/verification/lineJ/code/rig_dom3b.py',
 'rig_disc.py':'computations/verification/lineJ/code/rig_disc.py',
 'gstates.py':'computations/verification/lineI/dom_v3/gstates.py',
 'law.py':'computations/verification/lineI/dom_v3/law.py'}
def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        while b:=f.read(1<<20):h.update(b)
    return h.hexdigest()
def read(p):return json.loads(p.read_text())
def expected():
    ans={}
    for typ in ('E','V'):
        for a in (-2,2):
            for s in (0,2,4,6):
                fam=f'{typ}_{a}_s{s}'
                for b in range(8):
                    modes=('dom','disc') if typ=='V' and TOP[a].get(b)==s else ('rest',)
                    for mode in modes:ans[f'{fam}_b{b}_{mode}']=(fam,b,mode,typ,a,s)
    return ans
def mem():
    for l in Path('/proc/meminfo').read_text().splitlines():
        if l.startswith('MemAvailable:'):return int(l.split()[1])
    raise RuntimeError('Linux MemAvailable unavailable')
def rss(pid):
    try:
        for l in Path(f'/proc/{pid}/status').read_text().splitlines():
            if l.startswith('VmRSS:'):return int(l.split()[1])
    except FileNotFoundError:pass
    return 0
def verify_pins(repo):
    pin_data=read(HERE/'pinned_inputs.json');pins=pin_data['files']
    rows=[]
    for l in (repo/pin_data['table_path']).read_text().splitlines():
        m=re.match(r'\| (\d+) \|(?: yes)?\s*\| ([\d.]+) \| (\d+) \| ([\d.]+) \| (\d+) \|',l)
        if m:rows.append(list(m.groups()))
    if len(rows)!=28 or hashlib.sha256(json.dumps(rows,separators=(',',':')).encode()).hexdigest()!=pin_data['table_rows_sha256']:raise RuntimeError('pinned TRACE225 table changed')
    for rel,digest in pins.items():
        p=repo/rel
        if not p.is_file() or sha(p)!=digest:raise RuntimeError(f'pinned input mismatch: {rel}')
    J=repo/'computations/verification/lineJ'
    keys={p.stem for p in (J/'logs/cert').glob('*.json') if p.stem.rsplit('_',1)[-1] in ('rest','dom','disc')}
    if keys!=set(expected()):raise RuntimeError('unexpected archived certificate census')
    return pins
def checked_builder(repo,fam):
    J=repo/'computations/verification/lineJ'
    d=read(J/'data/cert'/f'{fam}.json')
    typ,a,s=fam.split('_');a=int(a);s=int(s[1:])
    dims={'E':(4,'0.8',40,960),'V':(5,'1.2',60,1980)}[typ]
    if (d['typ'],d['a'],d['m'],d['K0'],d['rho'],d['K'],d['K2'],d['D'],d['beta'],d['Nmax'],d['Rmax'],d['prec'],d['NS'])!=(typ,a,9 if a==2 else 15,dims[0],dims[1],dims[2],dims[2],dims[3],'2.5',150,40,128,3):
        raise RuntimeError('unexpected original physical parameters '+fam)
    if d['classes']!={str(i):v for i,v in enumerate(CLASSES)} or d['provenance']['sector']!=s or d['states']!=[0]:
        raise RuntimeError('invalid original sector class/order '+fam)
    return d
def same_parameters(actual,orig):
    fields=('classes','typ','m','a','K0','rho','K','K2','beta','prec','Nmax','Rmax','D','NS','states','params')
    if any(actual[k]!=orig[k] for k in fields):raise RuntimeError('fresh metadata model mismatch')
    if actual['provenance']['sector']!=orig['provenance']['sector']:raise RuntimeError('fresh sector mismatch')
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--repo',required=True,type=Path);ap.add_argument('--work',required=True,type=Path)
    ap.add_argument('--threads',type=int,default=2);ap.add_argument('--min-available-mib',type=float,default=3072)
    ap.add_argument('--max-child-rss-mib',type=float,default=1331);ap.add_argument('--timeout',type=float,default=0,help='per-child timeout in seconds; 0 disables')
    ap.add_argument('--resume',action='store_true');ap.add_argument('--plan-only',action='store_true');ap.add_argument('--verify-only',action='store_true')
    args=ap.parse_args();repo=args.repo.resolve();work=args.work.resolve()
    if work==repo or repo in work.parents:raise RuntimeError('work must be outside pinned source repository')
    if args.threads<1 or args.min_available_mib<=0 or args.max_child_rss_mib<=0 or args.timeout<0:raise RuntimeError('invalid resource guard')
    if args.plan_only and args.verify_only:raise RuntimeError('inconsistent flags')
    pins=verify_pins(repo);tasks=expected()
    J=repo/'computations/verification/lineJ'
    groups={}
    for key,(fam,b,mode,typ,a,s) in tasks.items():groups.setdefault(fam,[]).append((key,b,mode,typ))
    for fam in groups:checked_builder(repo,fam)
    if args.plan_only:
        for fam,ts in sorted(groups.items()):
            d=checked_builder(repo,fam);print('builder',fam,'BGS_SECTOR',d['provenance']['sector'],d['provenance']['argv'])
            for key,b,mode,typ in ts:
                print('certificate',key,('rest_dyadic',b,'1.247' if typ=='V' else '.45',64 if typ=='V' else 32) if mode=='rest' else read(J/'logs/cert'/f'{key}.json')['provenance']['argv'])
        print('pinned plan',len(groups),'families',len(tasks),'certificates');return
    if args.verify_only:
        if not work.is_dir():raise RuntimeError('verify-only requires existing work')
    else:
        if work.exists() and any(work.iterdir()) and not args.resume:raise RuntimeError('nonempty work requires --resume')
        work.mkdir(parents=True,exist_ok=True)
        for sub in ('source','raw','cert','logs'): (work/sub).mkdir(exist_ok=True)
        for n,rel in SOURCES.items():
            dst=work/'source'/n
            if dst.exists() and sha(dst)!=pins[rel]:raise RuntimeError('work source mismatch '+n)
            if not dst.exists():shutil.copyfile(repo/rel,dst)
    env=os.environ.copy()
    for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS','BGS_BLAS_THREADS'):env[key]=str(args.threads)
    env['PYTHONDONTWRITEBYTECODE']='1'
    # Preserve user's installed dependencies, remove Python optimization environment.
    env.pop('PYTHONOPTIMIZE',None)
    log_root=work/'logs';log_root.mkdir(exist_ok=True)
    def run(av,log,ex=None):
        if (work/'PAUSE').exists():raise RuntimeError('PAUSE requested')
        if mem()<args.min_available_mib*1024:raise RuntimeError('available memory below guard')
        ee=env.copy();ee.update(ex or {})
        start=time.monotonic();peak=0;low=mem()
        with log.open('w') as f:
            proc=subprocess.Popen([sys.executable,*map(str,av)],cwd=work/'source',stdout=f,stderr=subprocess.STDOUT,env=ee)
            while proc.poll() is None:
                peak=max(peak,rss(proc.pid));low=min(low,mem())
                if rss(proc.pid)>args.max_child_rss_mib*1024 or mem()<args.min_available_mib*1024 or (work/'PAUSE').exists() or (args.timeout and time.monotonic()-start>args.timeout):
                    proc.terminate()
                    try:proc.wait(5)
                    except subprocess.TimeoutExpired:proc.kill();proc.wait()
                    raise RuntimeError(f'guard stopped {log.name}: RSSpeak {peak}KiB, available min {low}KiB')
                time.sleep(.5)
        print(f'{log.name}: exit={proc.returncode} peak={peak}KiB min_available={low}KiB secs={time.monotonic()-start:.1f}',flush=True)
        if proc.returncode!=0:raise RuntimeError('failed '+str(log))
        return dict(log=log.name,peak_rss_KiB=peak,min_available_KiB=low,seconds=time.monotonic()-start)
    if not args.verify_only:
        records=[]
        # Preload audited exact local support modules, so original hard-coded
        # historical sys.path inserts cannot shadow law/gstates imports.
        loader=work/'source'/'load_builder.py'
        loader.write_text("if not __debug__: raise RuntimeError('optimized forbidden')\nimport sys,runpy,importlib.util\nfrom pathlib import Path\nhere=Path(__file__).resolve().parent\nfor mod in ('law','gstates'):\n spec=importlib.util.spec_from_file_location(mod,here/(mod+'.py')); m=importlib.util.module_from_spec(spec);sys.modules[mod]=m;spec.loader.exec_module(m)\nsys.argv=[str(here/'certG_build_sector.py'),*sys.argv[1:]]\nrunpy.run_path(sys.argv[0],run_name='__main__')\n")
        for fam,ts in sorted(groups.items()): # E first; one child/run
            orig=checked_builder(repo,fam);pre=work/'raw'/fam
            existing=(pre.with_suffix('.json').exists() and all(Path(str(pre)+f'_b{b}_{kind}.npy').exists() for b in range(8) for kind in ('mid','rad')))
            if not existing:
                av=list(orig['provenance']['argv'][1:]);av[-3]=str(pre)
                records.append(run([loader,*av],log_root/f'{fam}_build.log',{'BGS_SECTOR':str(orig['provenance']['sector'])}))
            fresh=read(pre.with_suffix('.json'));same_parameters(fresh,orig)
            if fresh['provenance']['code_sha256']!=pins[SOURCES['certG_build_sector.py']] or fresh['provenance']['gstates_sector_sha256']!=pins[SOURCES['gstates_sector.py']]:raise RuntimeError('builder source hash mismatch')
            for key,b,mode,typ in ts:
                out=work/'cert'/f'{key}.json'
                # Resume only if source hash proves current raw input and strict output.
                if out.exists():
                    d=read(out);best=d if mode=='rest' else d['best'];prov=d['provenance']
                    if best['certified'] and all(sha(Path(str(pre)+suff))==prov[field] for suff,field in ((f'_b{b}_mid.npy','mid_sha256'),(f'_b{b}_rad.npy','rad_sha256'),('.json','build_json_sha256'))):continue
                    out.unlink()
                if mode=='rest':
                    av=[HERE/'rest_dyadic.py',pre,b,'1.247' if typ=='V' else '.45',64 if typ=='V' else 32,out]
                else:
                    d=read(J/'logs/cert'/f'{key}.json')
                    av=list(d['provenance']['argv']);av[0]=work/'source'/('rig_dom3b.py' if mode=='dom' else 'rig_disc.py');av[1]=pre;av[-1]=out
                    if mode=='disc':av[-3]='1e-7'
                records.append(run(av,log_root/f'{key}.log'))
                dd=read(out);best=dd if mode=='rest' else dd['best']
                if not best['certified']:raise RuntimeError('non-strict cert '+key)
            # Preserve raw files to permit independent source hash validation. Abort low disk.
            if shutil.disk_usage(work).free<2*1024**3:raise RuntimeError('disk budget below 2GiB')
        (work/'resource_log.json').write_text(json.dumps(records,indent=2))
    # Scalar/receipt validation and exact downstream table. No matrix products.
    subprocess.run([sys.executable,str(HERE/'validate223.py'),'--repo',str(repo),'--work',str(work)],check=True,env=env)
    subprocess.run([sys.executable,str(HERE/'assemble225.py'),'--repo',str(repo),'--work',str(work)],check=True,env=env)
    print('COMPLETE: 122 rest, 6 count, 6 disc, all 56 TRACE225 thresholds.')
if __name__=='__main__':main()
