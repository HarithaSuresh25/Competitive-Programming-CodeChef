"""
There are N students sharing a kitchen with a fixed schedule:
- The 1st student can cook from time `0` to `A[1]`.
- Each `i`-th student (`i > 1`) can cook from time `A[i-1]` to `A[i]`.

The `i`-th student needs `B[i]` units of time to finish cooking. Count how many students can finish cooking within their allotted time slot.
"""

for i in range(int(input())):
    N=int(input())
    A=list(map(int,input().split()))[:N]
    B=list(map(int,input().split()))[:N]
    s=k=0
    for j in range(N):
        if (B[j]<=(A[j]-k)) :
            s+=1
        k=A[j]
    print(s)
        