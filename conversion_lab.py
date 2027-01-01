quantity = "4"
price = "25.5"
customer_id = 102

print(type(quantity))
print(type(price))
print(type(customer_id))
quantity = int(quantity)
price = float(price)
customer_id = float(customer_id)
print(type(quantity))
print(type(price))
print(type(customer_id))
Expected_total = quantity * price
print(f"Expected total: {Expected_total}")


"""
You get TypeError: can't multiply sequence by non-int of type 'str'.

"4" and "25.5" are text, not numbers. Python sees them as characters, so it doesn't do maths on them.
With strings, * means repetition, as in "-" * 30 from your separator. That only works when the other side is an int. Here both sides are strings, so Python can't tell what you mean and raises an error.
Even "4" * 2 doesn't give 8. It gives "44", which is repeated text.

So you must convert first, using int() for whole numbers and float() for decimals.


"""


print(5 + 2.5)
print(int("25") + 5)
print(float("12.5"))
print(int("12"))
print(str(25))


"""
Why 5 + 2.5 is a float

When Python mixes an int and a float in maths, it converts the int to a float first, then calculates. So 5 becomes 5.0, and 5.0 + 2.5 = 7.5.

The reason is safety. A float can hold decimals and an int can't, so using a float keeps the answer exact. If Python returned an int, 7.5 would have to lose its .5. The same rule gave 4 * 25.5 = 102.0 in your last problem.

Why int(12.5) loses the fractional part

An int is a whole number, and it has no place to store a decimal. So when you convert 12.5 to int, Python truncates it, meaning it cuts off everything after the decimal point and doesn't round. The .5 is simply dropped, which gives 12.
"""

print(bool(0))
print(bool(1))
print(bool(""))  # An empty string "" has no characters, so it is falsy (False).
# Any string with at least one character is truthy (True).
print(
    bool("False")
)  # "False" is not the boolean False. It is text made of 5 characters: F, a, l, s, e. Since the string isn't empty, Python says True. It doesn't care that the word inside is "False".


print(int("25"))
"""
---------------------------------------------------------------------------
ValueError                                Traceback (most recent call last)
Cell In[8], line 1
----> 1 print(int("12.5"))

ValueError: invalid literal for int() with base 10: '12.5'

"""

print(float("12.5"))
