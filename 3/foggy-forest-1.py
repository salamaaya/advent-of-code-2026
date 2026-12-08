file = open("input.txt", "r")

forest = []

for line in file:
    row = str(line.split()[0])
    forest += [list(row)]

i, j = 0, 0
rows, cols = len(forest), len(forest[0])
num_squares = 0

while i < rows:
    while j < cols:
        square_len = 1
        while i + square_len < rows and j + square_len < cols:
            (top_left, top_right, bottom_left, bottom_right) = (forest[i][j], forest[i][j + square_len], forest[i + square_len][j], forest[i + square_len][j + square_len])
            if top_left == top_right == bottom_left == bottom_right == '#':
                num_squares += 1

            square_len += 1

        j += 1

    i += 1
    j = 0

print(num_squares)
file.close()
