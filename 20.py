stock = {"apple": 50, "banana": 30, "mango": 20}

stock.update({"orange": 40})

stock["banana"] = 45

stock.pop("mango")

if "apple" in stock:
    print("Apple is available")

print("Product names:", list(stock.keys()))
print("Quantities:", list(stock.values()))

print("Total number of products:", len(stock))
