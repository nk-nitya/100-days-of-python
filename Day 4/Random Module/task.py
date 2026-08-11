import random
import my_module

random_number = random.randint(1,10)
print(random_number)

print(my_module.my_favourite_number)

head_or_tails = random.randint(0,1)
if head_or_tails ==0:
    print("Heads")
else :
    print("Tails")