print("Welcome to the rollercoaster!")
height = int(input("What is your height in cm? "))
age = int(input("Enter your age : "))
bill = 0
if height >= 120:
    print("You can ride the rollercoaster")
    if age<=12:
        print("5$ ticket price")
        bill = 5
    elif age<=18:
        print("10$ ticket price")
        bill = 10
    else :
        print("12$ ticket price")
        bill = 12

    photo = input("Do you want a photo?")
    if photo == "Yes" :
        bill+=3
        print(f"Your bill is : {bill}$.")


else:
    print("Sorry you have to grow taller before you can ride.")
