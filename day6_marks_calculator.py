# =====================================
# BUG 1 - RUNTIME ERROR
# Type : RuntimeError (ZeroDivisionError)
# Cause : Average calculated by dividing with 0
# Fix : Divide by number of students
# =====================================

# BUGGY CODE
marks = [80, 75, 90, 85, 70]

try:
    total = sum(marks)
    average = total / 0 # Runtime Error
    print("Average:", average)
except ZeroDivisionError:
    print("Runtime Error: Cannot divide by zero")

# FIXED CODE
print("\n--- Fixed Runtime Error ---")

total = sum(marks)
average = total / len(marks)

print("Total Marks:", total)
print("Average Marks:", average)
print("Highest Marks:", max(marks))
print("Lowest Marks:", min(marks))


# =====================================
# BUG 2 - LOGICAL ERROR
# Type : Logical Error
# Cause : Wrong formula used for average
# Fix : Use total / len(marks)
# =====================================

# BUGGY CODE
print("\n--- Logical Error Example ---")

total = sum(marks)
wrong_average = total * len(marks) # Wrong Formula

print("Wrong Average:", wrong_average)

# FIXED CODE
print("\n--- Fixed Logical Error ---")

correct_average = total / len(marks)

print("Total Marks:", total)
print("Average Marks:", correct_average)
print("Highest Marks:", max(marks))
print("Lowest Marks:", min(marks))
