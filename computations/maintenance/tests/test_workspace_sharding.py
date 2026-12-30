"""Small executable fixtures exercise the real dispatcher and aggregate entrypoint.

Fixture command stubs are deliberately not scientific evidence; real plan parity
is tested separately from this cheap CI maintenance unit suite.
"""
from pathlib import Path
import contextlib
import copy
import io
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import verify_workspace as runner
import aggregate_workspace_shards as aggregate
import workspace_sharding as sharding
import explicit_replay_receipt as explicit
import assemble_explicit_replays as assemble


class ShardedWorkspaceTest(unittest.TestCase):
    def setUp(self):
        temp=tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root=Path(temp.name)/'repo'
        self.root.mkdir()
        self.downloads=Path(temp.name)/'downloads';self.downloads.mkdir()
        self.external=Path(temp.name)/'out';self.external.mkdir()
        v=self.root/'computations/verification';v.mkdir(parents=True)
        a=self.root/'computations/analysis';a.mkdir()
        c=self.root/'computations/cpp';c.mkdir()
        m=self.root/'computations/maintenance';m.mkdir()
        shutil.copyfile(runner.__file__,m/'verify_workspace.py')
        self.build=Path(temp.name)/'binaries';self.build.mkdir()
        (self.root/'requirements.txt').write_text('')
        (self.root/'CMakeLists.txt').write_text('')
        (self.root/'.github/workflows').mkdir(parents=True)
        (self.root/'.github/workflows/ci.yml').write_text('fixture workflow\n')
        (v/'resonance_nondegeneracy_certificate.py').write_text(
            'import argparse\nfrom pathlib import Path\nif __name__=="__main__":\n'
            ' p=argparse.ArgumentParser();p.add_argument("--radius");p.add_argument("--output");x=p.parse_args();Path(x.output).write_text("CERT")\n')
        (v/'check_resonance_certificate.py').write_text(
            'import sys\nfrom pathlib import Path\nif __name__=="__main__":\n'
            ' if Path(sys.argv[1]).read_text()!="CERT":raise SystemExit(4)\n'
            ' Path(sys.argv[3]).write_text("VERIFIED")\n')
        (v/'extremal_resonance.py').write_text(
            'import argparse\nfrom pathlib import Path\nif __name__=="__main__":\n'
            ' p=argparse.ArgumentParser();p.add_argument("--cases");p.add_argument("--max-lag");p.add_argument("--algebra-cases");p.add_argument("--output");p.add_argument("--replay");x=p.parse_args();Path(x.output).write_text("EXT");Path(x.replay).write_text("REPLAY")\n')
        for n in range(10):
            (v/f'check_{n}.py').write_text(f'if __name__=="__main__": print({n})\n')
        (v/'momentum_phase_cue.py').write_text(
            'from pathlib import Path\nif __name__=="__main__":\n'
            ' output=Path(__file__).resolve().parents[2]/"evidence/executions/20261029/momentum-phase-cue/python_stdout.json"\n'
            ' output.parent.mkdir(parents=True,exist_ok=True);output.write_text("MOMENTUM")\n')
        (a/'spectral_diagnostics.py').write_text('import sys\nif sys.argv[1]!="verify": raise SystemExit(3)\n')
        (c/'extremal_resonance_replay.cpp').write_text('// fixture\n')
        exe=self.build/'extremal_resonance_replay'
        exe.write_text('#!/bin/sh\nif [ "$#" = 1 ]; then test "$(cat "$1")" = REPLAY; fi\n')
        exe.chmod(0o755)
        subprocess.run(['git','init','-q',self.root],check=True)
        subprocess.run(['git','-C',self.root,'add','.'],check=True)
        subprocess.run(['git','-C',self.root,'-c','user.name=Fixture','-c','user.email=fixture@example.invalid',
                        'commit','-qm','fixture'],check=True)
        self.commit=subprocess.check_output(['git','-C',self.root,'rev-parse','HEAD'],text=True).strip()
        self.plan_path=self.external/'plan.json'
        self.run_dispatcher(self.external/'plan-logs',self.plan_path,'--plan-only')
        self.plan=json.loads(self.plan_path.read_text())['plan']

    def run_dispatcher(self,logs,output,*extra):
        argv=['runner','--build',str(self.build),'--logs',str(logs),'--output',str(output),*extra]
        with patch.object(runner,'ROOT',self.root),patch.object(sys,'argv',argv), \
             patch.object(runner,'HILBERT_STANDALONE_CHECKS',frozenset()), \
             patch.object(runner,'REVIEWED_ROOT_STANDALONE_CHECKS',frozenset()), \
             patch.object(runner,'validate_versions',return_value=[]), \
             contextlib.redirect_stdout(io.StringIO()),contextlib.redirect_stderr(io.StringIO()):
            runner.main()

    def run_shards(self):
        result=[]
        for i in range(3):
            directory=self.downloads/f'shard-{i}';directory.mkdir()
            self.run_dispatcher(directory/'checks',directory/'workspace.json',
                                '--shard-count','3','--shard-index',str(i))
            result.append(directory)
        return result

    def verify(self, dirs):
        with patch.object(runner,'ROOT',self.root):
            return sharding.verify_workspace_shards(
                self.plan, dirs, 3, expected_commit=self.commit,
                expected_source_manifest=runner.source_manifest(),
                required_output_files=runner.required_output_files,
                timeout=runner.check_timeout_seconds,momentum_name=runner.MOMENTUM_REPLAY,
                momentum_stdout=runner.MOMENTUM_STDOUT)

    def test_complete_plan_and_real_dispatcher_shards(self):
        dirs=self.run_shards()
        rows,files,receipts,raw=self.verify(dirs)
        self.assertEqual([r['name'] for r in rows],[r['name'] for r in self.plan])
        self.assertEqual(len([r for r in rows if r.get('producer')]),2)
        self.assertTrue(next(r for r in rows if r['name']=='momentum_phase_cue')['staged_source_unchanged'])
        for receipt in receipts:
            names={row['name'] for row in receipt['checks']}
            for row in receipt['checks']:
                if row.get('producer'):self.assertIn(row['producer'],names)
        # Exercise the actual aggregate CLI entrypoint on the genuine fixture receipts.
        output=self.external/'workspace.json'; logs=self.external/'merged'
        argv=['aggregate','--plan',str(self.plan_path),'--downloads',str(self.downloads),
              '--artifact-prefix','shard-','--shard-count','3','--logs',str(logs),
              '--output',str(output),'--expected-commit',self.commit]
        with patch.object(runner,'ROOT',self.root),patch.object(sys,'argv',argv), \
             patch.object(runner,'validate_versions',return_value=[]),contextlib.redirect_stdout(io.StringIO()):
            aggregate.main()
        final=json.loads(output.read_text())
        self.assertEqual(final['total'],len(self.plan))
        self.assertEqual(final['total'],final['passed'])
        self.assertEqual(final['selection'],'complete Python/C++ surface')
        self.assertEqual(len(final['raw_shard_receipts']),3)
        self.assertEqual([r['name'] for r in final['checks']],[r['name'] for r in self.plan])

    def test_fail_closed_missing_duplicate_commit_command_log_certificate(self):
        dirs=self.run_shards()
        with self.assertRaises(ValueError):self.verify(dirs[:-1])
        with self.assertRaises(ValueError):self.verify([dirs[0],dirs[0],dirs[2]])
        original=[(d/'workspace.json').read_text() for d in dirs]
        def receipt_mutation(index,fn):
            p=dirs[index]/'workspace.json'
            data=json.loads(original[index]);fn(data)
            p.write_text(json.dumps(data))
            try:
                with self.assertRaises(ValueError):self.verify(dirs)
            finally:p.write_text(original[index])
        receipt_mutation(0,lambda d:d.update(input_commit='wrong'))
        receipt_mutation(1,lambda d:d.update(source_tree_unchanged=False))
        receipt_mutation(2,lambda d:d.update(allow_dirty=True))
        receipt_mutation(0,lambda d:d['checks'][0].update(exit_code=1))
        receipt_mutation(1,lambda d:d['checks'].pop())
        receipt_mutation(2,lambda d:d['checks'][0]['command'].append('--skip'))
        # Rewrite both the final row and progress row/hash. The independent
        # exact expanded plan must still reject placeholders/changed argv.
        d=dirs[1]; receipt_path=d/'workspace.json'; baseline=json.loads(original[1])
        progress=d/'checks'/Path(baseline['progress_receipt']).relative_to(Path(baseline['path_anchors']['logs']))
        original_progress=progress.read_text()
        for change in (lambda row: row['command'].__setitem__(0,'$PYTHON'),
                       lambda row: row['command'].append('--skip'),
                       lambda row: row.__setitem__('executable_sha256','0'*64)):
            data=json.loads(original[1]);change(data['checks'][0])
            events=[json.loads(line) for line in original_progress.splitlines()]
            for event in events:
                if event.get('event')=='check_completed' and event['index']==0:
                    event['row']=data['checks'][0]
            progress.write_text(''.join(json.dumps(event)+'\n' for event in events))
            data['progress_receipt_sha256']=sharding.file_hash(progress)
            receipt_path.write_text(json.dumps(data))
            try:
                with self.assertRaises(ValueError):self.verify(dirs)
            finally:
                progress.write_text(original_progress);receipt_path.write_text(original[1])
        row=json.loads(original[0])['checks'][0]
        log=dirs[0]/'checks'/(row['name']+'.log')
        save=log.read_bytes();log.write_bytes(save+b'TAMPER')
        with self.assertRaises(ValueError):self.verify(dirs)
        log.write_bytes(save)
        producer=next(r for r in json.loads(original[0])['checks'] if r['name']=='extremal_resonance')
        anchors=json.loads(original[0])['path_anchors']
        stored=producer['declared_output_artifacts'][-1]
        artifact=dirs[0]/'checks'/Path(stored['path']).relative_to(Path(anchors['logs']))
        save=artifact.read_bytes();artifact.write_bytes(b'TAMPER')
        with self.assertRaises(ValueError):self.verify(dirs)
        artifact.write_bytes(save)
        symlink=dirs[0]/'checks'/'bad-link';symlink.symlink_to(log)
        with self.assertRaises(ValueError):self.verify(dirs)
        symlink.unlink()
        self.verify(dirs)

    def test_explicit_replay_receipt_and_distinct_log_namespace(self):
        download=self.external/'explicit-download';download.mkdir()
        replay_logs=download/'checks';replay_logs.mkdir()
        (replay_logs/'check_0.log').write_text('historical explicit')
        supplement=download/'fixed-map-replay'/'verification.json'
        supplement.parent.mkdir();supplement.write_text('fixture supplement')
        start=self.external/'before.json'
        finish=download/'explicit-replay-receipt.json'
        with patch.object(runner,'ROOT',self.root):
            with patch.object(sys,'argv',['explicit','--start',str(start)]):
                explicit.main()
            with patch.object(sys,'argv',['explicit','--start',str(start),'--check-source']):
                explicit.main()
                target=self.root/'requirements.txt';target.write_text('mutable')
                try:
                    with self.assertRaises(ValueError):explicit.main()
                finally:target.write_text('')
            with patch.object(sys,'argv',['explicit','--start',str(start),'--finish',str(finish),
                    '--logs',str(replay_logs),'--supplement',str(supplement)]):
                explicit.main()
            manifest=runner.source_manifest()
        logs=self.external/'workspace-logs';logs.mkdir()
        prior=logs/'check_0.log';prior.write_text('original workspace')
        workspace=self.external/'workspace.json'
        workspace.write_text(json.dumps({'input_commit':self.commit,'source_manifest':manifest,
                   'selection':'complete Python/C++ surface','total':1,'passed':1,
                   'artifact_file_sha256':{'check_0.log':sharding.file_hash(prior)}}))
        final_supplement=self.external/'fixed-map-replay'/'verification.json'
        argv=['assemble','--download',str(download),'--logs',str(logs),
              '--supplement',str(final_supplement),'--workspace',str(workspace),
              '--expected-commit',self.commit]
        with patch.object(runner,'ROOT',self.root),patch.object(sys,'argv',argv), \
                contextlib.redirect_stdout(io.StringIO()):
            target=replay_logs/'check_0.log'
            target.write_text('tampered')
            with self.assertRaises(SystemExit):assemble.main()
            self.assertFalse((logs/'_explicit_replays').exists())
            target.write_text('historical explicit')
            assemble.main()
        self.assertEqual(prior.read_text(),'original workspace')
        self.assertEqual((logs/'_explicit_replays/check_0.log').read_text(),'historical explicit')
        self.assertEqual(final_supplement.read_text(),'fixture supplement')
        self.assertIn('explicit_replays',json.loads(workspace.read_text()))

    def test_no_only_or_plan_shard_bypass(self):
        for extra in [('--shard-count','3','--shard-index','0','--only','check_0'),
                      ('--shard-count','3','--shard-index','0','--plan-only'),
                      ('--shard-count','3'),('--shard-count','3','--shard-index','3')]:
            with self.assertRaises(SystemExit):
                self.run_dispatcher(self.external/'bad',self.external/'bad.json',*extra)


if __name__=='__main__':unittest.main()
