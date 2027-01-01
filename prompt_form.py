separator = "-" * 30
print(separator)
# ask the user for three inputs (input() always returns a string)
topic = input("Enter topic: ")
audience = input("Enter audience: ")
tone = input("Enter tone: ")

# build one prompt string with an f-string
prompt = f"Explain {topic} to {audience} in a {tone} tone."

# cleaned version: strip() removes extra spaces at the start and end
cleaned_prompt = prompt.strip()

print(separator)
print(f"Prompt: {prompt}")
print(f"Character count: {len(prompt)}")
print(f"Cleaned prompt: {cleaned_prompt}")
print(f"Cleaned character count: {len(cleaned_prompt)}")
print(separator)
