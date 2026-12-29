age = int(input("Enter your age: "))
print(age + 1)
"""---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
Cell In[1], line 2
      1 age = input("Enter your age: ")
----> 2 print(age + 1)

TypeError: can only concatenate str (not "int") to str"""

# As we discussed in the previous cell, the input() function always returns a string. So when you try to add 1 to age, Python sees it as trying to concatenate a string and an integer, which is not allowed.