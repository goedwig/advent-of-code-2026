from collections import Counter

with open("./input.txt") as f:
    ids = list(map(int, f.read().split()))

counts = Counter(ids).most_common()

res1 = 1
for val, _ in counts[:3]:
    res1 *= val

print(res1)

res2 = 1
for val, _ in counts[-3:]:
    res2 *= val

print(res2)
