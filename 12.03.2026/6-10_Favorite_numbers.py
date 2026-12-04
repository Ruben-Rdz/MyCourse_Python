### Try it yourself ### Python Crash course ###
# Date: 12.03.2026

# 6-2. Favorite Numbers:
# Use a dictionary to store people’s favorite
# numbers. Think of five names, and use them as keys in your dictionary.
# Think of a favorite number for each person, and store each as a value in
# your dictionary. Print each person’s name and their favorite number. For
# even more fun, poll a few friends and get some actual data for your program.

# 6-10. Favorite Numbers: Modify your program from Exercise 6-2 (page
# 98) so each person can have more than one favorite number. Then print
# each person’s name along with their favorite numbers.

favorite_numbers = {
    'carlos' : [5, 12],
    'alonso' : [29, 32, 14],
    'luis' : [18, 21, 40],
    'beto' : [12, 3, 9],
    'nestor' : [24, 23, 1]
}

for person , numbers in favorite_numbers.items():
    print(f"\n{person.title()}'s favorite numbers are:")
    for num in numbers: 
        print(num)

