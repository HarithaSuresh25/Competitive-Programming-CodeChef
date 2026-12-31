"""
Problem: Hotel Bytelandia (CodeChef - HOTEL)

Problem Statement:
A holiday weekend is coming up, and Hotel Bytelandia needs to find out if it has 
enough rooms to accommodate all potential guests. A number of guests have made 
reservations. Each reservation consists of an arrival time, and a departure time. 
The hotel management has hired you to calculate the maximum number of guests that 
will be at the hotel simultaneously. Note that if one guest arrives at the same time 
another leaves, they are never considered to be at the hotel simultaneously.
"""

import sys

def hotel():
    data = sys.stdin.read().split()
    if not data:
        return
        
    T = int(data[0])
    idx = 1  # Tracks current position in data
    
    for a in range(T):
        S = int(data[idx])
        idx += 1
        
        arrival = []
        departure = []
        for i in range(S):
            arrival.append(int(data[idx + i]))
            departure.append(int(data[idx + S + i]))
        idx += 2 * S  # Move pointer past this test case's arrivals & departures
        
        out = []
        for j in range(S):
            out.append([arrival[j], departure[j]])
            
        event = []
        for arr, dep in out:
            event.append([arr, 1])
            event.append([dep, -1])
            
        event.sort()
        
        curr_guests = 0
        max_guests = 0
        for time, change in event:
            curr_guests += change
            if curr_guests > max_guests:
                max_guests = curr_guests
                
        print(max_guests)

hotel()
