# Exp 27: Min-Max Scaling and Standardization of numerical data
import math

data = [18, 25, 32, 47, 51, 60, 72]       # e.g. ages

def min_max(values):
    lo, hi = min(values), max(values)
    return [(v - lo) / (hi - lo) for v in values]          # range 0 to 1

def standardize(values):
    mean = sum(values) / len(values)
    std = math.sqrt(sum((v - mean) ** 2 for v in values) / len(values))
    return [(v - mean) / std for v in values]               # mean 0, std 1

if __name__ == "__main__":
    mm, zs = min_max(data), standardize(data)
    print(f"{'Original':>9} {'Min-Max':>9} {'Z-score':>9}")
    for o, a, b in zip(data, mm, zs):
        print(f"{o:>9} {a:>9.3f} {b:>9.3f}")
    print("\nMin-Max range :", min(mm), "to", max(mm))
    print("Z-score mean  :", round(sum(zs) / len(zs), 6))
