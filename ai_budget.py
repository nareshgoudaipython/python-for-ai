# Fictional daily request allowance
daily_limit = 100

# Test A (expected: True)
used_requests = 80
new_requests = 20
service_active = True
blocked = False
remaining = daily_limit - used_requests
fits = new_requests <= remaining
allowed = service_active and not blocked and fits
print("A: remaining =", remaining, "| fits =", fits, "| allowed =", allowed)

used_requests += new_requests  # first test only, because A is allowed
print("Used after test A:", used_requests)

# Test B (expected: False)
used_requests = 80
new_requests = 21
service_active = True
blocked = False
remaining = daily_limit - used_requests
fits = new_requests <= remaining
allowed = service_active and not blocked and fits
print("B: remaining =", remaining, "| fits =", fits, "| allowed =", allowed)

# Test C (expected: False)
used_requests = 10
new_requests = 5
service_active = False
blocked = False
remaining = daily_limit - used_requests
fits = new_requests <= remaining
allowed = service_active and not blocked and fits
print("C: remaining =", remaining, "| fits =", fits, "| allowed =", allowed)

# Test D (expected: False)
used_requests = 10
new_requests = 5
service_active = True
blocked = True
remaining = daily_limit - used_requests
fits = new_requests <= remaining
allowed = service_active and not blocked and fits
print("D: remaining =", remaining, "| fits =", fits, "| allowed =", allowed)

# An arithmetic result is a number (remaining = 20).
# A Boolean decision is True or False (fits, allowed).
