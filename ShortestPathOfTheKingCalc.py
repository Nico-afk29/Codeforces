# Codeforces Problem: Shortest Path of the King
# Problem Link: https://codeforces.com/problemset/problem/3/A
column = "ABCDEFGH"

initial = input().upper()
target = input().upper()

diff_y_index = int(initial[1]) - int(target[1])
diff_x_index = column.index(initial[0]) - column.index(target[0])

total = max(abs(diff_y_index), abs(diff_x_index))

print(total)

for i in range(total):
    move = ""
    if diff_x_index > 0:
        move += "L"
    elif diff_x_index < 0:
        move += "R"

    if diff_y_index > 0:
        move += "D"
    elif diff_y_index < 0:
        move += "U"
    print(move)
