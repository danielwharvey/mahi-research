"""A01 proposed design only. Run with Python 3. No live permissions or records."""
from itertools import product

def active(day, *, verified=True, ended=False, renewed=False):
    # day is elapsed 24-hour intervals since original activation.
    # ended captures verified return, successor or loss of eligibility.
    return verified and not ended and 0 <= day < (60 if renewed else 30)

def approve(day, votes, prior=False, cleared=True):
    # Five remaining seats when chair unavailable and acting chair recused.
    return (0 <= day < 30 and not prior and cleared and
            len(votes)==5 and votes.count('yes')==5)

def routine(*, mandate, valid, scope, controls, requires_chair):
    return mandate and valid and scope and controls and not requires_chair

def check():
    states=list(product(['yes','no','abstain','absent'],repeat=5))
    passes=[v for v in states if approve(25,v)]
    assert passes==[('yes',)*5]
    full=passes[0]
    tests=[
      ('Four votes and an absence',not approve(25,full[:4]+('absent',))),
      ('Four votes and dissent',not approve(25,full[:4]+('no',))),
      ('Four votes and abstention',not approve(25,full[:4]+('abstain',))),
      ('Unverified trigger',not active(1,verified=False)),
      ('Before initial expiry',active(29.99)),
      ('Expiry without renewal',not active(30)),
      ('Late approval',not approve(30,full)),
      ('Valid renewal reaches day 59',active(59,renewed=approve(25,full))),
      ('Hard stop at day 60',not active(60,renewed=True)),
      ('Second renewal refused',not approve(29,full,prior=True)),
      ('Verified return overrides renewal',not active(31,renewed=True,ended=True)),
      ('Uncleared renewal',not approve(25,full,cleared=False)),
      ('Separately authorized task after expiry',not active(30) and routine(mandate=True,valid=True,scope=True,controls=True,requires_chair=False)),
      ('Missing second approval',not routine(mandate=True,valid=True,scope=True,controls=False,requires_chair=False)),
      ('Chair-dependent task',not routine(mandate=True,valid=True,scope=True,controls=True,requires_chair=True)),
      ('No existing mandate',not routine(mandate=False,valid=True,scope=True,controls=True,requires_chair=False))]
    for name,result in tests:
        if not result: raise AssertionError(name)
    print(len(states),'vote patterns,',len(passes),'approving patterns,',len(tests),'scenario checks passed')
    return tests

if __name__=='__main__': check()
