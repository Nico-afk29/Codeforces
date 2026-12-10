# Codeforces Problem: IQ test
# Problem Link: https://codeforces.com/problemset/problem/25/A
num = int(input())
list_num = list(map(int, input().split()))
even = []
odd = []
for i in list_num:
    if i % 2 == 0:
        even.append(i)
    else:
        odd.append(i)

if len(even) > len(odd):
    for j in odd:
        print(list_num.index(j) + 1)
else:
    for j in even:
        print(list_num.index(j) + 1)
