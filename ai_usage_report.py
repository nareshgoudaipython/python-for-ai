# Model details (fictional data)
model_name = "Demo Model"
service_active = True

# Usage inputs: change these to run tests A, B and C
request_count = 120
additional_requests = 30
cost_per_request = 0.5

# Calculations
initial_cost = request_count * cost_per_request
updated_request_count = request_count + additional_requests
updated_cost = updated_request_count * cost_per_request
cost_difference = updated_cost - initial_cost

# Report (simulated units, not real provider prices)
print("=== AI USAGE REPORT ===")
print("Model:", model_name)
print("Active:", service_active)
print("Initial cost:", initial_cost)
print("Updated requests:", updated_request_count)
print("Updated cost:", updated_cost)
print("Cost difference:", cost_difference)

# Short check
# 1. A whole number is an int; a number with a decimal point is a float.
#    The / operator always gives a float.
# 2. Descriptive names and comments make code easy to read and fix.
# 3. Total cost = requests * cost per request, so more requests
#    means more cost (when the price is above zero).
