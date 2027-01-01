# Part 1A: Strings and labels
first_name = "Anu"
last_name = "Rao"
course = "Python for AI"

full_name = first_name + " " + last_name
print("=" * 30)
print("Full name:", full_name)
print("Name length:", len(full_name))
print("Course report: " + full_name + " is studying " + course)
print("=" * 30)
print("Type of comparison:", type(course == "Python for AI"))

# Part 1B: Arithmetic and order of operations
course_fee = 12000
discount_percent = 10
tax_percent = 18

discount_amount = course_fee * discount_percent / 100
discounted_price = course_fee - discount_amount
tax_amount = discounted_price * tax_percent / 100
final_price = discounted_price + tax_amount

print("Discount amount:", discount_amount)
print("Price after discount:", discounted_price)
print("Tax amount:", tax_amount)
print("Final price:", final_price)

# Multiplication happens first, but brackets happen before multiplication
print("2 + 3 * 4 =", 2 + 3 * 4)
print("(2 + 3) * 4 =", (2 + 3) * 4)

# Part 2: Division operators
students = 23
team_size = 5

print("Teams (exact):", students / team_size)  # 4.6 teams' worth of students
print("Full teams:", students // team_size)  # 4 complete teams
print("Students left over:", students % team_size)  # 3 students without a full team

# Part 3: Comparison operators
age = 21
score = 78

print("age == 21:", age == 21)
print("age != 18:", age != 18)
print("age > 18:", age > 18)
print("score >= 75:", score >= 75)
print("score < 90:", score < 90)
print("score <= 78:", score <= 78)

# age = 21 assigns (stores) the value 21 in age
# age == 21 compares age with 21 and gives True or False

# Part 4: Logical operators
has_completed_basics = True
has_submitted_assignment = True
is_banned = False

eligible_for_next_topic = has_completed_basics and has_submitted_assignment
needs_attention = not has_submitted_assignment or score < 60
can_access_course = not is_banned

print("Eligible for next topic:", eligible_for_next_topic)
print("Needs attention:", needs_attention)
print("Can access course:", can_access_course)

# Part 5: Truth-table check
print("True and True:", True and True)
print("True and False:", False)
print("False or True:", True)
print("False or False:", False or False)
print("not True:", not True)
print("not False:", not False)

# and: True only when both sides are True
# or: True when at least one side is True
# not: reverses True and False

# Part 6: Assignment shortcuts
practice_score = 50
practice_score += 10
practice_score *= 2
print("Final practice score:", practice_score)

# Common-mistake check
# 1. / always returns a float, so 10 / 2 is 5.0
# 2. Use // when only the whole number is needed, such as counting full teams
# 3. Brackets add all three first. Without them, only 30 is divided by 3
# 4. = assigns a value, == compares two values
