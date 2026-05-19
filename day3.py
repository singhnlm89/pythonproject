print("Welcome to the Treasure Island.")
print("Your mission is to find the treasure.")
left_right = input('You\'re at the cross road. Where do you want to go. "Left" or "Right" \n').lower()

if left_right == "left":
    wait_swim = input('You have came to a lake. There is a Island in the middle of the lake. Type "wait" to wait for a boat. Type "swim" to swim accross.\n').lower()
    if wait_swim == "wait":
        door_color = input("You arrive at the island unharmed. There is the house with 3 doors. One Red, One Yellow and One Blue. Which color do you choose?\n").lower()
        if door_color == "blue":
            print("You enter a room of beasts. Game Over.")
        elif door_color == "yellow":
            print("You found the treasure. You Win.")
        elif door_color == "red":
            print("It's a room full of fire. Game Over")
    else:
        print("You got attacked by an angry trout. Game Over")
else:
    print("You fell into a hole. Game Over")




# print("Welcome to Python Pizza Deliveries!")
# size = input("What size of Pizza do you want? S, M or L: ")
# pepperoni = input("Do you want pepperoni? Y or N: ")
# extra_cheese = input("Do you want extra cheese? Y or N: ")

# bill = 0
# if size == "s":
#     bill = 15
# elif size == "m":
#     bill += 20
# elif size == "l":
#     bill += 25
# else:
#     print(f"you typed the wrong inputs.")

# if pepperoni == "y":
#     if size == "s":
#         bill += 2
#     else:
#         bill +=3
# if extra_cheese == "y":
#     bill += 1
# print(f"Your final bill is {bill}.")
    


# print("Welcome to the Rollercoaster!")
# height = int(input("What is your height in cm? "))

# bill = 0
# if height >= 120:
#     print("You can ride the rollercoaster")
#     age = int(input("What is ypur age? "))
#     if age < 12:
#         bill = 5
#         print("Child tickets are $5")
#     elif age <= 18:
#         bill = 7
#         print("Youth tickets are  $7")
#     else:
#         bill = 12
#         print("Adult tickets are  $12")    
    
#     want_photo = input("Do you want to have a photo take? Type y for Yes and n for No ")
#     if want_photo == "y":
#         bill += 3
#         print(f"Your bill is ${bill}.")
#     else:
#         print(f"Your final bill is ${bill}.")

# else:
#     print("Sorry you have to grow taller before you can ride.")


# print("Check Odd or Even!")
# number = int(input("Please input the number! "))
# if number % 2 == 0:
#     print("its a Even Number")
# else:
#     print("its a Odd number")

# weight = int(input("Please enter your weight: "))
# height = float(input("Please enter your height(in meter): "))
# bmi = float(weight / (height ** 2))
# print(f"Your BMI is: {bmi}")

# # 🚨 Do not modify the values above
# # Write your code below 👇

# if bmi < 18.5:
#     print("Underweight")
# elif bmi < 25:

#     print("Normal")
# else:
#     print("Overweight")