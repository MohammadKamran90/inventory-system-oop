# Goal for v1# # Read a CSV file. ## Count total rows.# # Find max & min in a numeric column.#
# Calculate total (sum) of that numeric column.#
# Print results in a neat format.

with open('items.csv') as f:
    items = f.read().split("\n")

print('items list: ',items)

row_count = len(items[1:-1:])

print("all rows count: ", row_count)

first_row = items[1]
print('test which one first row', first_row)
parts = first_row.split(",")
print('parts got in a list', parts)


max_price = int(parts[1])
max_item = parts[0]

min_price = int(parts[1])
min_item = parts[0]
print(items[1:-1:])

price_sum = 0

for row in items[1:-1:]:
    parts = row.split(",")
    price = int(parts[1])
    price_total = int(parts[1])
    if max_price < price:
        max_price = price
        max_item = parts[0]

    if min_price>price:
        min_price = price
        min_item = parts[0]


    price_sum  = price_sum + price_total



print('maximum price', max_price)
print("Maximum price item ", max_item)
print('Minimum price', min_price)
print('mininum price item', min_item)

print('total price of items', price_sum)















