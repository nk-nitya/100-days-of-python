import random

friends = ["Alice", "Bob", "Charlie", "David", "Emanuel"]
bill_payer = random.choice(friends)
print(bill_payer)

# OR
random_index = random.randint(0,4)
print(friends[random_index])