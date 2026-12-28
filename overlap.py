"""Estimate signed clearance between consecutive opposite conduction intervals."""
from itertools import groupby

def intervals(trace,tick,high,low):
    clock=0
    for state,group in groupby(trace):
        if state not in '012':
            raise ValueError('Unknown gate state')
        length=sum(1 for _ in group)
        if state!='0':
            on,off=high if state=='2' else low
            start=clock*tick+on
            stop=(clock+length)*tick+off
            if start>=stop:
                raise ValueError('Pulse too short for this edge model')
            yield state,start,stop
        clock+=length

def clearances(trace,tick,high,low):
    prev=None
    for state,start,stop in intervals(trace,tick,high,low):
        if prev and prev[0]!=state:
            yield start-prev[1]
        prev=(state,stop)
