"""Synthetic A01 tabletop. Run with Python 3. No operational rights or identity checks."""
from datetime import datetime, timedelta, timezone
start=datetime(2026,12,25,12,tzinfo=timezone.utc) # fictional activation
day=timedelta(days=1)
def expiry(events):
    # Ordered records for ONE interruption. A new label cannot start a new case.
    end=start+30*day
    for when,kind in sorted(events):
        if when < start or when>=end: continue
        if kind in ('verified return','successor confirmed','lost eligibility'):
            end=when
        if kind=='valid renewal' and when<start+30*day:
            end=start+60*day
    return end

def facilitate(present,yes,notice=True,opening_authorized=True):
    return notice and opening_authorized and 5<=present<=7 and 4<=yes<=present

def standing(t,until,controls=True,chair_needed=False):
    return t<until and controls and not chair_needed

def run():
    cases=[
        ('Refusal followed by relabel',[(21,'refused'),(29,'renamed')],30),
        ('Changed standby after renewal',[(21,'valid renewal'),(44,'new standby')],60),
        ('Late renewal',[(30,'valid renewal')],30),
        ('Repeated renewal',[(21,'valid renewal'),(53,'valid renewal')],60),
        ('Restoration',[(21,'valid renewal'),(33,'verified return'),(34,'renamed')],33),
        ('Successor before renewal',[(16,'successor confirmed'),(21,'valid renewal')],16),
        ('Lost eligibility',[(14,'lost eligibility')],14)]
    for name,events,expected in cases:
        result=expiry([(start+t*day,k) for t,k in events])
        if result!=start+expected*day: raise AssertionError(name)
        print('PASS',name,'ends',result.isoformat())
    t=start+30*day
    tests={'Lost quorum':not facilitate(4,4),'Ordinary meeting':facilitate(5,4),
           'No notice':not facilitate(5,5,False),'No opening mandate':not facilitate(5,5,True,False),
           'Expired mandate':not standing(t,t),'Independent valid mandate':standing(t,t+day),
           'Chair signature':not standing(t,t+day,chair_needed=True),
           'Missing control':not standing(t,t+day,controls=False)}
    for k,v in tests.items():
        if not v: raise AssertionError(k)
        print('PASS',k)
if __name__=='__main__': run()
