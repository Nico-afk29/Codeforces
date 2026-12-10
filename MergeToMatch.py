# Codeforces Problem: Merge to Match
# Problem Link: https://codeforces.com/problemset/problem/2248/B
for _ in range(int(input())):
    n, m = map(int, input().split())

    arrayN = list(map(int, input().split()))
    arrayM = list(map(int, input().split()))
    possible = True

    arrayN = sorted(arrayN)
    arrayM = sorted(arrayM)

    if n >= 2*m:
        for i in range(m):
            if arrayM[i] >= arrayN[i]:
                if arrayM[i] <= arrayN[n - m + i]:
                    pass
                else:
                    possible = False
                    break
            else:
                possible = False
                break
    else:
        possible = False

    if possible:
        print("YES")
    else:
        print("NO")
