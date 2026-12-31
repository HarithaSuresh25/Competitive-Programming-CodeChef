"""
Problem: Array Halves (CodeChef)
Difficulty: ~1200-1400

Problem Statement:
Chef has a permutation P of length 2*N. He can perform the following operation on P:
Select an index i (1 <= i < 2*N) and swap P[i] and P[i+1].

Chef calls the permutation P "good" if the maximum element of the first half of P
is strictly less than the minimum element of the second half of P:
    max(P[1..N]) < min(P[N+1..2N])

Find the minimum number of operations Chef needs to apply to make P good.
"""


# cook your dish here
import sys

def solve():
    data=sys.stdin.read().split()
    out=[]
    if not data:
        return
    T=int(data[0])
    ind=1
    for i in range (T):
        N=int(data[ind])
        ind+=1
        largecount=K=0
        for j in range(2*N):
            val=int(data[ind])
            ind+=1
            if val>N:
                largecount+=1
            else:
                K+=largecount
            
        out.append(str(K))
    sys.stdout.write("\n".join(out)+"\n")
solve()
        
    
        
       
        
        
        
        