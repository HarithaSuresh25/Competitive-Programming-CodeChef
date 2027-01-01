"""
Problem Statement:
Rayne Wooney has been one of the top players for his football club for the last
few years. Unfortunately, he got injured during a game a few months back and has
been out of play ever since.

To prove his fitness to the coach and manager, Rayne has played N practice
matches in chronological order. He wants to show them the stats of any 2 practice
games (match i and match j, where j > i) to demonstrate improvement.
Improvement is measured as the positive goal difference (g_j - g_i > 0).

Find the maximum goal difference Rayne can show. If he has not improved over
time (all differences <= 0) or does not have at least 2 matches, output "UNFIT".
"""


# cook your dish here
import sys
def solve():
    data=sys.stdin.read().split()
    if data:
        T=int(data[0])
        ind=1
        out=[]
        for i in range(T):
            N=int(data[ind])
            ind+=1
            arr=[int(x) for x in data[ind:ind+N]]
            ind+=N
            maxdif=-1
            mindif=arr[0]
            for i in range(1,N):
                if arr[i]-mindif>maxdif:
                    maxdif=arr[i]-mindif
                if arr[i]<mindif:
                    mindif=arr[i]
            if maxdif>0:
                out.append(str(maxdif))
            else:
                out.append("UNFIT")
        print("\n".join(out))
        
solve()