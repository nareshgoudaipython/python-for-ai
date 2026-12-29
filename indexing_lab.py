text = "PYTHON"

# Index map for "PYTHON"
# Character:       P    Y    T    H    O    N
# Positive index:  0    1    2    3    4    5
# Negative index: -6   -5   -4   -3   -2   -1

# First character (index 0)
print(f"First character: {text[0]}")

# Third character (index 2, because counting starts at 0)
print(f"Third character: {text[2]}")

# Last character (index -1)
print(f"Last character: {text[-1]}")

# Second-last character (index -2)
print(f"Second-last character: {text[-2]}")

""" PYT
HON
PY
THON
PTO
NOHTYP """
print(text[0:3]) #PYT
print(text[3:6])  #HON
print(text[0:2])  #PY
print(text[2:6])  #THON
print(text[0:6:2]) #PTO
print(text[::-1])  #NOHTYP


text = "AI"
print(text[2])
 # IndexError: string index out of range because we have indexes upto 1 only we are printing second index


identifier = "AI-2026-0042"

# Index map for "AI-2026-0042"
# Character:       A  I  -  2  0  2  6  -  0  0  4  2
# Positive index:  0  1  2  3  4  5  6  7  8  9  10 11
# Negative index: -12 -11 -10 -9 -8 -7 -6 -5 -4 -3 -2 -1

# prefix: first 2 characters (index 0 and 1)
prefix = identifier[0:2]

# year: index 3 to 6, so the stop is 7 (stop is not included)
year = identifier[3:7]

# serial: last 4 characters, start at -4 and go to the end
serial = identifier[-4:]

print(f"Prefix: {prefix}")
print(f"Year: {year}")
print(f"Serial: {serial}")