
#Total all expenses Group expenses by category Find the biggest single expense

with open("expenses.csv") as f:
    budget_file = f.read()
    budget_full = budget_file.strip().split("\n")
    #print(budget_full)



    total_amount = 0
    category_amount = {}
    highest_amount = {}
    for row in budget_full[1:]:

        row_list = row.split(",")
        row_amount = float(row_list[2])
        total_amount = total_amount + row_amount

        category_row = row_list[1]
        #print(category_row)


        if category_row in category_amount:
            category_amount[category_row]= category_amount [category_row] + row_amount

        else:
            category_amount[category_row] = row_amount

    for category_row, row_amount in category_amount.items():
        if not highest_amount:
            highest_amount = {category_row: row_amount}

        else:
            if list(highest_amount.values())[0]<row_amount:
                highest_amount = {category_row:row_amount}










print("category based amount: ", category_amount)
print(f"total expenses: {total_amount:.2f}")
print('Higest category amount:', highest_amount)










