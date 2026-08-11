print("Welcome to Python Pizza Deliveries!")
size = input("What size pizza do you want? S, M or L: ")
pepperoni = input("Do you want pepperoni on your pizza? Y or N: ")
extra_cheese = input("Do you want extra cheese? Y or N: ")
bill = 0

if size == "S" :
    # print("It will be $15")
    bill +=15

elif size == "M" :
    # print("It will be $20")
    bill +=20

elif size == "L" :
    # print("It will be $25")
    bill +=25

else :
    print("You typed the wrong input")

if pepperoni == "Y" :
    if size == "S" :
        # print("It will be $2")
        bill +=2
    elif size == "M" or size == "L" :
        # print("It will be $3")
        bill +=3
    else :
        print("You typed the wrong input")

if extra_cheese == "Y" :
    bill += 1

print(f"Your final bill is: ${bill}.")
