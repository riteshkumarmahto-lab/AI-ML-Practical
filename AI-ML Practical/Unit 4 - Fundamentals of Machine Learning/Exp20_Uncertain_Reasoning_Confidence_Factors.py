# Exp 20: Uncertain reasoning using confidence factors (MYCIN style)

def rule_cf(premise_cfs, rule_confidence):
    """CF of conclusion = rule confidence x weakest premise (AND)."""
    return rule_confidence * min(premise_cfs)

def combine(cf1, cf2):
    """Combine two positive CFs that support the same conclusion."""
    return cf1 + cf2 * (1 - cf1)

# Evidence confidence (0 to 1)
evidence = {"fever": 0.9, "cough": 0.8, "chest_pain": 0.6}

# Two rules both supporting "pneumonia"
cf1 = rule_cf([evidence["fever"], evidence["cough"]], 0.7)    # IF fever AND cough
cf2 = rule_cf([evidence["chest_pain"]], 0.5)                  # IF chest_pain
final = combine(cf1, cf2)

print(f"Rule 1 CF (fever & cough)  = {cf1:.3f}")
print(f"Rule 2 CF (chest pain)     = {cf2:.3f}")
print(f"Combined CF (pneumonia)    = {final:.3f}")
print("Outcome:", "Likely" if final >= 0.6 else "Uncertain")
