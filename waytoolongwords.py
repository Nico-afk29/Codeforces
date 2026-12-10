# Codeforces Problem: Way Too Long Words
# Problem Link: https://codeforces.com/problemset/problem/71/A
times = int(input())

num_list = []
for i in range(1, times + 1, 1):
    word = str(input())
    num_list.append(word)

for word in num_list:
    leen = len(word)
    if leen > 10:
        print(word[0] + str(leen - 2) + word[leen - 1])
    else:
        print(word)
