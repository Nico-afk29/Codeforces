# Codeforces Problem: Infinite Sequence
# Problem Link: https://codeforces.com/problemset/problem/622/A
pos = int(input())

con = True
count = 0
ant = 0
i = 0
while con:
    count += i + 1
    if count >= pos:
        print(pos - ant)
        con = False
    else:
        ant = count
    i += 1
