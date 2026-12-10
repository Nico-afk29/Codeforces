# Codeforces Problem: Annoying the Ghost
# Problem Link: https://codeforces.com/problemset/problem/2237/B
for _ in range(int(input())):
    num = int(input())
    iline = list(map(int, input().split()))
    lline = list(map(int, input().split()))
    costo = 0
    posible = True

    for i in range(num):
        for j in range(len(iline)):
            if lline[i] >= iline[j]:
                costo += j
                iline.pop(j)
                break
            else:
                posible = False
                break

    if posible:
        print(costo)
    else:
        print(-1)
