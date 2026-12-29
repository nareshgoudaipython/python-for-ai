service_active = True
question = input("Enter question: ")
max_characters = 80

cleaned = question.strip()
length = len(cleaned)

if not service_active == True:
    print("service not available ")
elif cleaned == "":
    print("Question cannot be empty")
elif length >= max_characters:
    print("Question too long")
else:
    print("Question accepted")

print(" cleaned length :",length)

 