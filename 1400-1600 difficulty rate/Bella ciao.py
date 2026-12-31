"""
Problem Statement:
Chef is planning a heist in the reserve bank of Chefland. They are planning to
hijack the bank for D days and print the money. The initial rate of printing
the currency is P dollars per day and they increase the production by Q dollars
after every interval of d days. For example, after d days the rate is P + Q
dollars per day, and after 2d days the rate is P + 2Q dollars per day, and so on.
Output the amount of money they will be able to print in the given period.
"""
# cook your dish here
import sys
data=sys.stdin.read().split()

T=int(data[0])
ind=1

for i in range(T):
    D=int(data[ind])
    money=0
    ind+=1
    d=int(data[ind])
    ind+=1
    P=int(data[ind])
    ind+=1
    Q=int(data[ind])
    ind+=1
    n=D//d
    rem=D%d
    print(d*((n*P)+(((n*(n-1))//2)*Q))+rem*(P+n*Q))
    