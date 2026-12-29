"""raw_prompt = "   EXPLAIN Python   python   " 
print(raw_prompt)
print(len(raw_prompt))

New_prompt = raw_prompt.strip().lower().replace("python", "ai")
print(New_prompt)
print(New_prompt.split().count("ai"))   # 2
print(New_prompt.startswith("explain"))  # True """


raw_prompt = "   EXPLAIN Python   python   "

separator = "-" * 30

# 1. original text and its character count
print(separator)
print(f"Original text: '{raw_prompt}'")
print(f"Original length: {len(raw_prompt)}")

# 2. strip outer spaces, lowercase, replace python with ai
cleaned = raw_prompt.strip().lower().replace("python", "ai")

# split() gives whole words, so the "ai" inside "explain" is not counted
words = cleaned.split()

# 3. cleaned text, length, whether ai occurs, and how many times
print(separator)
print(f"Cleaned text: '{cleaned}'")
print(f"Cleaned length: {len(cleaned)}")
print(f"Contains 'ai': {'ai' in words}")
print(f"Count of 'ai': {words.count('ai')}")

# 4. does the cleaned text start with explain?
print(f"Starts with 'explain': {cleaned.startswith('explain')}")
print(separator)


