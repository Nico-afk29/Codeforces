# Codeforces Problem: Spring
# Problem Link: https://codeforces.com/problemset/problem/2204/C
for _ in range(int(input())):
    a, b, c, d = map(int, input().split())
    A = B = C = 0

    i = 1
    while i <= d + 1:
        n = (i % a == 0) + (i % b == 0) + (i % c == 0)

        if i % a == 0 or i % a == a:
            A += 6 // n
        if i % b == 0 or i % b == b:
            B += 6 // n
        if i % c == 0 or i % c == c:
            C += 6 // n
        i += 1

    print(A, B, C)
