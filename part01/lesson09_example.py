import json

stock = {"book": 3, "pen": 10}
stock["bag"] = 2
stock["pen"] -= 3
print("cup", stock.get("cup", "없는 항목"))
print("pen", stock.get("pen", "없는 항목"))

for name, count in stock.items():
    print(name, count)

text = json.dumps(stock, ensure_ascii=False)
loaded = json.loads(text)
print(text, loaded == stock)
print(sorted({"a", "c", "b"}-{"a"}))

print(type(loaded).__name__, loaded["pen"])
print(type(text).__name__)
# print(text["pen"])