TP = 1
FP = 1
FN = 8
TN = 90

accuracy = (TP + TN) / (TP + FP + FN + TN)
error_rate = (FP + FN) / (TP + FP + FN + TN)
precision = TP / (TP + FP)
recall = TP / (TP + FN)

print("Accuracy:", accuracy)
print("Error rate:", error_rate)
print("Precision:", precision)
print("Recall:", recall)