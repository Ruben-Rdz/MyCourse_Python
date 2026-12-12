### Try it yourself ### Python Crash course ###
# Date: 12.11.2026

# 7-2. Restaurant Seating: Write a program that asks the user how many
# people are in their dinner group. If the answer is more than eight, print a
# message saying they’ll have to wait for a table. Otherwise, report that their
# table is ready.


people = input("How many people are in their dinner grouo? ")
people = int(people)

if people > 8:
    print("Please, wait for the table")
else:
    print("You table is ready")


