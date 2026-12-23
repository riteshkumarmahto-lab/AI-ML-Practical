# Exp 18: Bayes' Theorem for diagnostic decision-making

p_disease = 0.01          # prior: prevalence of the disease
sensitivity = 0.95        # P(Positive | Disease)
false_positive = 0.05     # P(Positive | No disease)

# Total probability of a positive test
p_positive = sensitivity * p_disease + false_positive * (1 - p_disease)

# Bayes' theorem: P(Disease | Positive)
posterior = sensitivity * p_disease / p_positive

# P(Disease | Negative) for comparison
p_negative = 1 - p_positive
p_disease_given_neg = (1 - sensitivity) * p_disease / p_negative

print(f"P(Positive)               = {p_positive:.4f}")
print(f"P(Disease | Positive)     = {posterior:.4f}  ({posterior*100:.2f}%)")
print(f"P(Disease | Negative)     = {p_disease_given_neg:.6f}")
print("Decision:", "Do further tests" if posterior > 0.10 else "Low risk")
