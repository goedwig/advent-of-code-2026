with open("input.txt") as f:
    barcodes = [list(l) for l in f.read().split()]

def solve(barcodes):
    total_instructions = 0
    for barcode in barcodes:
        for n in range(1, len(barcode) + 1):
            parts = [barcode[i: i + n] for i in range(0, len(barcode), n)]
            parts[-1] += ["?"] * (n - len(parts[-1]))
            for m in range(n):
                candidates = set(part[m] for part in parts if part[m] != "?")
                if len(candidates) > 1:
                    break
            else:
                total_instructions += n
                break
    return total_instructions

print(solve(barcodes))
print(solve([[bb for b in barcodes for bb in b]]))
