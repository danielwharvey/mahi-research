"""MAHI MSE v0.1: deterministic aggregate economic scenario, not live agents."""
import argparse, csv, math

def simulate(initial=10000, cap=1000000, cycles=459, revenue=10., work=5., infra=.4, recovery=.2, immune=2., duty=1., qualified_fraction=.02, min_reserve=0.):
    rates=(.60,.08,.05,.27)
    reserves=[0.,0.,0.,0.]; n=initial; rows=[]
    for cycle in range(cycles+1):
        qualified=int(n*qualified_fraction)
        staffed=qualified>=198
        active=18 if staffed else 0
        income=(n-active)*revenue
        costs=[(n-active)*work,n*infra+active*duty,n*recovery,n*immune]
        balances=[income*r-c for r,c in zip(rates,costs)]
        feasible=staffed and all(a+b>=min_reserve for a,b in zip(reserves,balances))
        # Deficits are reported as unmet obligations, not borrowed from other funds.
        unmet=[max(0.,-a-b) for a,b in zip(reserves,balances)]
        reserves=[max(0.,a+b) for a,b in zip(reserves,balances)]
        target=min(cap,math.floor(initial*2**((cycle+1)/69)))
        # No catch-up surge: growth bounded by next cycle's proportional target.
        admitted=min(cap-n,max(0,math.floor(n*(2**(1/69)-1)))) if feasible else 0
        rows.append(dict(cycle=cycle,population=n,qualified_proxy=qualified,cac_staffed_proxy=staffed,revenue=income,work_balance=balances[0],infra_balance=balances[1],recovery_balance=balances[2],immune_balance=balances[3],infra_reserve=reserves[1],recovery_reserve=reserves[2],immune_reserve=reserves[3],unmet=sum(unmet),admitted_next=admitted,ideal_next=target))
        n+=admitted
    return rows

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for name,default in [('initial',10000),('cap',1000000),('cycles',459),('revenue',10.),('work',5.),('infra',.4),('recovery',.2),('immune',2.),('duty',1.),('qualified_fraction',.02),('min_reserve',0.)]:
        p.add_argument('--'+name.replace('_','-'),type=type(default),default=default)
    p.add_argument('--output',default='mahi_results.csv'); args=vars(p.parse_args()); output=args.pop('output')
    if args['initial']<1 or args['cap']<args['initial'] or args['cycles']<0 or not 0<=args['qualified_fraction']<=1 or any(args[k]<0 for k in ('revenue','work','infra','recovery','immune','duty','min_reserve')): p.error('Invalid scenario parameters')
    rows=simulate(**args)
    with open(output,'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
    print(rows[0]);print(rows[-1])
