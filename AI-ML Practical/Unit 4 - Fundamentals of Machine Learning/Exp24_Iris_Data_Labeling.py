# Exp 24: Data labeling and categorisation on a sample of the Iris dataset
from collections import Counter

# (sepal_length, sepal_width, petal_length, petal_width, true_species)
iris = [
    (5.1,3.5,1.4,0.2,"setosa"),     (4.9,3.0,1.4,0.2,"setosa"),     (4.7,3.2,1.3,0.2,"setosa"),
    (7.0,3.2,4.7,1.4,"versicolor"), (6.4,3.2,4.5,1.5,"versicolor"), (5.5,2.3,4.0,1.3,"versicolor"),
    (6.3,3.3,6.0,2.5,"virginica"),  (5.8,2.7,5.1,1.9,"virginica"),  (7.1,3.0,5.9,2.1,"virginica"),
]

def label_species(petal_length):
    """Simple rule-based labeller using petal length (cm)."""
    if petal_length < 2.5:
        return "setosa"
    return "versicolor" if petal_length < 4.9 else "virginica"

def size_category(sepal_length):
    return "small" if sepal_length < 5.5 else ("medium" if sepal_length < 6.5 else "large")

if __name__ == "__main__":
    correct = 0
    print(f"{'Sample':<8}{'True':<12}{'Label':<12}{'Size':<8}OK?")
    for i, (sl, sw, pl, pw, true) in enumerate(iris, 1):
        pred = label_species(pl)
        correct += pred == true
        print(f"{i:<8}{true:<12}{pred:<12}{size_category(sl):<8}{'yes' if pred == true else 'no'}")
    print(f"\nLabeling accuracy: {correct}/{len(iris)} = {correct/len(iris)*100:.1f}%")
    print("Size categories :", dict(Counter(size_category(r[0]) for r in iris)))
