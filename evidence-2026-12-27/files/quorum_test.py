from itertools import combinations
import json
N=set(range(7)); Q=list(map(set,combinations(N,5)))
results=[]
for f in range(4):
    total=bad=0
    for b in map(set,combinations(N,f)):
        for a,c in combinations(Q,2):
            total+=1
            bad+= (a&c)<=b
    results.append(dict(faults=f,configurations=total,conflicting_certificates_possible=bad))
partitions=[]
for k in range(8):
    partitions.append(dict(left=k,right=7-k,left_quorum=k>=5,right_quorum=7-k>=5))
out=dict(quorum_results=results,partitions=partitions,assumptions='Fixed seven authenticated witnesses; honest witnesses never sign conflicting values for the same proceeding and decision slot; no reconfiguration; signatures abstracted. Counts are exhaustive combinations, not probabilities.')
print(json.dumps(out,indent=2))
