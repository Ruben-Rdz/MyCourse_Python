#Python Crash Course
# 7 User input and while loops

# Date: 12.11.2026

# While Loops 

# While to print 1 to 1 upto 10

"""

prompt = "\nTell me something, and I will repeat it back to you:"
prompt += "\nEnter 'quit' to end the program. "

active = True

while active:
    message = input(prompt)

    if message != "quit":
        print (message)
    else:
        active = False


"""

# Using break to Exit a Loop

"""
prompt = "Please enter the name of a city you have visited:"
prompt += "\n(Enter 'quit' when you are finished.)"


while True: 
    city = input(prompt)

    if city == 'quit':
        break
    else:
        print(f"Id love to go to {city.title()}")

"""

# Using continue in a Loop

"Printing only even number upto 10"


current_number = 0

while current_number <= 10:
    current_number += 1

    if current_number %2 != 0:
        continue
    print(current_number)
