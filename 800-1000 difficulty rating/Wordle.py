"""
Problem: Wordle (CodeChef - 500 to 1000 Rating)
Link: https://codechef.com

Problem Statement:
There is a hidden word S and a guess word T, both of length 5.
For the ith index:
- If S[i] == T[i], M[i] = 'G'
- Otherwise, M[i] = 'B'

Sample Input:
3
ABCDE
EDCBA
ROUND
RINGS
START
STUNT

Sample Output:
BBGBB
GBBBB
GGBBG
"""



for i in range(int(input())):
    S=str(input())
    T=str(input())
    for j in range(len(T)):
        if S[j]==T[j]:
            print("G",end='')
        else:
            print("B",end="")
    print()