items = {"Apple": 100,
    "Banana": 50,
    "Cherry": 110,
    "Dates": 80
}
max_item = max(items, key=items.get)
max_value = items[max_item]

print(f"The item with the maximum price is '{max_item}' with a price of {max_value}.")