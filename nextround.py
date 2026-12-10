# Codeforces Problem: Next Round
# Problem Link: https://codeforces.com/problemset/problem/158/A
times, finishers = map(int, input().split())
count = 0
scores = list(map(int, input().split()))

for i in range(times):
    if scores[i] == 0:
        break

    if i <= finishers - 1:
        count += 1
    else:
        if scores[i] == scores[i - 1]:
            count += 1
        else:
            break
print(count)
