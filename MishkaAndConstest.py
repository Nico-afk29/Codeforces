# Codeforces Problem: Mishka and Contest
# Problem Link: https://codeforces.com/problemset/problem/999/A
n, skill = map(int, input().split())
list_exercises = list(map(int, input().split()))

count = 0
for i in range(n):
    if list_exercises[i] <= skill:
        count += 1
        list_exercises.pop(i)
    else:
        break
if count - 1 != len(list_exercises):
    for i in range(-1, -(len(list_exercises)), -1):
        print(i)
        if list_exercises[i] <= skill:
            count += 1
        else:
            break

print(count)
