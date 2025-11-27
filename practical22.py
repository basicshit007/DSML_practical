TP = int(input("Enter TP: "))
FP = int(input("Enter FP: "))
FN = int(input("Enter FN: "))
TN = int(input("Enter TN: "))

accuracy = (TP + TN) / (TP + FP + FN + TN)
error_rate = (FP + FN) / (TP + FP + FN + TN)
precision = TP / (TP + FP)
recall = TP / (TP + FN)

print("Accuracy:", accuracy)
print("Error rate:", error_rate)
print("Precision:", precision)
print("Recall:", recall)
