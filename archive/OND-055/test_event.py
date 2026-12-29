import tempfile,os
from event import *
six=[[0,1],[1,2],[2,3],[0,1],[1,2],[0,1]]
five=[[0,1],[2,3],[0,2],[1,3],[1,2]]
cwd=os.getcwd()
with tempfile.TemporaryDirectory() as d:
    os.chdir(d)
    Path('tail.json').write_text(json.dumps([five]*12))
    for stage,obj in [('freeze',dict(attempts=[six])),('predict',dict(budget=1,forecast=1,tailHash=digest('tail.json'))),('score',dict(trials=[five],tail='tail.json'))]:
        Path('in.json').write_text(json.dumps(obj))
        run(stage,'in.json')
        try:run(stage,'in.json')
        except FileExistsError:pass
        else:raise AssertionError
    assert json.loads(Path('score.json').read_text())['result']['net']==.88
    os.chdir(cwd)
