"""
Bearland has infinitely many cities numbered starting from 1, with bidirectional roads connecting:
- Every odd-even pair `(2*i + 1, 2*i + 2)` for all `i ≥ 0` (i.e., `1-2`, `3-4`, `5-6`, ...).
- Every two consecutive odd cities (`1-3`, `3-5`, `5-7`, ...).
- Every two consecutive even cities (`2-4`, `4-6`, `6-8`, ...).

Given Q queries with two distinct cities `a` and `b` (`1 ≤ a, b ≤ 10^9`), determine whether a direct road exists between them.
"""
Q=int(input())
for i in range(Q):
    a,b=map(int,input().split())
    if   (abs((a-b)==2)) or ((not((a+b-3)%4)) and ((abs(a-b))==1)) :
        print("YES")

    else:
        print("NO")