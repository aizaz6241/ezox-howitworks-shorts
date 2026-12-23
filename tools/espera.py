"""espera.py PROJECT : waits up to 9 minutes while downloading finished parts. Prints DONE when every frame is here, WAIT = call it again, FAILED = rerun as told"""
import sys,os,json,subprocess as sp,time,shutil; H=os.path.abspath(sys.argv[1]); R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); REPO='aizaz6241/ezox-howitworks-shorts'; ID=open(H+'/_dl/id').read().strip(); T=json.load(open(R+'/trabalho.json'))['partes']; t0=time.time(); ok=lambda n:os.path.exists(f'{H}/_dl/{n}.ok')
while time.time()-t0<510:
    r=sp.run(['gh','run','view','-R',REPO,ID,'--json','jobs,status'],capture_output=True,text=True)
    if r.returncode: time.sleep(15); continue
    d=json.loads(r.stdout); S={j['name'].split('(')[-1].rstrip(')'):j.get('conclusion') for j in d['jobs']}
    for n in T:
        if ok(n) or S.get(n)!='success' or time.time()-t0>510: continue
        p=f'{H}/_dl/{n}'; shutil.rmtree(p,ignore_errors=True)
        try: g=sp.run(['gh','run','download',ID,'-R',REPO,'-n','k_'+n,'-D',p],capture_output=True,timeout=90)
        except sp.TimeoutExpired: continue
        if g.returncode: continue
        c=n.split('_')[0]; os.makedirs(f'{H}/_k/{c}',exist_ok=True); [shutil.move(f'{p}/{c}/{f}',f'{H}/_k/{c}/{f}') for f in os.listdir(f'{p}/{c}')]; shutil.rmtree(p,ignore_errors=True); open(p+'.ok','w').close()
    k=sum(map(ok,T))
    if k==len(T): print(f'DONE {k}/{len(T)}'); sys.exit(0)
    ruim=[n for n in T if S.get(n) in ('failure','cancelled','timed_out')]
    if d['status']=='completed' and ruim: print(f'FAILED {ruim}\nready {k}/{len(T)}. Run: gh run rerun {ID} --failed -R {REPO}   then call espera.py again'); sys.exit(2)
    time.sleep(15)
print(f'WAIT {sum(map(ok,T))}/{len(T)}'); sys.exit(1)
