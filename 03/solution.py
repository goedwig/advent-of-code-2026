with open("./input.txt") as f:
    tree_map = f.read().split()

rows, cols = len(tree_map), len(tree_map[0])

# part 1
squares = 0
for i1 in range(rows):
    for j1 in range(cols):
        if tree_map[i1][j1] != "#":
            continue
        delta = 1
        while True:
            vertices = [(i1 + delta, j1), (i1, j1 + delta), (i1 + delta, j1 + delta)]
            if i1 + delta >= rows or j1 + delta >= cols:
                break
            if all(tree_map[i][j] == "#" for i, j in vertices):
                squares += 1
            delta += 1

print(squares)

# part 2
trees = []
for i in range(rows):
    for j in range(cols):
        if tree_map[i][j] == "#":
            trees.append((i, j))

squares = set()
for t1 in range(len(trees) - 3):
    i1, j1 = trees[t1]
    for t2 in range(t1 + 1, len(trees) - 2):
        i2, j2 = trees[t2]
        d12 = (((i2 - i1) ** 2) + ((j2 - j1) ** 2)) ** 0.5
        for t3 in range(t2 + 1, len(trees) - 1):
            i3, j3 = trees[t3]
            d13 = (((i3 - i1) ** 2) + ((j3 - j1) ** 2)) ** 0.5
            if d13 != d12:
                continue
            for t4 in range(t3 + 1, len(trees)):
                i4, j4 = trees[t4]
                d34 = (((i4 - i3) ** 2) + ((j4 - j3) ** 2)) ** 0.5
                d24 = (((i4 - i2) ** 2) + ((j4 - j2) ** 2)) ** 0.5
                if d12 == d13 == d34 == d24:
                    d14 = (((i4 - i1) ** 2) + ((j4 - j1) ** 2)) ** 0.5
                    d23 = (((i3 - i2) ** 2) + ((j3 - j2) ** 2)) ** 0.5
                    if d14 == d23:
                        squares.add((trees[t1], trees[t2], trees[t3], trees[t4]))

print(len(squares))
