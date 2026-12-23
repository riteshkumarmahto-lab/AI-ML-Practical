# Exp 26: Bias-Variance tradeoff - effect of model complexity (k in k-NN)
import random

random.seed(1)

def make_data(n):
    pts = []
    for _ in range(n):
        x = random.random()
        y = 1 if x > 0.5 else 0
        if random.random() < 0.15:          # 15% label noise
            y = 1 - y
        pts.append((x, y))
    return pts

train, test = make_data(100), make_data(100)

def predict(x, k):
    nearest = sorted(train, key=lambda p: abs(p[0] - x))[:k]
    return 1 if sum(y for _, y in nearest) * 2 > k else 0

def error(dataset, k):
    return sum(predict(x, k) != y for x, y in dataset) / len(dataset)

print(f"{'k':>4} {'Train error':>12} {'Test error':>11}   Comment")
for k, note in [(1, "complex: low bias, high variance (overfit)"), (5, ""), (15, "balanced"),
                (51, ""), (99, "too simple: high bias (underfit)")]:
    print(f"{k:>4} {error(train, k):>12.2f} {error(test, k):>11.2f}   {note}")
