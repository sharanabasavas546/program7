import sys

# Check if scores are provided via command-line arguments
if len(sys.argv) > 1:
    script_name = sys.argv[0]
    scores = sys.argv[1:]
    scores = [float(x) for x in scores]
else:
    scores = [50, 60, 70, 80, 90]
    print("No input given, using default scores:", scores)

# Calculate total and average
total = sum(scores)
average = total / len(scores)

# Display results
print("Scores:", scores)
print("Sum of Scores:", total)
print("Average of Scores:", average)

# Find minimum and maximum
minimum = min(scores)
maximum = max(scores)

print("Minimum:", minimum)
print("Maximum:", maximum)
