"""
Problem: The Preparations (CodeChef)
Problem Code: SUPCHEF
Difficulty: Beginner (500 - 1000)

Problem Statement:
Chef has an exam which will start exactly M minutes from now. However, instead 
of preparing for his exam, Chef started watching Season-1 of Superchef. Season-1 
has N episodes, and the duration of each episode is K minutes.

Will Chef be able to finish watching Season-1 strictly before the exam starts?

Input Format:
- The first line contains an integer T denoting the number of test cases.
- The first and only line of each test case contains 3 space-separated integers M, N, and K.

Output Format:
- For each test case, output on one line YES if it is possible to finish Season-1 
  strictly before the exam starts, or NO if it is not possible to do so.
- Output is case insensitive.

Constraints:
- 1 <= T <= 10^4
- 1 <= M <= 10^9
- 1 <= N, K <= 10^4

Complexity:
- Time Complexity: O(T)
- Space Complexity: O(1)
"""


for i in range(int(input())):
    M, N, K = map(int, input().split())
    
    # Total watch time is N * K. Must be strictly less than M (< M).
    if N * K < M:
        print("YES")
    else:
        print("NO")
