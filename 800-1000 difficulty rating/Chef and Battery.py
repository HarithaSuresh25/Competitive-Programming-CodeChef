"""
Chef's phone has a battery level of N percent (0 ≤ N ≤ 100). Each minute:
- If charging, the battery level increases by 2%.
- Otherwise, the battery level decreases by 3%.

Find the minimum time (in minutes) required for the battery level to reach exactly 50%, ensuring the battery always stays between 0% and 100%.

"""


for i in range(int(input())):
    N=int(input())
    if N>50:
        print(((N-50)//3)+(((N-50)%3)*2))
    else:
        print(((50-N)//2)+(3*((50-N)%2)))