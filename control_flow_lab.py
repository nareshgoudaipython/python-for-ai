service_active = False
question = "What is AI?"
max_characters = 80

cleaned_question = question.strip()  # remove spaces at both ends

print("Service active:", service_active)
print("Text not empty:", cleaned_question != "")
print("Within length limit:", len(cleaned_question) <= max_characters)

"""
in the code, strip() trims the blank edges, != asks "is it different from nothing?", len() counts characters, and <= asks "is it 80 or less?". Each question has a yes-or-no answer, which Python calls True or False.

What always prints, and what the rules control

All three print statements run unconditionally, every time, even when the answer is False. They only report the checks.
"""