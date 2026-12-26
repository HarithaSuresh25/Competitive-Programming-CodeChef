"""Problem: Cars and Bikes (CodeChef)
Difficulty: Beginner (500 - 1000)

Problem Statement:
Chef opened a company which manufactures cars and bikes. Each car requires 4 tyres 
while each bike requires 2 tyres. Chef has a total of N tyres (N is even). He wants 
to manufacture the maximum number of cars from these tyres and then manufacture bikes 
from the remaining tyres. 

Chef's friend went to Chef to purchase a bike. If Chef's company has manufactured 
even a single bike, then Chef's friend will be able to purchase it. Determine whether 
he will be able to purchase the bike or not.

Input Format:
- The first line contains an integer T denoting the number of test cases.
- The first line of each test case contains an integer N denoting the number of tyres.

Output Format:
- For each test case, output YES or NO depending on whether Chef's friend will be 
  able to purchase the bike or not (case insensitive).

Constraints:
- 1 <= T <= 100
- 2 <= N <= 1000
- N is even
"""



for i in range(int(input())):
    N=int(input())
    if (N%4):
        print("YES")
    else:
        print("NO")
