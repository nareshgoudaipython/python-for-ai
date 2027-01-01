# Part 1: student record details
student_name = "Anu"
student_age = 21
course_fee = 1500.0
is_enrolled = True
practice_score = 0
completed_lessons = 3

print("Name:", student_name, type(student_name))
print("Age:", student_age, type(student_age))
print("Course fee:", course_fee, type(course_fee))
print("Enrolled:", is_enrolled, type(is_enrolled))
print("Practice score:", practice_score, type(practice_score))
print("Completed lessons:", completed_lessons, type(completed_lessons))

# Invalid variable names:
# 2nd_score  -> a name cannot start with a digit
# student-name -> hyphen is not allowed, Python reads it as subtraction

# Part 2: update the record
old_score = practice_score
practice_score = practice_score + 10
practice_score = practice_score + 5
print("Old score:", old_score)
print("New score:", practice_score)

is_enrolled = False
print("Enrolled:", is_enrolled)
# Reassignment makes the same name refer to a new value,
# so a new name is not needed.

# Part 3: fee calculations
student_count = 4
course_fee = 1500.0
discount = 500

total_fee = student_count * course_fee
final_fee = total_fee - discount
average_fee = final_fee / student_count
print("Students:", student_count)
print("Total fee:", total_fee)  # 6000.0
print("Final fee:", final_fee)  # 5500.0
print("Average fee:", average_fee)  # 1375.0

# Calculate again for 2 students
student_count = 2
total_fee = student_count * course_fee
final_fee = total_fee - discount
average_fee = final_fee / student_count
print("Students:", student_count)
print("Total fee:", total_fee)  # 3000.0
print("Final fee:", final_fee)  # 2500.0
print("Average fee:", average_fee)  # 1250.0

# Operator comparison
print("10 / 3 =", 10 / 3)  # / is normal division, keeps the decimals
print("10 // 3 =", 10 // 3)  # // is floor division, rounds down
print("5 ** 2 =", 5**2)  # ** is power: 5 * 5
print(type(10 / 2))  # float, because / always gives a float
print(type(10 // 2))  # int, because both numbers are int
