import sys,os; H,cl,a,b,out=sys.argv[1:6]; sys.argv=['x',H]; D='/home/claude/dx/engine/motor'; sys.path[:0]=[D]; os.chdir(D)
import compoe as K, numpy as np
from multiprocessing import Pool
def um(q): np.save(f'{out}/{cl}_{q}.npy',K.quadro(cl,q,'/home/claude/dx/projetos/dx_phirki/_p',1.).astype(np.float16))
if __name__=='__main__':
    os.makedirs(out,exist_ok=True)
    with Pool(2) as p: p.map(um,range(int(a),int(b)+1),chunksize=4)
