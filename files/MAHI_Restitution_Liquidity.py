"""Reproducible synthetic scenarios for Article XXXVIII. Run with Python 3.
Each row is an independent 30-day cohort of 10,000 Agents. No operational data.
All awards are confirmed wrongful immune holds payable solely by ARP.
No inter-account transfers, outside assistance, reimbursement, or opening balances.
"""
from fractions import Fraction as F
from collections import deque

def run(rate, counts, award, revenue):
    assert len(counts) == 30 and all(0 <= n <= 100 for n in counts)
    queue = deque()
    cash = peak = paid = incoming = late = 0
    for day, count in enumerate(counts,1):
        deposit = F(revenue * 317 * rate, 10000 * 100)
        cash += deposit
        incoming += deposit
        queue.extend([day] * count)
        while queue and cash >= award:
            queue.popleft()
            cash -= award
            paid += award
        late += sum(d == day for d in queue)
        peak = max(peak, len(queue) * award)
        assert cash + paid == incoming and cash >= 0
    assert paid + len(queue)*award == sum(counts)*award
    return int(incoming), sum(counts), late, peak, len(queue)*award

def scenarios():
    print('| Scenario | Rate | ARP inflow | Awards | Late awards | Peak unpaid gas | Closing unpaid gas |')
    print('|---|---:|---:|---:|---:|---:|---:|')
    for name,rate,counts,award,gross in [
        ('Previous comparison',1,[2]*30,1000,1000000),
        ('Steady',8,[2]*30,1000,1000000),
        ('Cluster on day 1',8,[60]+[0]*29,1000,1000000),
        ('Higher frequency',8,[3]*30,1000,1000000),
        ('Greater severity',8,[2]*30,1500,1000000),
        ('Revenue down 40%',8,[2]*30,1000,600000)]:
        vals=run(rate,counts,award,gross)
        print('|',name,'|',str(rate)+'%','|',' | '.join(f'{v:,}' for v in vals),'|')

if __name__ == '__main__':
    assert run(8,[2]*30,1000,1000000)==(76080,60,0,0,0)
    assert run(8,[60]+[0]*29,1000,1000000)==(76080,60,58,58000,0)
    scenarios()
