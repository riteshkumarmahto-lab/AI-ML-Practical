# Exp 21: Naive Bayes classifier on a small dataset (Play Tennis)
from collections import Counter

# (Outlook, Temp, Humidity, Wind) -> Play
data = [
    (("Sunny","Hot","High","Weak"),"No"),      (("Sunny","Hot","High","Strong"),"No"),
    (("Overcast","Hot","High","Weak"),"Yes"),  (("Rain","Mild","High","Weak"),"Yes"),
    (("Rain","Cool","Normal","Weak"),"Yes"),   (("Rain","Cool","Normal","Strong"),"No"),
    (("Overcast","Cool","Normal","Strong"),"Yes"), (("Sunny","Mild","High","Weak"),"No"),
    (("Sunny","Cool","Normal","Weak"),"Yes"),  (("Rain","Mild","Normal","Weak"),"Yes"),
    (("Sunny","Mild","Normal","Strong"),"Yes"),(("Overcast","Mild","High","Strong"),"Yes"),
    (("Overcast","Hot","Normal","Weak"),"Yes"),(("Rain","Mild","High","Strong"),"No"),
]

def predict(x):
    labels = Counter(y for _, y in data)
    scores = {}
    for c, n_c in labels.items():
        score = n_c / len(data)                                  # prior P(c)
        for i, v in enumerate(x):                                # likelihood P(xi | c)
            score *= sum(1 for f, y in data if y == c and f[i] == v) / n_c
        scores[c] = score
    return max(scores, key=scores.get), scores

if __name__ == "__main__":
    x = ("Sunny", "Cool", "High", "Strong")
    label, scores = predict(x)
    print("Input     :", x)
    for c, s in scores.items():
        print(f"P({c}) x likelihoods = {s:.6f}")
    print("Prediction: Play =", label)
