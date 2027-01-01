"""
Problem Statement:
Chef has an array A of length N. He defines the alternating sum of the array as:
    S = |A_1| - |A_2| + |A_3| - |A_4| + ... + (-1)^(N-1) * |A_N|

Chef is allowed to perform the following operation on the array at most once:
Choose two indices i and j (1 <= i < j <= N) and swap the elements A_i and A_j.

Find the maximum alternating sum Chef can achieve by performing the operation at most once.
"""


# cook your dish here
import sys
data=sys.stdin.read().split()
if data:
    T=int(data[0])
    ind=1
    for i in range(T):
        N=int(data[ind])
        ind+=1
        arr=[abs(int(x)) for x in data[ind:ind+N]]
        ind+=N
        mini=arr[0]
        minin=0
        maxi=arr[1]
        maxin=1
        for j in range(0,N,2):
            if arr[j]<mini:
                mini=arr[j]
                minin=j
            if j+1<N:
                if arr[j+1]>maxi:
                    maxi=arr[j+1]
                    maxin=j+1
                    
        if maxi>mini:
            arr[maxin],arr[minin]=arr[minin],arr[maxin]
        s=0   
        for k in range(N):
            if k%2==0:
                s+=arr[k]
            else:
                s-=arr[k]
                
        print(s)
                