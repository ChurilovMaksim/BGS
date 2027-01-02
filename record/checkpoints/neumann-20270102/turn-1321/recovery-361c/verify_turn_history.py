import subprocess as s, json, sys
repo=sys.argv[1];p='record/checkpoints/hilbert-20270102';G=lambda *a:s.check_output(['git','-C',repo,*a],text=True).strip(); seq=G('rev-list','--reverse','d60b5f2..hilbert').splitlines(); before={};out=[]
for h in seq:
 data=G('ls-tree',h+':'+p);now={}
 for row in data.splitlines(): ls,key=row.split('\t');now[key]=ls.split(' ')[2]
 lost=set(before)-set(now);mutated=[k for k in before if now.get(k)!=before[k]];out.append({'commit':h,'new_turns':sorted(set(now)-set(before)),'lost_turns':sorted(lost),'modified_predecessor_subtrees':mutated});before=now
print(json.dumps(out,indent=2));
