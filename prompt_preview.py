separator = "-" * 30

# test inputs: normal text, short text, empty string
prompts = ["Artificial Intelligence", "Python", ""]

for prompt in prompts:
    print(separator)
    print(f"Original: '{prompt}'")
    print(f"Character count: {len(prompt)}")

    # first ten characters (stop 10 is not included, so indexes 0 to 9)
    print(f"First ten: '{prompt[:10]}'")

    # last six characters (start 6 from the end, go to the end)
    print(f"Last six: '{prompt[-6:]}'")

    # every second character (step of 2)
    print(f"Every second: '{prompt[::2]}'")

    # reversed text (step of -1)
    print(f"Reversed: '{prompt[::-1]}'")

print(separator)