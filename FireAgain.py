# Codeforces Problem: Fire Again
# Problem Link: https://codeforces.com/problemset/problem/35/C
N, M = map(int, input().split())
burning_trees = int(input())
nums = list(map(int, input().split()))

coords = []
for k in range(burning_trees):
    coords.append([nums[2 * k], nums[2 * k + 1]])

mayor_distancia = -1
biggest_cost_coord = ""
for i in range(1, N + 1):
    for j in range(1, M + 1):

        menor = 10000000000000
        for c in coords:
            xCost = abs(c[0] - i)
            yCost = abs(c[1] - j)
            if xCost + yCost < menor:
                menor = xCost + yCost

        if menor > mayor_distancia:
            mayor_distancia = menor
            biggest_cost_coord = str(i) + " " + str(j)

print(biggest_cost_coord)
