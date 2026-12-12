#Python Crash Course
# 7 User input and while loops

# Date: 12.11.2026

# I N P U T 
"""
message = input("Please tell me your name and I'll tell then to you")
print(message)

"""

promp = "We can personalize messages that you see"
promp += "\n pePlease tell mee you name: "
name = input(promp)
print(f"Hi, {name.title()}!")

age = input("How old are you? ")
age = int(age)

if age < 18:
    print(f"Oh you are too younger!")
else:
    print(f"You are an adult!")



"The Modulo Operator"

favorite_number = input("Please tell me your favorite number, I will tell you if its even or odd:  ")
favorite_number = int(favorite_number)

if favorite_number % 2 == 0: 
    print(f"The number {favorite_number} is even!")
else: 
    print(f"The number {favorite_number} is odd!")