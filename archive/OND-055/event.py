"""Referee-operated offline record. Use a fresh directory per entry."""
import json,sys,hashlib
from datetime import datetime,timezone
from pathlib import Path
from combine import score
from verify import check
def record(name,obj):
    with open(name,'x') as f:
        json.dump(dict(utc=datetime.now(timezone.utc).isoformat(),**obj),f,sort_keys=True)
def digest(file):return hashlib.sha256(Path(file).read_bytes()).hexdigest()
def run(action,file):
    x=json.loads(Path(file).read_text())
    if action=='freeze':
        attempts=x['attempts']
        if not attempts or not check(attempts[-1])[0] or any(check(a)[0] for a in attempts[:-1]):raise ValueError('first acceptance required')
        record('first.json',dict(attempts=attempts,cost=len(attempts[-1]),verifier=digest(check.__code__.co_filename)))
    elif action=='predict':
        entry=json.loads(Path('first.json').read_text())
        if type(x['budget'])!=int or not 0<=x['budget']<=12 or not 0<=x['forecast']<=entry['cost']:raise ValueError('invalid forecast or budget')
        record('prediction.json',dict(first=digest('first.json'),budget=x['budget'],forecast=x['forecast'],tailHash=x['tailHash']))
    elif action=='score':
        entry=json.loads(Path('first.json').read_text())
        plan=json.loads(Path('prediction.json').read_text())
        if plan['first']!=digest('first.json') or entry['verifier']!=digest(check.__code__.co_filename) or plan['tailHash']!=digest(x['tail']):raise ValueError('changed commitment')
        tail=json.loads(Path(x['tail']).read_text())
        if len(tail)!=12:raise ValueError('need twelve fallback trials')
        result=score(entry['attempts'],plan['forecast'],plan['budget'],x['trials'],tail[len(x['trials']):],x.get('transferReceipt'))
        record('score.json',dict(result=result,plan=digest('prediction.json'),submitted=x))
    else:raise ValueError('unknown stage')
if __name__=='__main__':run(*sys.argv[1:])
