# Exp 17: Prior, Conditional and Posterior probabilities from a dataset

# (Outlook, Play) records
data = [("Sunny","No"), ("Sunny","No"), ("Overcast","Yes"), ("Rain","Yes"), ("Rain","Yes"),
        ("Rain","No"), ("Overcast","Yes"), ("Sunny","No"), ("Sunny","Yes"), ("Rain","Yes"),
        ("Sunny","Yes"), ("Overcast","Yes"), ("Overcast","Yes"), ("Rain","No")]

n = len(data)
n_yes = sum(1 for o, p in data if p == "Yes")
n_sunny = sum(1 for o, p in data if o == "Sunny")
n_sunny_yes = sum(1 for o, p in data if o == "Sunny" and p == "Yes")

prior = n_yes / n                                  # P(Play=Yes)
likelihood = n_sunny_yes / n_yes                   # P(Sunny | Yes)
evidence = n_sunny / n                             # P(Sunny)
posterior = likelihood * prior / evidence          # P(Yes | Sunny) by Bayes' rule

print(f"Prior      P(Play=Yes)         = {prior:.4f}")
print(f"Likelihood P(Sunny | Yes)      = {likelihood:.4f}")
print(f"Evidence   P(Sunny)            = {evidence:.4f}")
print(f"Posterior  P(Yes | Sunny)      = {posterior:.4f}")
print(f"Direct check (count) P(Yes|Sunny) = {n_sunny_yes / n_sunny:.4f}")
