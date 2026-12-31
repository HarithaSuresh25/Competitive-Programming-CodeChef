"""
Problem: Mighty Friend (CodeChef - MTYFRI)

Motu and Tomu are playing a game on a sequence A of length N:
- Players alternate turns; Motu plays first.
- On each turn, the current player picks the element with the lowest index, adds its value to their score, and removes it from A.
- At the end of the game, Tomu wins if his score is strictly greater than Motu's score. Otherwise, Motu wins.

Before the game starts, Tomu can perform at most K swaps on the sequence A.
Determine if Tomu can win the game using at most K swaps.
"""

for _ in range(int(input())):
    N, K = map(int, input().split())
    A = list(map(int, input().split()))[:N]

   
    motu = A[0::2]
    tomu = A[1::2]

   
    motu.sort(reverse=True)
    tomu.sort()

    for i in range(min(K, len(motu), len(tomu))):
        if motu[i] > tomu[i]:
            motu[i], tomu[i] = tomu[i], motu[i]
        else:
            break

    if sum(tomu) > sum(motu):
        print("YES")
    else:
        print("NO")
