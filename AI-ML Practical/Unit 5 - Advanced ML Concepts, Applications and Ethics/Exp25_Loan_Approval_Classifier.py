# Exp 25: Distance-based (k-NN) + rule-based classifier for Loan Approval
import math

# (monthly_income in thousand Rs, credit_score) -> Approved / Rejected
data = [
    ((60, 780), "Approved"), ((45, 720), "Approved"), ((80, 800), "Approved"),
    ((50, 700), "Approved"), ((20, 580), "Rejected"), ((25, 610), "Rejected"),
    ((15, 550), "Rejected"), ((30, 640), "Rejected"),
]
MAX_INCOME, MAX_SCORE = 100, 900          # used to scale both features to 0-1

def scale(x):
    return (x[0] / MAX_INCOME, x[1] / MAX_SCORE)

def knn(x, k=3):
    dist = sorted((math.dist(scale(x), scale(f)), y) for f, y in data)
    votes = [y for _, y in dist[:k]]
    return max(set(votes), key=votes.count)

def rule_based(x):
    income, score = x
    return "Approved" if score >= 650 and income >= 35 else "Rejected"

if __name__ == "__main__":
    for applicant in [(55, 750), (22, 600), (40, 660), (70, 620)]:
        print(f"Income={applicant[0]}k Score={applicant[1]} -> "
              f"k-NN: {knn(applicant):<9} Rule: {rule_based(applicant)}")
