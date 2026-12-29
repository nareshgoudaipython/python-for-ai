fruits = ["Apple", "Banana", "Pineapple", "Mango", "Orange"]
fruits.append("Dragonfruit")
fruits.remove("Banana")
print(fruits)


numbers = [10, 20, 30, 40, 50]
numbers.insert(1,15)
numbers.pop(3)
print(numbers)


numbers = [50, 10, 40, 20, 30]

new_numbers = sorted(numbers, reverse=True)

print("Original:", numbers)
print("Sorted:", new_numbers)

print("===============================")

marks = [75, 45, 95, 60, 85]


print("Original:", marks)
marks.sort(reverse=True)
print("Highest to lowest:", marks)

print("Top mark:", marks[0])

numbers = [45, 12, 89, 23, 5]
numbers.sort()
print("Lowest to highest:", numbers)
numbers.reverse()
print("Highest to lowest:", numbers)

print("original:", numbers)
sorted_numbers = sorted(numbers, reverse=True)
print("Sorted (highest to lowest):", sorted_numbers)

numbers = [10, 20, 30, 40, 50]

result = [num for num in numbers if num > 20]

print(result)


students =[

["Naresh","Mythri","Ravi"],
["Suresh","Priya","Arjun"]

]
print(students[1][1])

students = [
    ["Naresh", "Mythri", "Ravi"],
    ["Suresh", "Priya", "Arjun"]
]
print(students[0][2])  # Output: Ravi
print(students[1][0])  # Output: Suresh
students[1][2] = "kiran"
print( "updated list :",students)

