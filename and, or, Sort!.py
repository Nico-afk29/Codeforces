# Codeforces Problem: AND, OR, Sort!
# Problem Link: https://codeforces.com/problemset/problem/2266/C
for _ in range(int(input())):
    length = int(input())
    string = str(input())

    if string[0] == "1":
        print(string.count("0"))
    else:
        costo = string.count("0")
        mejor = length
        for c in string:
            if c == "1":
                costo -= 1
            else:
                costo += 1
            mejor = min(mejor, costo)

        print(mejor)
