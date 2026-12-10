# Codeforces Problem: Queue at the School
# Problem Link: https://codeforces.com/problemset/problem/266/B
total, times = map(int, input().split())
queue = list(input())

for i in range(times):
    i = 0
    while i < total - 1:
        if queue[i] == "B" and queue[i + 1] == "G":
            queue[i] = "G"
            queue[i + 1] = "B"
            i += 2
        else:
            i += 1
print(queue)
