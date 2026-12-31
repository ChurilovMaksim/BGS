"""Bound primary proof versions, corrected comparators and adverse, non-optimizable replays."""
from hashlib import sha256
import importlib.util
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

R=Path(__file__).resolve().parents[3]; E=R/'evidence/research/dirac_native_charge_and_circular_heat_2566_2575_20261231'
P=R/'computations/verification/verify_reviewed_native_charge_2566_2575.py'; H=R/'computations/maintenance/reviewed_native_packet_runner.py';j=lambda p:json.loads(Path(p).read_bytes());h=lambda b:sha256(b).hexdigest()
ids={f'BGS-TRACE-{k}' for k in range(2566,2576)}
primary=('a7cceb79a8ba3ad03fb76f736065a13697a6bce20feec4d68d0ac083a7fb6275','6abe5f998712e5de5a18158d1284f127fcc8cc18573b92a16169a74d89c5e968','35513da35ca782e48af4b6f933270f0ec32b480b2e30c608bf8e65a26de46cdc','3c56848fabaa77bf4ea76d7e093a8a89fdb5477f86825630a0a2b827d7491c77','7f0139110c57c73f37dc48a0754da7ff60a35b601a1f757ba52ff5a0b71424b6','48e5560662afd3871b2bd40f8d9925a131aca7fd640a94bb6cde69092a0238dc','ec3cbfd8a54f68f952f6e1e1cb18b62f92ae32ac2779f275085a7877ec95a21e','14c2b105c265282eca1e93575e6d5182093f43ea97a2c7f91e4f9ab626c09479','bf7af11784092e17ba653aa506eafaedd375194168b084315eb5353b132f64f1','101599506b4739693f669566381084985c98be574b2d7296d31d7d49a32bd06d')
sp=importlib.util.spec_from_file_location('signed_science_packet',H);runner=importlib.util.module_from_spec(sp);sp.loader.exec_module(runner)


class ScientificPacket(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.m=j(E/'MANIFEST.json');cls.cat=j(E/'program_manifest.json');cls.c={x['id']:x for x in j(R/'record/claims.json')['claims']}

    def test_exact_source_proof_and_scope(self):
        self.assertEqual(self.m['base'],'27fda205edcc8d6efc5aed8a5ce6ba066db39cfe');self.assertEqual({q['id'] for q in self.m['source_digests']},ids);self.assertEqual(tuple(z['raw_sha256'] for z in self.m['source_digests']),primary)
        for p,row in self.m['exact_original_utf8_when_normalized'].items():
            b=row['original_utf8'].encode();self.assertEqual(h(b),row['original_sha256']);self.assertEqual(h((R/p).read_bytes()),row['maintained_sha256']);self.assertEqual(b'\n'.join(x.rstrip(b' \t') for x in b.split(b'\n')).rstrip(b'\n')+b'\n',(R/p).read_bytes())
        for cid,bind in self.m['reviewed_closure'].items():
            c=self.c[cid];self.assertEqual(c['state'],'proved');self.assertEqual(c['external_dependencies'],[])
            for k,v in bind.items():self.assertEqual(h((R/k).read_bytes()),v,k)
            for k in c['proof_dependencies']+c['verifiers']+c['formalization']+[c['source']]:self.assertIn(k,bind)
            for k in c['evidence']:self.assertTrue((R/k).is_file(),k)
        self.assertEqual([self.c[k]['state'] for k in ('BGS-TRACE-005','BGS-BGS-001')],['open','open']);self.assertIn('ERR-147',self.c['BGS-TRACE-2572']['boundary']);self.assertIn('ERR-146',self.c['BGS-TRACE-2571']['boundary']);self.assertIn('fixed-weight companion',self.c['BGS-TRACE-2574']['boundary']);self.assertIn('Positive genuine heat',self.c['BGS-TRACE-2575']['boundary'])
        self.assertIn('BGS-TRACE-651',self.c['BGS-TRACE-2568']['dependencies']);self.assertIn('BGS-TRACE-1558',self.c['BGS-TRACE-2568']['dependencies']);self.assertIn('BGS-FLOW-014',self.c['BGS-TRACE-2575']['dependencies']);rr=j(E/'review_bindings.json');self.assertEqual(set(rr),{str(k) for k in range(2566,2576)})
        for n,items in rr.items():
            self.assertTrue(any(primary[int(n)-2566][:8] in (R/x['path']).read_text() for x in items))
        er={r['id']:r for r in j(R/'record/errata.json')['entries']};self.assertIn('ERR-146',er);self.assertTrue((R/er['ERR-147']['authority']).is_file())

    def test_historical_and_current_receipts_are_distinct(self):
        f=E/'receipt_origins.json';self.assertEqual(h(f.read_bytes()),self.m['raw_and_physical_receipt_origins_sha256'])
        ix=j(f);raw=ix['raw_author_receipts'];cur=ix['current_physical_or_independent_receipts'];self.assertEqual(ix['raw_tree'],'5d799aea6fa3030dcb5133b27725a4506b261041');self.assertEqual(set(raw),{str(k) for k in range(2566,2576)})
        self.assertEqual(set(cur),{'2572-physical','2572-portable-physical','2574-physical','cubic-peer-physical','six-mode-new','phase-new'});self.assertEqual({q for q,x in raw.items() if 'comparator' in x['status']},{'2572','2574'})
        for tag,item in [(k+'-author',v) for k,v in raw.items()]+list(cur.items()):
            v=self.cat['programs'][tag];self.assertEqual((v['executed_sha256'],v['role']),(item['script_sha256'],item['status']));self.assertEqual(h((E/item['receipt']).read_bytes()),item['receipt_sha256'])
        for tag in ('2572','2574'):
            self.assertNotEqual(raw[tag]['script_sha256'],cur[tag+'-physical']['script_sha256']);self.assertNotEqual(raw[tag]['receipt'],cur[tag+'-physical']['receipt'])

    def test_complete_source_render_and_bounded_lean(self):
        q=j(E/'canonical_render.json');self.assertEqual(h((R/q['chapter']).read_bytes()),q['chapter_sha256']);self.assertEqual({s['id'] for s in q['sources']},ids);self.assertEqual(len(q['sources']),12);self.assertEqual(sum(r['display_count']+r['inline_count'] for r in q['sources']),1756)
        for s in q['sources']:
            raw=(R/s['path']).read_bytes();self.assertEqual(h(raw),s['source_sha256']);spans=re.findall(r'\\\[.*?\\\]|\\\(.*?\\\)|(?<!\\)\$(?!\$).*?(?<!\\)\$',raw.decode(),flags=re.S);eq=[(v.startswith(r'\['),v[1:-1] if v.startswith('$') else v[2:-2]) for v in spans];self.assertEqual(h(json.dumps(eq,ensure_ascii=False).encode()),s['ordered_math_sha256'])
        ll=j(E/'lean_replays.json')['runs'];self.assertEqual(len(ll),11);self.assertEqual({r['id'] for r in ll},ids)
        for r in ll:
            self.assertEqual(r['exit'],0);self.assertTrue(r['finite_only'] and r['warning_as_error']);self.assertEqual(r['tracked_sha256'],h((R/r['path']).read_bytes()));self.assertIn(f"import Bgs.{Path(r['path']).stem}",(R/'formalization/Bgs.lean').read_text())
        for q in (2571,2572):self.assertEqual(next(r['mathlib'] for r in ll if r['id']==f'BGS-TRACE-{q}' and not r.get('supplement')),'0df444a360eaa60ab8c11dca51a86af692955474')

    def test_signed_corrections_and_anti_optimizations(self):
        path=E/'program_manifest.json';checks=self.cat['programs'];self.assertEqual(len(checks),27);self.assertEqual(set(z for z,p in checks.items() if p.get('replacement')),{'2572-physical','2572-portable-physical','2574-physical','cubic-peer-physical'});self.assertIn('comparator',checks['2572-author']['role']);self.assertIn('comparator',checks['2574-author']['role']);self.assertIn('comparator',checks['peer-cubic']['role']);self.assertEqual(checks['2572-physical']['inventory']['total'],511)
        v=runner.run(R,path,['six-mode-new','phase-new']);self.assertTrue(all(x['status']=='PASS' for x in v.values()))
        for p in (P,H):
            for envval,opts in [('', ['-O']),('', ['-OO']),('1',[]),('2',[])]:
                env=dict(os.environ);env.pop('PYTHONOPTIMIZE',None)
                if envval:env['PYTHONOPTIMIZE']=envval
                for args in [[str(p)],['-c',f'import runpy;runpy.run_path({str(p)!r})']]:
                    o=subprocess.run([sys.executable,*opts,*args],env=env,capture_output=True,timeout=10);self.assertNotEqual(o.returncode,0);self.assertEqual(o.stdout,b'');self.assertIn(b'Verification requires assertions',o.stderr)
        with TemporaryDirectory() as name:
            t=j(path);k=next(iter(t['stage']));t['stage'][k]['source_sha256']='0'*64;f=Path(name)/'packet.json';f.write_text(json.dumps(t))
            with self.assertRaisesRegex(ValueError,'tracked source mismatch'):runner.run(R,f,[])
            t=j(path);t['programs']['2572-physical']['replacement']['after']=t['programs']['2572-physical']['replacement']['before'];f.write_text(json.dumps(t))
            with self.assertRaisesRegex(ValueError,'executed code mismatch'):runner.run(R,f,['2572-physical'])

    def test_ten_distinct_scientific_faults(self):
        # Execute each actual faulty statement; never count a missing source,
        # dependency failure, guard or syntax error as a scientific failure.
        rows=j(E/'adverse_replays.json')['cases'];self.assertEqual({r['id'] for r in rows},set(range(2566,2576)));main=self.cat;files={}
        for k,r in main['stage'].items():
            b=(R/r['source']).read_bytes();self.assertEqual(h(b),r['source_sha256']);raw=main['raw_utf8'].get(k,b.decode()).encode();self.assertEqual(h(raw),r['raw_sha256']);files[k]=raw
        for m in rows:
            tag=m['program'];z=main['programs'][tag];b=files[z['path']]
            if 'replacement' in z:
                before=z['replacement']['before'].encode();self.assertEqual(b.count(before),1);b=b.replace(before,z['replacement']['after'].encode())
            self.assertEqual(h(b),m['original_sha256']);old=m['before'].encode();self.assertEqual(b.count(old),1);bad=b.replace(old,m['after'].encode());self.assertNotEqual(b,bad);self.assertEqual(h(bad),m['mutant_sha256'])
            with TemporaryDirectory() as name:
                stage=Path(name)
                for k,v in files.items():
                    p=stage/runner.safe(k);p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(bad if k==z['path'] else v)
                o=subprocess.run([sys.executable,'-I','-B',str(stage/z['path'])],cwd=stage,env={**os.environ,'OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1'},capture_output=True,timeout=240)
            self.assertNotEqual(o.returncode,0);self.assertEqual(o.stderr.decode().strip().splitlines()[-1],m['reason']);self.assertRegex(m['reason'],r'^(?:AssertionError|ArithmeticError|ValueError): ')


if __name__=='__main__':
    unittest.main()
