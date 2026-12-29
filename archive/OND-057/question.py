"""Private event log prototype. References, permissions and evidence need external validation."""
import json
def state(events):
    log={};active={};opened=[];decisions=[];links=[]
    for e in events:
        kind=e['event'];key=e['id']
        if not e['at'] or not e['actor'] or not e['evidence'] or key in log:raise ValueError('invalid receipt')
        if not log and kind!='asked':raise ValueError('missing origin')
        if kind=='asked':
            if log or not e['question']:raise ValueError('new question requires separate record')
        elif kind in ('opened','reopened'):
            if not e['funding'] or not e['scope'] or not e['responsible']:raise ValueError('unfunded')
            if kind=='reopened' and not decisions:raise ValueError('no earlier decision')
            opened.append(key)
        elif kind in ('partial','resolved','impossible'):
            if e['opening'] not in opened or not e['scope'] or not e['review']:raise ValueError('unsupported')
            decisions.append(key);active[key]=e['scope']
        elif kind=='superseded':
            if e['by'] not in active:raise ValueError('missing successor finding')
            del active[e['prior']]
        elif kind in ('rediscovered','translation','descendant','dependency'):
            links.append(key)
        else:raise ValueError(kind)
        log[key]=e
    return dict(asked=next(iter(log),None),opened=opened,resolved=[k for k in active if log[k]['event']=='resolved'],
                partial=[k for k in active if log[k]['event']=='partial'],impossible=[k for k in active if log[k]['event']=='impossible'],links=links)
if __name__=='__main__':
    x=json.load(open('question.json'))
    y=state(x['events'])
    assert y['resolved']==['d2'] and y['impossible']==['d3'] and len(y['opened'])==2
    try:state(x['events'][:1]+[dict(x['events'][1],funding=None)])
    except ValueError:pass
    else:raise AssertionError
