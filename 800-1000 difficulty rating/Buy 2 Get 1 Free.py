"""
Problem: Buy 2 Get 1 Free (CodeChef)
Problem Code: SALE2
Difficulty: Beginner (500 - 1000)

Problem Statement:
There is a sale going on in Chefland. For every 2 items Chef pays for, he gets 
the third item for free. It is given that the cost of 1 item is X rupees. 
Find the minimum money required by Chef to buy at least N items.

Input Format:
- First line will contain T, number of test cases.
- Each test case contains a single line of input with two integers N and X.

Output Format:
- For each test case, output the minimum money required by Chef to buy at least N items.

Constraints:
- 1 <= T <= 1000
- 1 <= N, X <= 1000

Complexity:
- Time Complexity: O(T)
- Space Complexity: O(1)
"""

for i in range(int(input())):
    N,X=map(int,input().split())
    print((N-(N//3))*X)