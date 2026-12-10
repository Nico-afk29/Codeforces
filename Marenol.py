# Codeforces Problem: Marenol (easy version)
# Problem Link: https://codeforces.com/problemset/problem/2254/C1
for _ in range(int(input())):
    n = int(input())
    Astring = str(input())
    Bstring = str(input())
    con = True

    pares_iguales = Astring[0::2].count("1") == Bstring[0::2].count("1")
    impares_iguales = Astring[1::2].count("1") == Bstring[1::2].count("1")

    if pares_iguales and impares_iguales:
        print("YES")
    else:
        print("NO")
