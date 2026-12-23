# Exp 19: Burglary-Alarm Bayesian Network - joint probabilities
from itertools import product

P_B, P_E = 0.001, 0.002                       # Burglary, Earthquake priors
P_A = {(1,1): 0.95, (1,0): 0.94, (0,1): 0.29, (0,0): 0.001}   # P(Alarm | B, E)
P_J = {1: 0.90, 0: 0.05}                      # P(JohnCalls | Alarm)
P_M = {1: 0.70, 0: 0.01}                      # P(MaryCalls | Alarm)

def p(prob, value):                           # P(X=value) from P(X=1)
    return prob if value else 1 - prob

def joint(b, e, a, j, m):
    """P(B,E,A,J,M) = P(B) P(E) P(A|B,E) P(J|A) P(M|A)"""
    return p(P_B, b) * p(P_E, e) * p(P_A[(b, e)], a) * p(P_J[a], j) * p(P_M[a], m)

if __name__ == "__main__":
    print("P(J, M, A, ~B, ~E) =", round(joint(0, 0, 1, 1, 1), 8))

    # P(Burglary | John calls, Mary calls) by enumeration
    num = sum(joint(1, e, a, 1, 1) for e, a in product([0, 1], repeat=2))
    den = sum(joint(b, e, a, 1, 1) for b, e, a in product([0, 1], repeat=3))
    print("P(Burglary | J=1, M=1) =", round(num / den, 4))
