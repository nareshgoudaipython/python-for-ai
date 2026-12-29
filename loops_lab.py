"""for i in range(5): # (variable) i: int  i is a variable that holds the current number.
    print("Hello!")

for i in  range(5):
    print (i)

for i in range(1,6):
    print(i)

for i in range(0,10,2):
    print(i)

for i in range(5,30,5):
    print(i)"""

# 1. Output: 0, 1, 2, 3, 4
# start = 0, stop = 5, step = 1
for i in range(0, 5, 1):
    print(i)

# 2. Output: 1, 2, 3, 4, 5
# start = 1, stop = 6, step = 1
for i in range(1, 6, 1):
    print(i)

# 3. Output: 0, 2, 4, 6, 8
# start = 0, stop = 10, step = 2
for i in range(0, 10, 2):
    print(i)

# 4. Output: 5, 10, 15, 20, 25
# start = 5, stop = 30, step = 5
for i in range(5, 30, 5):
    print(i)

# Why is the stop value not included?
# range() is designed to stop BEFORE the stop value.
# So range(5) gives exactly 5 numbers (0 to 4), which matches
# list indexes: a list of 5 items has indexes 0 to 4.


word = "Python"
for char in word:
    print(char)


colors = ["red", "blue", "green"]
for clr in colors:
    print(" I like ", clr)


count = 0

while count < 5:
    print(f"Count is {count}")
    count += 1

# 1. The condition `count < 5` keeps the loop running. As long as it is True,
#    the loop body runs again. When count becomes 5, it is False and the loop stops.
# 2. The line `count += 1` prevents an infinite loop. It increases count by 1 on
#    every pass, so count eventually reaches 5 and the condition fails.


"""
A for loop is suitable when you know what 
you are looping over, like the prompts list
 in prompt_preview.py, where for prompt in 
 prompts: runs the same preview steps once for
   each of the three test inputs. A while loop 
   is suitable when you don't know in advance
     how many repeats you need and want to
       keep going until a condition changes, 
       like the quota check in ai_request_check.py,
         where while requests < limit: would keep
           accepting requests until the limit is
             reached. As a rule of thumb, use for to 
             go through a known collection or a set 
             number of times, and while to repeat until something becomes False.
"""

for i in range(1, 5):
    print(i)

for i in range(3):
    print(i)

for i in range(3, 31, 3):
    print(f"Multiple of 3: {i}")


print("Hello")

for i in range(-1, 6):
    print(i)

number = int(input("Enter any number: "))
for i in range(1, 11):
    print(number, "x", i, "=", i * number)


total = 0

while True:
    num = int(input("Enter a number (0 to stop): "))
    if num == 0:
        break
    total += num

print("Total:", total)


numbers = []
labels = ["even" if n % 2 == 0 else "odd" for n in numbers]
print(labels)  # ['odd', 'even', 'odd', 'even', 'odd']

numbers = [1, 2, 3, 4, 5, 6, 7]
labels = ["even" if n % 2 == 0 else "odd" for n in numbers]
print(labels)
