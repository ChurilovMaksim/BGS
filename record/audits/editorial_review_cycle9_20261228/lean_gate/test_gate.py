"""Policy-level synthetic controls; actual Lean fixtures require the pinned compiler."""
import copy,unittest
from gate import validate
M={'head':'head-test','tree':'tree-test','closure_sha256':'closure-test','modules':{'Bgs':'sha-root','Bgs.Test':'sha-test'}}
POL={'schema':'bgs-native-axiom-policy-v1','closure_sha256':None,'reviewed_native':[]}
def ax(key,module='Init.Core',kind='axiom',shape=False,unsafe=False):
 return dict(name='.'.join(map(str,key)),key=key,module=module,kind=kind,boolean_eq_true=shape,unsafe=unsafe)
def row(key,axioms,kind='theorem',shape=False,module='Bgs.Test'):
 return {**ax(key,module,kind,shape), 'partial':False,'axioms':axioms}
def scan(rows):
 return dict(schema='bgs-environment-axiom-scan-v1',private_environment=True,trust_level=0,module_count=2,declaration_count=len(rows),serialized_declaration_count=len(rows),modules=[dict(name=k,has_data=True,private_loaded=True) for k in M['modules']],declarations=rows)
ok=row(['Bgs','Test','ok'],[ax(['propext']),ax(['Classical','choice'])])
nkey=['Bgs','Test','finite','_native','native_decide','ax_1_1']
nax=ax(nkey,'Bgs.Test',shape=True)
native_row=row(nkey,[nax],kind='axiom',shape=True)
finite=row(['Bgs','Test','finite'],[nax])
class Tests(unittest.TestCase):
 def test_ordinary(self):self.assertEqual(validate(scan([ok]),M,POL)['status'],'PASS')
 def test_sorry(self):
  bad=row(['Bgs','Test','bad'],[ax(['sorryAx'])])
  self.assertEqual(validate(scan([bad]),M,POL)['status'],'FAIL')
 def test_unused_direct_axiom(self):
  k=['Bgs','Test','forged']; x=ax(k,'Bgs.Test')
  self.assertEqual(validate(scan([row(k,[x],kind='axiom')]),M,POL)['status'],'FAIL')
 def test_omitted_axiom_self(self):
  self.assertEqual(validate(scan([row(['Bgs','Test','forged'],[],kind='axiom')]),M,POL)['status'],'FAIL')
 def test_unapproved_native(self):
  self.assertEqual(validate(scan([native_row,finite]),M,POL)['status'],'PENDING_REVIEW')
 def test_spoof_native_shape(self):
  z=copy.deepcopy(native_row);z['boolean_eq_true']=False;z['axioms'][0]['boolean_eq_true']=False
  self.assertEqual(validate(scan([z]),M,POL)['status'],'FAIL')
 def test_missing_project_axiom(self):
  with self.assertRaisesRegex(ValueError,'absent'):validate(scan([finite]),M,POL)
 def test_reviewed_native_exact_scope(self):
  p=copy.deepcopy(POL);p['closure_sha256']=M['closure_sha256']
  p['reviewed_native']=[{'decl_module':'Bgs.Test','decl_key':r['key'],'axiom_module':'Bgs.Test','axiom_key':nkey,'decl_source_sha256':'sha-test','axiom_source_sha256':'sha-test','review_note':'synthetic explicit approval'} for r in (native_row,finite)]
  self.assertEqual(validate(scan([native_row,finite]),M,p)['status'],'PASS')
  p['reviewed_native'][0]['decl_source_sha256']='forged'
  with self.assertRaisesRegex(ValueError,'source drift'):validate(scan([native_row,finite]),M,p)
 def test_bad_roster_and_private(self):
  s=scan([ok]);s['modules'][1]['private_loaded']=False
  with self.assertRaisesRegex(ValueError,'private module'):validate(s,M,POL)
  s=scan([ok]);s['modules'][1]['name']='Unknown'
  with self.assertRaisesRegex(ValueError,'roster mismatch'):validate(s,M,POL)
 def test_serialized_roster_count(self):
  s=scan([ok]);s['serialized_declaration_count']=2
  with self.assertRaisesRegex(ValueError,'serialized/kernel roster'):validate(s,M,POL)
 def test_duplicate(self):
  with self.assertRaisesRegex(ValueError,'duplicate declaration'):validate(scan([ok,ok]),M,POL)
 def test_unresolved_short_choice(self):
  self.assertEqual(validate(scan([row(['Bgs','Test','short'],[ax(['choice'])])]),M,POL)['status'],'FAIL')

if __name__=='__main__':unittest.main()
