"""
Problem: Average Permutation (CodeChef - AVGPERM)

Problem Statement:
You are given an integer N.
Find a permutation P = [P_1, P_2, ..., P_N] of the integers {1, 2, ..., N} such that 
the sum of averages of all consecutive triplets is minimized, i.e.:

    sum_{i=1}^{N-2} (P_i + P_{i+1} + P_{i+2}) / 3

is minimized. If multiple permutations are possible, print any of them.
"""


import sys

def solve():
    input=sys.stdin.read
    data=input().split()
    
    T=int(data[0])
    out=[]
    for i in range(1,T+1):
        N=int(data[i])
        
        if N==3:
            out.append("3 2 1")
        else:
            res=[N,N-2]
            for j in range(1,N-2):
                res.append(j)
            res.append(N-1)
            out.append(" ".join(map(str,res)))
    print("\n".join(out))
       
solve ()