# Codeforces Problem: Make Equal Again
# Problem Link: https://codeforces.com/problemset/problem/1931/C
for _ in range(int(input())):
    length = int(input())
    array = list(map(int, input().split()))

    pre = 0
    while pre < length and array[pre] == array[0]:
        pre += 1

    suf = 0
    while suf < length and array[length - 1 - suf] == array[-1]:
        suf += 1

    if array[0] == array[-1]:
        print(max(0, length - suf - pre))
    else:
        print(length - max(pre, suf))
