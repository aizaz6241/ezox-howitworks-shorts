"""espera.py FILM : waits up to 9 minutes and downloads finished parts. DONE = all here; WAIT (exit 3) = call again, NEVER start final.sh yet; FAILED = run tools/envia.sh FILM <part numbers>"""
import sys,os,json,subprocess as sp,time,shutil
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); f=sys.argv[1]; D=f'{R}/filmes/{f}/_dl'; ID=open(D+'/id').read().strip(); REPO='aizaz6241/ezox-howitworks-shorts'; P=json.load(open(R+'/trabalho.json'))['partes']; t0=time.time(); tem=lambda p:os.path.exists(f'{D}/{p}.mp4')
while True:
    r=sp.run(['gh','run','view','-R',REPO,ID,'--json','jobs,status'],capture_output=True,text=True)
    if r.returncode==0:
        d=json.loads(r.stdout); S={j['name'].split('(')[-1].rstrip(')'):j.get('conclusion') for j in d['jobs']}
        for p in P:
            if tem(p) or S.get(p)!='success' or time.time()-t0>500: continue
            x=f'{D}/t_{p}'; shutil.rmtree(x,ignore_errors=True)
            try: g=sp.run(['gh','run','download',ID,'-R',REPO,'-n','p_'+p,'-D',x],capture_output=True,timeout=120)
            except sp.TimeoutExpired: continue
            if g.returncode==0 and os.path.exists(f'{x}/{p}.mp4'): os.replace(f'{x}/{p}.mp4',f'{D}/{p}.mp4'); shutil.rmtree(x,ignore_errors=True)
        falta=[p for p in P if not tem(p)]
        if not falta: print('DONE'); sys.exit(0)
        if d['status']=='completed': print('FAILED parts:',','.join(p.split('_')[0] for p in falta),{p:S.get(p) for p in falta}); sys.exit(1)
    if time.time()-t0>520: print('WAIT',sum(map(tem,P)),'of',len(P),'parts here'); sys.exit(3)
    time.sleep(15)
