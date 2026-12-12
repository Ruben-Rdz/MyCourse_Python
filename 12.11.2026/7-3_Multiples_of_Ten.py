### Try it yourself ### Python Crash course ###
# Date: 12.11.2026

# 7-3. Multiples of Ten: Ask the user for a number, and then report whether
# the number is a multiple of 10 or not.

promp = "I can validate if a number is multiple of ten"
promp += "\n Please tell me a number:  "

number = input(promp)
number= int(number)

if number % 10 == 0:
    print(f"The number {number} is multiple of 10")
else:
    print(f"The numer {number} not is a multiple of 10")