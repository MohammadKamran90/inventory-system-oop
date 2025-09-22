

user_input = input("Who are you looking for : ")

with open("contacts.csv") as f:
    list = f.read()
    full_list= list.strip().split("\n")
    #print(full_list)
    row = full_list[1]
    row_list = row.split(',')
    #print(row_list)


    for row_list in full_list[1:]:
        row_i = row_list.split(",")
        #print(row_i)

        row_j = row_i[0]
        #print(row_j)

        if user_input.lower() == row_j.lower():
            print("match found!!")
            print(row_i)


















