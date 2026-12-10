# Codeforces Problem: Shortest Path of the King
# Problem Link: https://codeforces.com/problemset/problem/3/A
column = "ABCDEFGH"

initial = input().upper()
target = input().upper()
con = True
moves = []
while con:
    if initial == target:
        con = False
    else:
        move = ""
        if column.index(initial[0]) > column.index(target[0]):
            move += "L"
            initial = column[column.index(initial[0]) - 1] + initial[1]
        elif column.index(initial[0]) < column.index(target[0]):
            move += "R"
            initial = column[column.index(initial[0]) + 1] + initial[1]
        if int(initial[1]) > int(target[1]):
            move += "D"
            initial = initial[0] + str(int(initial[1]) - 1)
        elif int(initial[1]) < int(target[1]):
            move += "U"
            initial = initial[0] + str(int(initial[1]) + 1)
        moves.append(move)

print(len(moves))

for i in moves:
    print(i)
