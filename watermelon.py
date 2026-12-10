# Codeforces Problem: Watermelon
# Problem Link: https://codeforces.com/problemset/problem/4/A
from decimal import Decimal

weight = int(input())

if weight % 2 == 0 and weight > 2:
    print("YES")
else:
    print("NO")
