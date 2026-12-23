# Exp 23: Predict exam outcome (Pass/Fail) from attendance and internal marks
from collections import Counter

# (Attendance, Internal) -> Result
data = [
    (("High","Good"),"Pass"), (("High","Average"),"Pass"), (("High","Poor"),"Fail"),
    (("Low","Good"),"Pass"),  (("Low","Average"),"Fail"),  (("Low","Poor"),"Fail"),
    (("High","Good"),"Pass"), (("Low","Poor"),"Fail"),     (("High","Average"),"Pass"),
    (("Low","Good"),"Fail"),
]
values = [sorted({f[i] for f, _ in data}) for i in range(2)]

def predict(x):
    labels = Counter(y for _, y in data)
    probs = {}
    for c, n_c in labels.items():
        p = n_c / len(data)                                       # prior
        for i, v in enumerate(x):                                 # likelihood (Laplace)
            p *= (sum(1 for f, y in data if y == c and f[i] == v) + 1) / (n_c + len(values[i]))
        probs[c] = p
    total = sum(probs.values())
    return {c: p / total for c, p in probs.items()}

if __name__ == "__main__":
    for student in [("High","Good"), ("Low","Average"), ("Low","Poor"), ("High","Poor")]:
        post = predict(student)
        best = max(post, key=post.get)
        print(f"Attendance={student[0]:<5} Internal={student[1]:<8} -> {best}  ",
              {c: round(p, 3) for c, p in post.items()})
