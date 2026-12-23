# Exp 22: Predict weather from humidity and temperature (probabilistic model)
from collections import Counter

# (Temperature, Humidity) -> Weather
data = [
    (("Hot","High"),"Rain"),    (("Hot","Normal"),"Sunny"), (("Mild","High"),"Rain"),
    (("Cool","High"),"Rain"),   (("Cool","Normal"),"Sunny"),(("Mild","Normal"),"Sunny"),
    (("Hot","High"),"Sunny"),   (("Cool","High"),"Rain"),   (("Mild","High"),"Rain"),
    (("Hot","Normal"),"Sunny"),
]
values = [sorted({f[i] for f, _ in data}) for i in range(2)]

def predict(x):
    labels = Counter(y for _, y in data)
    probs = {}
    for c, n_c in labels.items():
        p = n_c / len(data)
        for i, v in enumerate(x):                                # Laplace smoothing (+1)
            p *= (sum(1 for f, y in data if y == c and f[i] == v) + 1) / (n_c + len(values[i]))
        probs[c] = p
    total = sum(probs.values())
    return {c: p / total for c, p in probs.items()}

if __name__ == "__main__":
    for obs in [("Hot", "High"), ("Cool", "Normal"), ("Mild", "High")]:
        post = predict(obs)
        best = max(post, key=post.get)
        print(f"Temp={obs[0]:<5} Humidity={obs[1]:<6} -> {best}  ",
              {c: round(p, 3) for c, p in post.items()})
