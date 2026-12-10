# Codeforces Problem: Password
# Problem Link: https://codeforces.com/problemset/problem/1743/A
for _ in range(int(input())):
    amount_not_used = int(input())
    not_used = list(map(int, input().split()))
    combinations = 0

    i = 0
    while i < (10 - len(not_used)):
        for j in range(10):
            if j in not_used:
                continue

            not_used.append(j)

            for k in range(10):
                if k in not_used:
                    continue

                combinations += 6

            i += 1

    print(combinations)
