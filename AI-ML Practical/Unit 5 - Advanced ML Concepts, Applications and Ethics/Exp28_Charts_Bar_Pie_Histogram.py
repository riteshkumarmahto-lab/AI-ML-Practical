# Exp 28: Bar chart, Pie chart and Histogram for a sample AI dataset
import random
import matplotlib.pyplot as plt

random.seed(7)
species = ["setosa", "versicolor", "virginica"]
counts = [50, 50, 50]
petal_length = ([random.gauss(1.5, 0.2) for _ in range(50)] +
                [random.gauss(4.3, 0.5) for _ in range(50)] +
                [random.gauss(5.5, 0.6) for _ in range(50)])

fig, ax = plt.subplots(1, 3, figsize=(15, 4))

ax[0].bar(species, counts,
          color=["tab:blue", "tab:orange", "tab:green"])
ax[0].set_title("Bar Chart: samples per class"); ax[0].set_ylabel("Count")

mean_pl = [sum(petal_length[i*50:(i+1)*50]) / 50 for i in range(3)]
ax[1].pie(mean_pl, labels=species, autopct="%1.1f%%")
ax[1].set_title("Pie Chart: share of mean petal length")

ax[2].hist(petal_length, bins=12, edgecolor="black")
ax[2].set_title("Histogram: petal length"); ax[2].set_xlabel("cm"); ax[2].set_ylabel("Frequency")

plt.tight_layout()
plt.savefig("Exp28_output.png", dpi=120)
plt.show()

print("Interpretation: histogram shows two groups (setosa is small, others larger),")
print("so petal length separates setosa easily and is a strong feature for classification.")
print("Mean petal length:", {s: round(m, 2) for s, m in zip(species, mean_pl)})
