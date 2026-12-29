first_name = "teja"
last_name = "mahesh"
age = 29
full_name = first_name + " " + last_name
greeting = f"Hello, {full_name}!"
introduction = f"My name is {full_name} and I am {age} years old."
print(full_name)
print(greeting)
print(introduction)

separator = "-" * 30

print(separator)
print("SECTION 1: PROFILE")
print(separator)
print("Name: Teja Mahesh")
print("Age: 29")

print(separator)
print("SECTION 2: AI REQUEST QUOTA")
print(separator)

requests = 80
limit = 100
print(f"Remaining requests: {limit - requests}")
print(f"Requests less than limit: {requests < limit}")

print(separator)


course_name = "python programming for ai"
print(course_name.lower())
print(course_name.upper())
print(course_name.title())



messy_name = "   Python Learner   "
price = "$19.99"

print(messy_name)
print(price)

print(messy_name.strip())
print(price.strip("$"))

print(separator)

message = "I love Python programming with Python"


print("Python" in message)           # True
print(message.startswith("I"))       # True
print(message.endswith("Python"))    # True
print(message.find("Python"))        # 7
print(message.count("Python"))       # 2
new_message = message.replace("Python", "AI")
print(new_message)

name = "Alice"
message_without_f = "Hello {name}"
message_with_f = f"Hello {name}"
print(message_without_f)
print(message_with_f)


print(separator)


# 1. double quotes outside, so the apostrophe needs no escape
text1 = "It's Python"

# 2. single quotes outside, so the apostrophe must be escaped with a backslash
text2 = 'It\'s Python'

print(text1)
print(text2)


print(separator)

raw_text = "   welcome to python programming with python   "

# 1. remove leading and trailing spaces
stripped_text = raw_text.strip()

# 2. convert to title case
title_text = stripped_text.title()

# 3. replace both occurrences of Python with AI
final_text = title_text.replace("Python", "AI")

# 4. print the final result
print(final_text)

# 5. count how many times AI appears
print(final_text.count("AI"))
