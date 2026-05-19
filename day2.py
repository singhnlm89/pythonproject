# # -----------2nd Project Tip Calculator--------------
print("Welcome to the Tip Calculator!")
bill_amount = int(input("What was the total bill? $"))
tip_percentage = int(input("How much tip would you like to give? 10, 12, or 15? %"))
split_bill = int(input("How many people to split the bill? "))
calculate_percentage = (bill_amount + (bill_amount*(tip_percentage)/100)) / split_bill
print(f" Each person should pay: ${calculate_percentage}")


# # -----------learning Stuff--------------
# print("Hello" [0])
# print("Hello" [2])
# print("Hello" [3])
# print("Hello" [-1])
# print("Hello" [-2])

# Large number 
# print(243,987,98)

# street_name = "Abbey Road"
# print(street_name[4] + street_name[7])

# -----------------using f formatting ----------------------
# print(f"Numbers of letter in your name: {len(input("What is your name\n"))}")

# -----------------using simple type ----------------------
# name = input("What is your name\n")
# lengthn = len(name)
# print("Numbers of letter in your name: " + str(lengthn))

# print(5/3)                 #Divide
# print(5//3)                # double Division- give whole number
# print(5*2)                 # Multiplication
# print(5**3)                # power

# score = 1
# score -= 1
# print(score)

# age = input("what is your name")
# print("hello, " + age)