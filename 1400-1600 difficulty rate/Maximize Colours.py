"""
Problem Statement:
For the human eye, primary colours are red, green, and blue.
Combining 1 drop each of any two primary colours produces a new type of
secondary colour (red + green = yellow, green + blue = cyan, red + blue = magenta).

You have X, Y, and Z drops of red, green, and blue colours respectively.
Find the maximum total number of distinct colours (both primary and secondary)
you can have at any particular moment.

Note: You cannot mix a secondary colour with a primary or another secondary
colour to get a new type of colour.
"""


# cook your dish here
import sys
data=sys.stdin.read().split()
if data:
    T=int(data[0])
    ind=1
    
    for i in range(T):
        
        arr=[int(x) for x in data[ind:ind+3]]
        ind+=3
        colour=0
        a=b=c=0
        for i in range(3):
            if arr[i]>=1:
                colour+=1
                arr[i]-=1
            
        arr.sort(reverse=True)
        for j in range(3):
            if arr[0]>=1 and arr[1]>=1 and a==0:
                colour+=1
                arr[0]-=1
                arr[1]-=1
                a-=1
            if arr[0]>=1 and arr[2]>=1 and b==0:
                colour+=1
                arr[0]-=1
                arr[2]-=1
                b-=1
            if arr[1]>=1 and arr[2]>=1 and c==0:
                colour+=1
                arr[2]-=1
                arr[1]-=1
                c-=1
                
        print(colour)
        