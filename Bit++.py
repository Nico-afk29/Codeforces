# Codeforces Problem: Bit++
# Problem Link: https://codeforces.com/problemset/problem/282/A
lines = int(input())
X = 0

for i in range(lines):
    statement = str(input())
    if statement[0] == "X" and statement[1] == statement[2] or statement[2] == "X" and statement[0] == statement[1]:
        if statement[1] == "-":
            X -= 1
        elif statement[1] == "+":
            X += 1
print(X)
