student_scores = [150, 142, 185, 120, 171, 184, 149, 24, 59, 68, 199, 78, 65, 89, 86, 55, 91, 64, 89]

# let's assume the first number at index 0 to be max
largest_number = 0
for i in student_scores:
    if i > largest_number:
        largest_number = i
print(largest_number)
