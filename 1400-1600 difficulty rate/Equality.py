"""
Problem Statement:
You are given a system of N linear equations of the following form:
    x2 + x3 + ... + xN = a1
    x1 + x3 + ... + xN = a2
    ...
    x1 + x2 + ... + x(N-1) = aN

In other words, the i-th equation consists of the sum of all variables x1, ..., xN
except xi on the left-hand side, and the constant ai on the right-hand side.
Find the unique sequence of integers x1, x2, ..., xN that satisfies all equations.

Constraints:
- 1 <= T <= 25000
- 2 <= N <= 50000
- 1 <= ai <= 5 * 10^12
- 1 <= xi <= 10^8
- Sum of N across all test cases <= 50000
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
            a=[int(x) for x in data[ind:ind+N]]
            ind+=N
            total_x=sum(a)//(N-1)
            valx=[str(total_x-val) for val in a]
            out.append(" ".join(valx))
        print("\n".join(out))
                
solve()