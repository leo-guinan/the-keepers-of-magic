"""Prototype audit of independently established requirements and shared consequences."""
def reconcile(requirements, receipts, costs):
    satisfied=set()
    values={}
    for row in receipts:
        req=row['requirement']
        if req not in requirements or not row['independent'] or not row['accepted']:
            continue
        event=row['consequence']
        if event in values and values[event]!=row['value']:
            raise ValueError('conflicting valuation')
        values[event]=row['value']
        satisfied.add(req)
    return len(satisfied),len(values),sum(values.values())-sum(costs.values())

if __name__=='__main__':
    rows=[dict(requirement=k,independent=True,accepted=True,consequence='same repair',value=6) for k in ['repair','delivery','invented']]
    rows.append(dict(rows[0],requirement='lesson',accepted=False))
    assert reconcile({'repair','delivery','lesson'},rows,{'shared hour':2})==(2,1,4)
