"""
Description:
Given an array A of N positive integers and a constant K, you can choose two
distinct indices i and j such that A[i] + A[j] <= K and remove either A[i]
or A[j] from A. Determine whether it is possible to reduce the array to a
single element using any number of operations.

Approach:
- If N == 1, the array already consists of one element ("YES").
- For N >= 2, reducing the array to one element requires deleting N - 1
  elements. Consider the largest element max(A):
  * To delete max(A), its best possible partner is min(A), requiring
    min(A) + max(A) <= K.
  * Even if max(A) is the final surviving element, it must still pair with
    the last remaining element to remove it, which again requires
    min(A) + max(A) <= K.
- Conversely, if min(A) + max(A) <= K, min(A) can pair with every other
  element in the array to delete all N - 1 of them, leaving [min(A)] ("YES").
  """


  # cook your dish here
import sys
data=sys.stdin.read().split()
if data:
    T=int(data[0])
    ind=1
    out=[]
    for i in range(T):
        N=int(data[ind])
        ind+=1
        K=int(data[ind])
        ind+=1
        arr=[int(x) for x in data[ind:ind+N]]
        ind+=N
        
        if N==1 or max(arr)+min(arr)<=K:
            out.append("YES")
        else:
            out.append("NO")
            
    print("\n".join(out))