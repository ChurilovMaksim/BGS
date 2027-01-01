#!/usr/bin/env python3
"""Read-only Git object verification for the exact recovery ledger."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from pathlib import Path, PurePosixPath
import hashlib,json,subprocess

def require(t,s):
    if not t: raise ValueError(s)

def main():
    here=Path(__file__).resolve().parent
    j=json.loads((here/'recovery.json').read_text()); raw=j['raw_commit'];base=j['base_commit'];prefix=j['data_prefix']
    def git(*args):return subprocess.check_output(['git',*args],cwd=here)
    def tree(rev):return git('rev-parse',rev+'^{tree}').decode().strip()
    require(tree(base)==j['base_tree'] and tree(raw)==j['raw_tree'],'changed tree')
    require('parent '+j['raw_parent'] in git('cat-file','-p',raw).decode().splitlines(),'raw parent')
    root=git('rev-parse','--show-toplevel').decode().strip()
    table={}
    for row in subprocess.check_output(['git','-C',root,'ls-tree','-rz',raw,'--',prefix]).split(b'\0'):
        if row:
            h,p=row.split(b'\t');table[p.decode()]=h.split()[-1].decode()
    require(len(table)==j['raw_file_count'],'unexpected raw path count')
    data=subprocess.run(['git','cat-file','--batch'],input=('\n'.join(table.values())+'\n').encode(),stdout=subprocess.PIPE,cwd=here,check=True).stdout
    hashes={}; pos=0; manifests={}; bound=set()
    for p,want in table.items():
        sep=data.index(b'\n',pos);oid,typ,size=data[pos:sep].decode().split();pos=sep+1;n=int(size);b=data[pos:pos+n];pos+=n+1
        require((oid,typ)==(want,'blob') and hashlib.sha1(b'blob '+size.encode()+b'\0'+b).hexdigest()==oid,p)
        hashes[p]=hashlib.sha256(b).hexdigest()
        if p in j['manifests']:manifests[p]=b
    require(pos==len(data),'batch framing')
    for m,b in manifests.items():
        expected=j['manifests'][m]; require(hashes[m]==expected['sha256'] and table[m]==expected['blob'],m)
        lines=[s for s in b.decode().splitlines() if s.strip()]; require(len(lines)==expected['verified_entries'],m)
        for ln in lines:
            h,n=ln.split(None,1);p=str(PurePosixPath(m).parent/n.strip());require(hashes[p]==h,p);bound.add(p)
    require(len(bound)==j['unique_files_bound_by_sha256_manifests'],'unique bound')
    require(set(j['other_non_manifest_files_git_verified'])==table.keys()-bound-manifests.keys(),'unlisted paths')
    for k,item in j['eight_reserved_proofs'].items():
        p=item['raw'];require(hashes[p]==item['sha256'] and table[p]==item['blob'],k)
    rawhash=set(hashes.values()); require(all(o['sha256'] not in rawhash for o in j['artifacts_from_first_six_DAG_groups_unlocated_by_full_sha256']),'missing payload actually present')
    for item in j['all_earlier_governed_proof_blobs_unchanged_on_actual_base']:
        require(git('rev-parse',base+':'+item['source']).strip().decode()==item['blob'],item['id'])
    print(f"PASS {len(table)} Git blobs, {len(manifests)} manifests, {len(bound)} unique SHA-256 entries; eight reserved proofs, no claim registrations")
if __name__=='__main__':main()
