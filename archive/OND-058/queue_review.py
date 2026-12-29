"""Read-only review routing. A trigger neither asserts feasibility nor opens work."""
import json
def route(question,changes,period):
    watch=question['reactivation']
    reasons=sorted(set(changes).intersection(watch['watch']))
    if period-watch['last_review']>=watch['review_every']:reasons.append('periodic review')
    return dict(id=question['identity']['id'],reasons=reasons,review=bool(reasons),
        queue=question['stewardship']['accepted_by'] or 'unassigned private intake',
        authorized=False,disclose=False)
if __name__=='__main__':
    q=json.load(open('inquiry.json'))
    assert not route(q,[],1)['review']
    assert route(q,['evidence'],1)['review']
    assert route(q,['unanticipated change'],4)['review']
    q['dependencies']['items']=[]
    assert route(q,[],8)['review'] and not route(q,[],8)['authorized']
