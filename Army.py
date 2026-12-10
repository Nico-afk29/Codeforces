# Codeforces Problem: Army
# Problem Link: https://codeforces.com/problemset/problem/38/A
ranks = int(input())
years = list(map(int, input().split()))
initial, end = map(int, input().split())

years_remaining = 0
for i in range(end - initial):
    years_remaining += years[i + (initial - 1)]
print(years_remaining)
