# Codeforces Problem: Maximum Strength
# Problem Link: https://codeforces.com/problemset/problem/1834/B
for _ in range(int(input())):
    material1, material2 = map(str, input().split())
    sum = 0
    for i in range(len(material2)):
        if material2[i].isdigit():
            if material1[i].isdigit():
                temp = int(material2[i]) - int(material1[i])
                if temp < 0:
                    sum += temp * -1
                else:
                    sum += temp
            else:
                sum += int(material2)
    print(sum)
