file = open("input.txt", "r")
ids = {} 
for line in file:
    i = int(line.strip())
    if i in ids:
        ids[i] += 1
    else:
        ids[i] = 1

top_three = list(dict(sorted(ids.items(), key=lambda item: item[1], reverse=False)).keys())[:3]

res = 1

for i in top_three:
    res *= i

print(res)

file.close()
