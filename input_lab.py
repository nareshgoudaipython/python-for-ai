name = input("Enter your name: ")
age = int(input("Enter your age: "))
city = input("Enter your city: ")
course = input("Enter your course name: ")
year = int(input("Enter your year of study: "))
separator = "-" * 30
print(separator)
print("REGISTRATION SUMMARY")
print(separator)

print(f"Hello {name}, you are {age + 1} years old and you live in {city}. You are enrolled in the {course} course in the {year}.")



