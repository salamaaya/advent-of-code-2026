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
        vert = 0
        while i + vert < rows and j - vert >= 0:
            horz = 1
            while i + vert + horz < rows and j + horz < cols:
                top = forest[i][j]
                right = forest[i + vert][j + horz]
                left = forest[i + horz][j - vert]
                bottom = forest[i + vert + horz][j + horz - vert]
                if top == right == left == bottom == '#':
                    num_squares += 1

                horz += 1
            vert += 1

        j += 1

    i += 1
    j = 0

print(num_squares)
file.close()

