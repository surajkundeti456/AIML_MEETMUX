# --- 1. DATA CONTAINERS ---
name = "Developer_Alpha"  # String
age = 24  # Integer
marks = [85, 92, 78, 95, 88]  # List

# --- 2. THE PROCESSING LOOP ---
for i in marks:
    print(f"Validating Data Point: {i}")

# --- 3. ANALYTICAL FUNCTIONS ---
def analyze_numbers(numbers):
    min_val = min(numbers)
    max_val = max(numbers)
    avg_val = sum(numbers) / len(numbers)
    return min_val, max_val, avg_val

# --- 4. RUNNING THE ANALYSIS ---
low, high, avg = analyze_numbers(marks)

print("\n--- Statistics Report ---")
print(f"Low: {low} | High: {high} | Average: {avg:.2f}")