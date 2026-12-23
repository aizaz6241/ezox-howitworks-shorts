"""limpa.py PROJECT WHAT [SCENE ...] : empties a scratch folder of a project (_p test frames, _k final frames, _dl downloads). Refuses anything else"""
import sys,os,shutil; H=os.path.realpath(sys.argv[1]); w=sys.argv[2]; base=os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../projetos'))
assert os.path.dirname(H)==base and w in ('_p','_k','_dl'),'not a project scratch folder'
for c in sys.argv[3:]:
    assert c.isalnum()
    for p in (f'{H}/{w}/{c}',f'{H}/{w}/k/{c}'):
        if os.path.isdir(p): shutil.rmtree(p)
if len(sys.argv)==3 and os.path.isdir(f'{H}/{w}'): shutil.rmtree(f'{H}/{w}')
os.makedirs(f'{H}/{w}',exist_ok=True)
