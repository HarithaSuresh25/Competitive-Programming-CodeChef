"""
Description:
Zlatan and Ramos play a game on a binary string S of length N, with Zlatan
going first. In each turn, a player chooses an index i (1 <= i < N) where
S[i] != S[i + 1] and deletes both characters, reducing the string length by 2.
The first player unable to make a valid move loses. Determine the winner if both
players play optimally.

Approach:
- Every valid move removes two adjacent differing characters, meaning each
  turn deletes exactly one '0' and one '1'.
- Because the order of deletions does not change the total number of available
  pairs, the total number of moves is fixed at min(count('0'), count('1')).
- If the total number of moves is odd, Zlatan makes the final move and wins;
  otherwise, Ramos wins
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
        S=data[ind]
        ind+=1
        zeros=S.count('0')
        ones=N-zeros
        
        w=min(zeros,ones)
        
        if  w%2==0:
            print("Ramos")
        else:
            print("Zlatan")
