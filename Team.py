# Codeforces Problem: Team
# Problem Link: https://codeforces.com/problemset/problem/231/A
times = int(input())

num_list = []
for i in range(1, times + 1, 1):
    list = []
    for j in range (1, 4, 1):
        num = int(input())
        list.append(num)
    num_list.append(list)

count = 0
for list in num_list:
    if list.count(1) >= 2:
        count += 1

print(count)
