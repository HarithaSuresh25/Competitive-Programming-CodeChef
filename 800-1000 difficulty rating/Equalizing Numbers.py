
"""
Problem: Equal Integers / Make A and B Equal (CodeChef)
Difficulty: Beginner (500 - 1000)

Problem Statement:
Chef has two integers A and B. In one operation he can choose any integer d, 
and make one of the following two moves:
1. Add d to A and subtract d from B.
2. Add d to B and subtract d from A.

Chef is allowed to make as many operations as he wants. Can he make A and B equal?

Input Format:
- First line will contain T, number of test cases.
- Each test case contains a single line of input with two integers A and B.

Output Format:
- For each test case, if Chef can make the two numbers equal print YES else print NO.
- Output is case insensitive.

Constraints:
- 1 <= T <= 1000
- 1 <= A, B <= 1000

Complexity:
- Time Complexity: O(T)
- Space Complexity: O(1)
"""

for i in range(int(input())):
    A,B=map(int,input().split())
    if ((A+B)%2):
        print("NO")
    else:
        print("YES")