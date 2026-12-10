# Codeforces Problem: Find Color
# Problem Link: https://codeforces.com/problemset/problem/40/A
import math
X, Y = map(int, input().split())

distance = math.sqrt(X**2 + Y**2)
ring = math.ceil(distance)
maxi = max(abs(X), abs(Y))
print(ring, distance, maxi)

if distance == maxi or distance == ring:
    print("black")
elif X > 0 and Y > 0 or Y < 0 and X < 0:
    if ring % 2 == 0:
        print("white")
    else:
        print("black")
else:
    if ring % 2 == 0:
        print("black")
    else:
        print("white")
