"""MAHI recovery experiment. Run python MAHI_Recovery.py with NumPy.
Synthetic paired runs. Cycle 231 restores normal cost and incident rates.
Original v0.2.2 rule versus a proposed settlement limit, using realized revenue
and expense before collecting the supplemental charge. No policy adoption.
One cycle represents a day. No real transactions or security operations.
Demand does not respond to prices. No modeling of lost protection on default.
"""
import csv,math
import numpy as np

def simulate(seed=42,cycles=459,initial=10000,cap=1000000,failure=.001,compromise=.0002,immune=2.,bootstrap=40,human_deposit=0.,max_levy=.08,target_fraction=.85,limited=False):
    rng=np.random.default_rng(seed)
    # Array index is persistent simulation identity. 0 active, 1 failed, 2 contained.
    state=np.zeros(cap,np.int8); remaining=np.zeros(cap,np.int16)
    history=np.zeros(cap,np.int64); discipline=np.arange(cap,dtype=np.int32)%6
    cooldown=np.zeros(cap,np.int32); council=np.array([],dtype=np.int64)
    # Synthetic pre-existing work records, not evidence of real qualification.
    for d in range(6): history[d:6*bootstrap:6]=65536
    n=initial; reserve=np.zeros(4); rows=[]; carry=0.; total_fail=total_halt=total_recovered=0
    rates=np.array([.60,.08,.05,.27]); growth=2**(1/69)-1
    if not math.isfinite(human_deposit) or human_deposit < 0:
        raise ValueError("Expected a finite nonnegative human deposit")
    reserve = human_deposit * rates
    if not (0 <= max_levy <= 1 and 0 <= target_fraction <= 1):
        raise ValueError("Levy cap and target must be fractions between 0 and 1")
    target = reserve[3]*target_fraction
    for day in range(1,cycles+1):
        if day==231:
            failure,compromise,immune=.001,.0002,2.
        if (day-1)%7==0:
            cooldown[council]=day+69; council=np.array([],dtype=np.int64)
        # Recovery is paid before progress; no unfunded countdown.
        active=np.flatnonzero(state[:n]==0)
        draw=rng.random(len(active)); failed=active[draw<failure]; halted=active[(draw>=failure)&(draw<failure+compromise)]
        state[failed]=1; remaining[failed]=3; state[halted]=2; remaining[halted]=5
        total_fail+=len(failed); total_halt+=len(halted)
        # Unavailable representatives lose simulated credentials; cooldown starts now.
        removed=council[state[council]!=0]; cooldown[removed]=day+69; council=council[state[council]==0]
        # Random appointment is explicitly a proxy, not a collective election.
        for d in range(6):
            need=3-int(np.sum(discipline[council]==d))
            if need:
                pool=np.flatnonzero((state[:n]==0)&(history[:n]>=65536)&(discipline[:n]==d)&(cooldown[:n]<=day))
                pool=np.setdiff1d(pool,council,assume_unique=True)
                if len(pool)>=need: council=np.append(council,rng.choice(pool,need,replace=False))
        productive=np.flatnonzero(state[:n]==0); productive=np.setdiff1d(productive,council,assume_unique=True)
        tasks=rng.poisson(10,len(productive)); income=float(tasks.sum()); costs=np.array([income*.5,n*.4+len(council),0.,n*immune])
        opening = float(reserve[3])
        window = rows[-7:]
        levy = 0.
        if window and max_levy:
            base = sum(r['revenue'] for r in window)
            need = sum(r['immune_required'] for r in window)
            forecast = (need - rates[3]*base)/len(window)
            correction = (target-opening)/14
            levy = min(max_levy, max(0., (forecast+correction)*len(window)/base)) if base else max_levy
        extra = round(levy*income, 2)
        if limited:
            # Collect at most the current gap after the base contribution.
            gap = max(0., costs[3]-income*rates[3])
            extra = min(extra, math.floor(gap*100+1e-6)/100)
            levy = extra/income if income else 0.
        reserve+=income*rates
        reserve[3]+=extra
        # Pay work, infrastructure and immune obligations; record any shortfall.
        unmet=np.maximum(costs-reserve,0); reserve-=np.minimum(costs,reserve)
        reserve[3]=round(float(reserve[3]), 8)
        unmet[3]=round(float(unmet[3]), 8)
        if unmet[0]==0: history[productive]+=tasks
        # Recovery budget: ordinary failures and contained agents cost 2 gas/day.
        waiting=np.flatnonzero(state[:n]!=0); affordable=min(len(waiting),int(reserve[2]//2)); funded=waiting[:affordable]
        reserve[2]-=2*affordable; remaining[funded]-=1
        restored=funded[remaining[funded]==0]; state[restored]=0; total_recovered+=len(restored)
        unmet[2]=2*(len(waiting)-affordable)
        qualified=int(np.count_nonzero(history[:n]>=65536)); available=int(np.count_nonzero(state[:n]==0))
        healthy=bool(np.all(unmet<1e-8) and len(council)==18 and available/n>=.98)
        # Admission costs 1 gas per new agent from infrastructure (synthetic assumption).
        carry=carry+n*growth if healthy else 0.; proposed=min(cap-n,int(carry)) if healthy else 0
        admitted=min(proposed,int(reserve[1]//1)); carry=carry-int(carry) if healthy else 0.
        reserve[1]-=admitted; before=n; n+=admitted
        assert np.all(reserve>=-1e-7) and len(np.unique(council))==len(council)
        assert n<=cap and total_fail+total_halt-total_recovered==np.count_nonzero(state[:n])
        rows.append(dict(cycle=day,
            human_deposit=human_deposit if day==1 else 0.,
            immune_deposit=human_deposit*rates[3] if day==1 else 0.,
            immune_target=target, levy_percent=round(100*levy,8),
            additional_tax=extra, total_billed=income+extra,
            immune_opening=opening, immune_from_work=round(income*rates[3],2),
            immune_required=costs[3], immune_unfunded=unmet[3],
            population=n,productive=len(productive),qualified=qualified,council=len(council),failures=len(failed),containments=len(halted),restored=len(restored),unavailable=int(np.count_nonzero(state[:n])),admitted=admitted,healthy=int(healthy),revenue=income,work_reserve=reserve[0],infra_reserve=reserve[1],recovery_reserve=reserve[2],immune_reserve=reserve[3],unmet=float(unmet.sum()),total_failures=total_fail,total_containments=total_halt,total_restored=total_recovered))
    return rows


def save(name,rows):
    with open(name,'w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

if __name__=='__main__':
    summary=[]
    for seed in [42,0,1,2,3,4]:
        args=dict(seed=seed,cap=10000,human_deposit=9000000,immune=3.,failure=.02,compromise=.005)
        original=simulate(**args)
        limited=simulate(**args,limited=True)
        assert all(a['revenue']==b['revenue'] for a,b in zip(original,limited))
        if seed==42:
            save('MAHI_Recovery_cycles.csv',[dict(cycle=a['cycle'],phase='stress' if a['cycle']<=230 else 'recovery',
                base_immune_gas=a['immune_from_work'],cost=a['immune_required'],
                original_pct=a['levy_percent'],original_tax=a['additional_tax'],original_reserve=a['immune_reserve'],
                limited_pct=b['levy_percent'],limited_tax=b['additional_tax'],limited_reserve=b['immune_reserve'])
                for a,b in zip(original,limited)])
        for name,rows in [('v0.2.2',original),('settlement_limit',limited)]:
            recovery=rows[230:]
            assert all(i['immune_from_work']>=i['immune_required'] for i in recovery)
            assert all(abs(i['immune_opening']+i['immune_from_work']+i['additional_tax']-i['immune_required']-i['immune_reserve'])<1e-5 for i in rows)
            assert rows[229]['additional_tax']>0
            taxed=[i for i in recovery if i['additional_tax']>0]
            if name=='settlement_limit': assert not taxed
            summary.append(dict(seed=seed,rule=name,first_sustained_zero=max([i['cycle'] for i in taxed]+[230])+1,
                taxed_recovery_cycles=len(taxed),recovery_tax=round(sum(i['additional_tax'] for i in taxed),2),
                final_immune_reserve=rows[-1]['immune_reserve'],unfunded=sum(i['immune_unfunded'] for i in rows)))
    save('MAHI_Recovery_summary.csv',summary)
