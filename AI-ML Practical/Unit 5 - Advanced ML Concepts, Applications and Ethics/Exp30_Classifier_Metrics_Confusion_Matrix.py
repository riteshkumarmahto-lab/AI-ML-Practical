# Exp 30: Accuracy, Precision, Recall, F1-Score and Confusion Matrix

y_true = [1, 0, 1, 1, 0, 1, 0, 0, 1, 0, 1, 1, 0, 0, 1]
y_pred = [1, 0, 1, 0, 0, 1, 1, 0, 1, 0, 1, 1, 0, 1, 0]

TP = sum(t == 1 and p == 1 for t, p in zip(y_true, y_pred))
TN = sum(t == 0 and p == 0 for t, p in zip(y_true, y_pred))
FP = sum(t == 0 and p == 1 for t, p in zip(y_true, y_pred))
FN = sum(t == 1 and p == 0 for t, p in zip(y_true, y_pred))

accuracy = (TP + TN) / (TP + TN + FP + FN)
precision = TP / (TP + FP) if TP + FP else 0
recall = TP / (TP + FN) if TP + FN else 0
f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0

print("Confusion Matrix")
print("               Pred 1   Pred 0")
print(f"Actual 1   {TP:>8} {FN:>8}   (TP, FN)")
print(f"Actual 0   {FP:>8} {TN:>8}   (FP, TN)")
print(f"\nAccuracy  = {accuracy*100:.2f}%")
print(f"Precision = {precision:.4f}")
print(f"Recall    = {recall:.4f}")
print(f"F1-Score  = {f1:.4f}")
