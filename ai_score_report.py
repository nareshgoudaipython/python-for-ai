"""correct_answers = "18"
total_answers = "20"
threshold = "0.8"
correct_answers = int(correct_answers)
total_answers = int(total_answers)
threshold = float(threshold)
score = correct_answers / total_answers #
print(f"Score: {score}")
Accuracy = correct_answers / total_answers * 100
print(f"Accuracy is : {Accuracy}%")"""

separator = "-" * 30
print(separator)
# values exported as strings by the evaluation system
correct_answers = "18"
total_answers = "20"
threshold = "0.8"

# convert strings to numbers
correct = int(correct_answers)
total = int(total_answers)
threshold_value = float(threshold)

# accuracy = correct / total (division always gives a float)
accuracy = correct / total

# percentage
accuracy_percent = accuracy * 100

# comparison gives a Boolean
meets_threshold = accuracy >= threshold_value


print(f"Correct: {correct}")
print(f"Total: {total}")
print(f"Threshold: {threshold_value}")
print(f"Accuracy: {accuracy}")
print(f"Accuracy %: {accuracy_percent}")
print(f"Meets threshold: {meets_threshold}")
