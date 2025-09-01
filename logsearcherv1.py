
# What is the log file name?
#
# Ask:
# What word or phrase do you want to search for?
user1 = input("what is the log file name: ? ")

user2 =  input("What word or phrase do you want to search for: ?")

with open(user1) as f:
    line_count= 0
    total_match = 0
    for line in f:
        if user2.lower() in line.lower():
            line_count = line_count +1
            total_match = line_count
            print(f"{line_count}. {line}")
            print(total_match)

