# Exp 29: Predict viral infection likelihood from symptoms (probabilistic reasoning)
# Patient: Fever=Yes, Cough=Yes, Fatigue=Yes, COVID Test=Not Available, Blood Test=Pending

prior = 0.20                              # P(Viral infection)

# P(evidence | Viral)  and  P(evidence | Not viral)
likelihood = {
    "fever":   (0.85, 0.15),
    "cough":   (0.75, 0.25),
    "fatigue": (0.70, 0.30),
    "covid_test": (0.95, 0.05),
    "blood_test": (0.80, 0.20),
}

# Evidence available (None = unavailable / pending, so it is left out)
patient = {"fever": True, "cough": True, "fatigue": True, "covid_test": None, "blood_test": None}

p_v, p_n = prior, 1 - prior
for name, value in patient.items():
    if value is None:
        print(f"Skipping {name}: result not available")
        continue
    lv, ln = likelihood[name]
    p_v *= lv if value else 1 - lv
    p_n *= ln if value else 1 - ln

posterior = p_v / (p_v + p_n)
print(f"\nP(Viral infection | symptoms) = {posterior:.3f}  ({posterior*100:.1f}%)")
print("Advice:", "High likelihood - isolate and confirm with COVID/blood test"
      if posterior >= 0.5 else "Low likelihood - monitor symptoms")
