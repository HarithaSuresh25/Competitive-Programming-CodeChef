""" Best of N Sets

Sonu and Titu play a "best of N sets" tennis match (N is odd). The match stops the moment one player has won enough sets that the other can no longer win.

Given the final score (X, Y), where X is the number of sets won by Sonu and Y is the number of sets won by Titu (X ≠ Y), find the value of N.
"""

for i in range(int(input())):
    X,Y=map(int,input().split())
    print((2*max(X,Y))-1)