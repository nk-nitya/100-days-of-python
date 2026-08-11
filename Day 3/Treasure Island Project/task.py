print(r'''
*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\ ` . "-._ /_______________|_______
|                   | |o ;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/_____ /
*******************************************************************************
''')
print("Welcome to Treasure Island.")
print("Your mission is to find the treasure.")
way = input("You are at a crossroad. Where do you want to go Left or Right?")


if way == "Left" :
    print("You have come to a lake. \nThere is an island in the middle of the lake. \nType 'Wait' to wait for a boat or 'Swim' to swim to the island.")
    wait_or_swim = input("Choose to wait or to swim ")
    if wait_or_swim == "Wait":
        print("You have reached the island safely.")

        print("There are three doors in front of you : Red, Yellow and Blue.")
        door = input("Choose your lucky colour of the day : ")
        if door =="Red":
            print("Deep fried. YOU LOSE!")
        elif door =="Yellow":
            print("KHAZAANAAAAA YAYYYYYY!! YOU GOT 50% OF THE TREAUSURE BECUASE OF THE TAX")
        elif door =="Blue":
            print("Freeze to death. YOU FROZE!")
        else :
            print("Why are you running. Pick a door")


    else :
        print("Sharks ate you. GAME OVER!")

else :
    print("You fell in a hole. GAME OVER!")

