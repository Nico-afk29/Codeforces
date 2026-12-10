# Codeforces Problem: Chess
# Problem Link: https://codeforces.com/problemset/problem/38/B
rook = str(input()).upper()
horse = str(input()).upper()

columns = "ABCDEFGH"

default_list = []

attacking_rook = []
column = rook[0]
row = rook[1]
for i in range(8):
    attacking_rook.append(columns[i] + row)
    attacking_rook.append(column[0] + str(i + 1))

for coor in attacking_rook:
    default_list.append(coor)
default_list.remove(rook.upper())
default_list.remove(rook.upper())

def get_horse_pattern(coordinates: str):
    desplazamientos = [
        (-2, -1), (-2, 1),
        (-1, -2), (-1, 2),
        ( 1, -2), ( 1, 2),
        ( 2, -1), ( 2, 1)
    ]
    attacking = []

    column = columns.index(coordinates[0].upper())
    row = int(coordinates[1])

    for cm, lm in desplazamientos:
        new_column = column + cm
        new_row = row + lm

        if 0 <= new_column < 8 and 0 < new_row <= 8:
            attacked_square = columns[new_column] + str(new_row)
            attacking.append(attacked_square)
    return attacking

attacking_horse = get_horse_pattern(horse)

for coordinate in attacking_horse:
    if coordinate in default_list:
        pass
    else:
        default_list.append(coordinate)

count = 0
for row in range(8):
    for column in range(8):
        lista = default_list.copy()

        temp_coordinates = columns[column] + str(row + 1)

        attacking = get_horse_pattern(temp_coordinates)

        for coord in attacking:
            lista.append(coord)

        if (horse not in lista and horse != temp_coordinates) and (rook not in lista and rook != temp_coordinates) and (temp_coordinates not in lista):
            count += 1

print(count)
