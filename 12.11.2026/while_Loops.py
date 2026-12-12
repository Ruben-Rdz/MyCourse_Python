#Python Crash Course
# 7 User input and while loops

# Date: 12.11.2026

# While Loops 

# While to print 1 to 1 upto 10

curren_number = 1

while curren_number <= 10:
    print(curren_number)
    curren_number +=1 


prompt = "\nTell me something, and I will repeat it back to you:"
prompt += "\nEnter 'quit' to end the program. "

message = ""

message = input(prompt)

while message != "quit":
    message = input(prompt)
    if message != 'quit':
        print(message)