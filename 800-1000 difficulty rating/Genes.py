"""
Problem: Genes (CodeChef)
Problem Code: GENE01
Difficulty: Beginner (500 - 1000)

Problem Statement:
People in Chefland have three different eye colors, namely brown, blue, and green. 
Green is the rarest of the eye colors whereas brown is most common.

The eye color of the child of two people is most likely to be the most common 
eye color between them.

You are given two characters denoting the eye colors of two people in Chefland. 
The character R denotes bRown color, B denotes Blue color, and G denotes Green color.

Determine the most likely eye color of their child. (Print R, B or G denoting 
bRown, Blue or Green respectively).

Input Format:
- The first (and only) line of input contains two space-separated characters, 
  the eye colors of the parents.

Output Format:
- Print a single character denoting the most likely eye color of the child 
  (R, B, or G).

Constraints:
- The input contains two space-separated characters.
- Each character in the input is one among {'R', 'B', 'G'}.

Complexity:
- Time Complexity: O(1)
- Space Complexity: O(1)
"""


A,B=input().split()

if A=="R" or B=="R":
    print("R")
elif A=="B" or B=="B":
    print("B")
else:
    print("G")